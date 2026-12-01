"""Run a strategy against the Alpaca paper account during market hours.

Same Strategy objects and the same Bars view as the backtester, so what is
paper traded is what was tested. Start it before 09:30 ET; it waits for the
open, trades, flattens everything at 15:55 ET and exits.

Halts (no new entries, positions flattened): the KILL file exists at the repo
root, or the daily loss limit / max trades from risk.py is hit.
"""
from __future__ import annotations

import time
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

import pandas as pd

from .bars import Bars, regular_hours
from .config import FLATTEN_MIN, KILL_FILE, TZ, settings
from .journal import Journal
from .risk import RiskConfig, halt_reason, position_size
from .strategies import make

NY = ZoneInfo(TZ)


def _now() -> datetime:
    return datetime.now(NY)


def _minute(dt: datetime) -> int:
    return dt.hour * 60 + dt.minute


def run(strategy_name: str, params: dict, symbols: list[str], risk: RiskConfig = RiskConfig(),
        poll_seconds: int = 15) -> None:
    from alpaca.data.enums import DataFeed
    from alpaca.data.historical import StockHistoricalDataClient
    from alpaca.data.requests import StockBarsRequest
    from alpaca.data.timeframe import TimeFrame
    from alpaca.trading.client import TradingClient
    from alpaca.trading.enums import OrderClass, OrderSide, TimeInForce
    from alpaca.trading.requests import MarketOrderRequest, StopLossRequest, TakeProfitRequest

    s = settings()
    trading = TradingClient(s.api_key, s.secret_key, paper=s.paper)
    data = StockHistoricalDataClient(s.api_key, s.secret_key)
    feed = DataFeed(s.feed_live)

    # Wait for the open.
    clock = trading.get_clock()
    while not clock.is_open:
        wait = (clock.next_open - clock.timestamp).total_seconds()
        if wait > 6 * 3600:
            print(f"Market closed; next open {clock.next_open}. Not waiting that long - exiting.")
            return
        print(f"Market opens at {clock.next_open:%Y-%m-%d %H:%M %Z}; waiting {wait / 60:.0f} min.")
        time.sleep(min(max(wait, 5), 300))
        clock = trading.get_clock()

    today = _now().date()
    jr = Journal(str(today))
    acct = trading.get_account()
    day_start_equity = float(acct.last_equity)
    jr.log("start", mode=s.mode, strategy=strategy_name, params=params, symbols=symbols,
           equity=float(acct.equity), day_start_equity=day_start_equity, feed=s.feed_live)

    strategies = {sym: make(strategy_name, params) for sym in symbols}
    for sym, strat in strategies.items():
        strat.reset(sym, today)
    seen: dict[str, int] = {}      # last bar minute processed per symbol
    warmed: set[str] = set()
    trades_today = 0
    halted: str | None = None

    def flatten(why: str) -> None:
        trading.cancel_orders()
        trading.close_all_positions(cancel_orders=True)
        jr.log("flatten", reason=why)

    open_ts = pd.Timestamp(datetime.combine(today, datetime.min.time()), tz=NY) + pd.Timedelta(hours=9, minutes=30)
    while True:
        now = _now()
        if _minute(now) >= FLATTEN_MIN:
            flatten("end of day 15:55 ET")
            break
        if KILL_FILE.exists() and halted is None:
            halted = "KILL file present"
            flatten(halted)
            jr.log("halt", reason=halted)

        equity = float(trading.get_account().equity)
        if halted is None:
            why = halt_reason(day_start_equity, equity, trades_today, risk)
            if why:
                halted = why
                flatten(why)
                jr.log("halt", reason=why, equity=equity)

        positions = {p.symbol: int(float(p.qty)) for p in trading.get_all_positions()}
        try:
            req = StockBarsRequest(symbol_or_symbols=symbols, timeframe=TimeFrame.Minute,
                                   start=open_ts.to_pydatetime(), feed=feed)
            raw = data.get_stock_bars(req).df
        except Exception as e:  # network hiccups should not kill the day
            jr.log("data_error", error=repr(e))
            time.sleep(poll_seconds)
            continue

        for sym in symbols:
            if raw.empty or sym not in raw.index.get_level_values("symbol"):
                continue
            df = regular_hours(raw.xs(sym, level="symbol"))
            # Only completed bars: a bar starting at minute m is complete at m+1.
            df = df[df.index + pd.Timedelta(minutes=1) <= pd.Timestamp(now)]
            if df.empty:
                continue
            bars = Bars.from_frame(df)
            strat = strategies[sym]
            if sym not in warmed:
                # Replay earlier bars without acting, so a mid-day restart has the same
                # state the backtest would have (e.g. "already took today's breakout").
                for i in range(1, len(bars)):
                    strat.on_bar(bars.upto(i), 0)
                warmed.add(sym)
            last = int(bars.minute[-1])
            if seen.get(sym) == last:
                continue
            seen[sym] = last

            pos = positions.get(sym, 0)
            sig = strat.on_bar(bars, pos)
            if sig is None:
                continue
            jr.log("signal", symbol=sym, action=sig.action, stop=sig.stop, target=sig.target,
                   reason=sig.reason, bar=f"{last // 60:02d}:{last % 60:02d}", close=float(bars.close[-1]))
            if halted:
                jr.log("skipped", symbol=sym, reason=f"halted: {halted}")
                continue
            if sig.action == "exit" and pos != 0:
                trading.close_position(sym)
                jr.log("exit_order", symbol=sym)
                continue
            if sig.action not in ("long", "short") or pos != 0:
                continue

            est = float(bars.close[-1])
            qty = position_size(equity, est, sig.stop, risk)
            if qty <= 0:
                jr.log("skipped", symbol=sym, reason="size 0")
                continue
            side = OrderSide.BUY if sig.action == "long" else OrderSide.SELL
            order = MarketOrderRequest(
                symbol=sym, qty=qty, side=side, time_in_force=TimeInForce.DAY,
                order_class=OrderClass.BRACKET if sig.target else OrderClass.OTO,
                stop_loss=StopLossRequest(stop_price=round(sig.stop, 2)),
                take_profit=TakeProfitRequest(limit_price=round(sig.target, 2)) if sig.target else None)
            try:
                o = trading.submit_order(order)
                trades_today += 1
                jr.log("order", symbol=sym, side=sig.action, qty=qty, est_price=est,
                       stop=round(sig.stop, 2), target=None if sig.target is None else round(sig.target, 2),
                       order_id=str(o.id))
            except Exception as e:
                jr.log("order_error", symbol=sym, error=repr(e))

        time.sleep(poll_seconds)

    acct = trading.get_account()
    jr.log("end", equity=float(acct.equity), day_pnl=round(float(acct.equity) - day_start_equity, 2),
           trades=trades_today, halted=halted)


