"""Minute-bar backtester.

Fill model (spelled out in wiki/playbook/testing.md):
- A signal is decided on a bar's close and fills at the NEXT bar's open, plus slippage.
- Stops fill at the stop price, or at the open if the bar gaps through it, plus slippage.
- Targets are limit orders: they fill at the target (or a better open), no slippage.
- If one bar touches both stop and target, the stop is assumed to fill first (pessimistic).
- Every position is closed at the close of the 15:55 bar, plus slippage.

Known simplifications (also in the wiki): each symbol-day is sized from the
equity at the start of that day; the daily loss limit and max-trades limit are
applied per day across symbols in the order symbols are listed, not in true
time order; there is no borrow check for shorts and no regulatory sell fees.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass

import numpy as np
import pandas as pd

from .bars import Bars, regular_hours, split_days
from .config import FLATTEN_MIN
from .metrics import summarize
from .risk import RiskConfig, halt_reason, position_size
from .strategies import Strategy, make


@dataclass(frozen=True)
class CostModel:
    slippage_bps: float = 2.0     # per side, on market and stop fills
    fee_per_share: float = 0.0    # Alpaca charges no commission on US stocks

    def slip(self, price: float, buying: bool) -> float:
        s = price * self.slippage_bps / 10_000
        return price + s if buying else price - s


@dataclass
class Trade:
    symbol: str
    day: str
    side: str
    entry_min: int
    entry: float
    exit_min: int
    exit: float
    shares: int
    stop: float
    target: float | None
    exit_reason: str
    pnl: float
    r: float
    costs: float
    reason: str


def _fmt(minute: int) -> str:
    return f"{minute // 60:02d}:{minute % 60:02d}"


def simulate_day(strategy: Strategy, symbol: str, day, bars: Bars, equity: float,
                 risk: RiskConfig, cost: CostModel) -> list[Trade]:
    strategy.reset(symbol, day)
    trades: list[Trade] = []
    pos = None          # dict while a position is open
    pending = None      # Signal waiting for the next bar's open
    n = len(bars)

    def close_pos(i: int, price: float, why: str) -> None:
        nonlocal pos
        long = pos["side"] == "long"
        pnl = (price - pos["entry"]) * pos["shares"] * (1 if long else -1)
        fees = cost.fee_per_share * pos["shares"] * 2
        pnl -= fees
        risk_dollars = abs(pos["entry"] - pos["stop"]) * pos["shares"]
        trades.append(Trade(
            symbol=symbol, day=str(day), side=pos["side"], entry_min=pos["entry_min"],
            entry=round(pos["entry"], 4), exit_min=int(bars.minute[i]), exit=round(price, 4),
            shares=pos["shares"], stop=round(pos["stop"], 4),
            target=None if pos["target"] is None else round(pos["target"], 4),
            exit_reason=why, pnl=round(pnl, 2),
            r=round(pnl / risk_dollars, 3) if risk_dollars else 0.0,
            costs=round(pos["slip_cost"] + fees, 2),
            reason=pos["reason"]))
        pos = None

    for i in range(n):
        o, h, l, c = bars.open[i], bars.high[i], bars.low[i], bars.close[i]
        minute = int(bars.minute[i])

        # 1. A pending signal fills at this bar's open.
        if pending is not None:
            sig, pending = pending, None
            if sig.action == "exit" and pos is not None:
                px = cost.slip(o, buying=pos["side"] == "short")
                pos["slip_cost"] += abs(px - o) * pos["shares"]
                close_pos(i, px, "signal-exit")
            elif sig.action in ("long", "short") and pos is None:
                long = sig.action == "long"
                px = cost.slip(o, buying=long)
                stop_ok = sig.stop is not None and (sig.stop < px if long else sig.stop > px)
                shares = position_size(equity, px, sig.stop, risk) if stop_ok else 0
                if shares > 0:
                    pos = dict(side=sig.action, entry=px, entry_min=minute, shares=shares,
                               stop=sig.stop, target=sig.target, reason=sig.reason,
                               slip_cost=abs(px - o) * shares)

        # 2. Stop and target inside this bar (stop first: the pessimistic assumption).
        if pos is not None:
            long = pos["side"] == "long"
            stop, target = pos["stop"], pos["target"]
            if (long and l <= stop) or (not long and h >= stop):
                raw = min(stop, o) if long else max(stop, o)       # gap through = fill at open
                px = cost.slip(raw, buying=not long)
                pos["slip_cost"] += abs(px - raw) * pos["shares"]
                close_pos(i, px, "stop")
            elif target is not None and ((long and h >= target) or (not long and l <= target)):
                px = max(target, o) if long else min(target, o)
                close_pos(i, px, "target")

        # 3. End of day.
        if pos is not None and (minute >= FLATTEN_MIN or i == n - 1):
            long = pos["side"] == "long"
            px = cost.slip(c, buying=not long)
            pos["slip_cost"] += abs(px - c) * pos["shares"]
            close_pos(i, px, "eod")

        # 4. The strategy decides on this bar's close (never on the last bars of the day).
        if minute < FLATTEN_MIN and i < n - 1:
            signed = 0 if pos is None else (pos["shares"] if pos["side"] == "long" else -pos["shares"])
            sig = strategy.on_bar(bars.upto(i + 1), signed)
            if sig is not None:
                if sig.action == "exit" and pos is not None:
                    pending = sig
                elif sig.action in ("long", "short") and pos is None:
                    pending = sig
    return trades


@dataclass
class Result:
    trades: pd.DataFrame
    equity: pd.Series        # end-of-day equity
    metrics: dict


def run_backtest(strategy_name: str, params: dict, frames: dict[str, pd.DataFrame],
                 start_equity: float = 100_000.0, risk: RiskConfig = RiskConfig(),
                 cost: CostModel = CostModel()) -> Result:
    """frames: symbol -> minute bars (any tz-aware index). Returns trades, daily equity, metrics."""
    by_day: dict = {}
    for sym, df in frames.items():
        for day, g in split_days(regular_hours(df)):
            by_day.setdefault(day, []).append((sym, Bars.from_frame(g)))

    strategies = {sym: make(strategy_name, params) for sym in frames}
    equity = start_equity
    all_trades: list[Trade] = []
    curve = {}
    for day in sorted(by_day):
        day_start = equity
        taken = 0
        for sym, bars in by_day[day]:
            if halt_reason(day_start, equity, taken, risk):
                break
            day_trades = simulate_day(strategies[sym], sym, day, bars, day_start, risk, cost)
            room = risk.max_trades_per_day - taken
            day_trades = day_trades[:room]
            taken += len(day_trades)
            equity += sum(t.pnl for t in day_trades)
            all_trades.extend(day_trades)
        curve[pd.Timestamp(day)] = equity

    trades = pd.DataFrame([asdict(t) for t in all_trades])
    if not trades.empty:
        trades["entry_time"] = trades["entry_min"].map(_fmt)
        trades["exit_time"] = trades["exit_min"].map(_fmt)
    eq = pd.Series(curve, name="equity", dtype=float).sort_index()
    bench = _benchmark(frames)
    return Result(trades, eq, summarize(trades, eq, start_equity, bench))


def _benchmark(frames: dict[str, pd.DataFrame]) -> dict:
    """Buy-and-hold return of each symbol over the same period, for context."""
    out = {}
    for sym, df in frames.items():
        rh = regular_hours(df)
        if len(rh) > 1:
            out[sym] = float(rh["close"].iloc[-1] / rh["open"].iloc[0] - 1)
    return out