def report(day: str) -> str:
    """Fills and P&L for one day from the broker, for the daily review."""
    from alpaca.trading.client import TradingClient
    from alpaca.trading.enums import QueryOrderStatus
    from alpaca.trading.requests import GetOrdersRequest

    s = settings()
    trading = TradingClient(s.api_key, s.secret_key, paper=s.paper)
    start = pd.Timestamp(day, tz=NY)
    orders = trading.get_orders(GetOrdersRequest(status=QueryOrderStatus.CLOSED, after=start.to_pydatetime(),
                                                 until=(start + timedelta(days=1)).to_pydatetime(),
                                                 limit=500, nested=True))
    fills = []

    def collect(o):
        if o.filled_at is not None and float(o.filled_qty or 0) > 0:
            fills.append(dict(symbol=o.symbol, side=o.side.value, qty=float(o.filled_qty),
                              price=float(o.filled_avg_price), time=o.filled_at.astimezone(NY).strftime("%H:%M:%S"),
                              type=o.order_type.value if o.order_type else ""))
        for leg in (o.legs or []):
            collect(leg)

    for o in orders:
        collect(o)
    lines = [f"Mode: {s.mode}   Day: {day}"]
    if not fills:
        lines.append("No fills.")
    else:
        f = pd.DataFrame(fills).sort_values("time")
        f["cash"] = f.apply(lambda r: r.qty * r.price * (1 if r.side == "sell" else -1), axis=1)
        lines.append(f.to_string(index=False))
        lines.append("\nRealized P&L by symbol (assumes flat at day end):")
        lines.append(f.groupby("symbol")["cash"].sum().round(2).to_string())
        lines.append(f"Total: {f['cash'].sum():.2f}")
    acct = trading.get_account()
    lines.append(f"\nEquity now {float(acct.equity):.2f}, previous close {float(acct.last_equity):.2f}")
    return "\n".join(lines)
