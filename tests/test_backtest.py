"""Backtester and ORB tests on synthetic minute bars (no network)."""
import numpy as np
import pandas as pd
import pytest

from stockstuff.backtest import CostModel, run_backtest, simulate_day
from stockstuff.bars import Bars
from stockstuff.metrics import max_drawdown
from stockstuff.risk import RiskConfig, halt_reason, position_size
from stockstuff.strategies import Signal, Strategy, make

NO_COST = CostModel(slippage_bps=0.0)


def day_frame(path, day="2026-03-02"):
    """390 one-minute bars from 09:30 ET. path: list of (open, high, low, close), padded flat."""
    idx = pd.date_range(f"{day} 09:30", periods=390, freq="1min", tz="America/New_York")
    rows = list(path) + [path[-1][3:] * 4] * (390 - len(path))
    df = pd.DataFrame(rows, columns=["open", "high", "low", "close"], index=idx)
    df["volume"] = 1000.0
    return df


def flat_range(n=15, lo=100.0, hi=101.0):
    """n bars oscillating inside [lo, hi]."""
    return [(100.5, hi, lo, 100.5)] * n


def test_orb_long_hits_target():
    path = flat_range() + [(100.6, 101.6, 100.6, 101.5)]   # 09:45 bar closes above 101 -> long
    path += [(101.5, 101.6, 101.4, 101.5)]                  # 09:46 entry at open 101.5
    path += [(101.5, 105.0, 101.5, 104.9)]                  # target = 101.5 + 2*(101.5-100) = 104.5
    trades = simulate_day(make("orb"), "TEST", "d", Bars.from_frame(day_frame(path)),
                          25_000, RiskConfig(), NO_COST)
    assert len(trades) == 1
    t = trades[0]
    assert (t.side, t.exit_reason, t.entry, t.exit) == ("long", "target", 101.5, 104.5)
    assert t.r == pytest.approx(2.0, abs=0.01)


def test_stop_first_when_bar_hits_both():
    path = flat_range() + [(100.6, 101.6, 100.6, 101.5), (101.5, 101.6, 101.4, 101.5)]
    path += [(101.5, 106.0, 99.0, 101.0)]   # touches target AND stop: assume stop
    t = simulate_day(make("orb"), "TEST", "d", Bars.from_frame(day_frame(path)),
                     25_000, RiskConfig(), NO_COST)[0]
    assert t.exit_reason == "stop" and t.exit == 100.0 and t.pnl < 0


def test_gap_through_stop_fills_at_open():
    path = flat_range() + [(100.6, 101.6, 100.6, 101.5), (101.5, 101.6, 101.4, 101.5)]
    path += [(99.0, 99.2, 98.5, 99.0)]   # opens below the 100 stop
    t = simulate_day(make("orb"), "TEST", "d", Bars.from_frame(day_frame(path)),
                     25_000, RiskConfig(), NO_COST)[0]
    assert t.exit_reason == "stop" and t.exit == 99.0


def test_eod_exit_and_one_trade_per_day():
    path = flat_range() + [(100.6, 101.6, 100.6, 101.5)] + [(101.5, 101.8, 101.3, 101.6)] * 50
    trades = simulate_day(make("orb"), "TEST", "d", Bars.from_frame(day_frame(path)),
                          25_000, RiskConfig(), NO_COST)
    assert len(trades) == 1 and trades[0].exit_reason == "eod"
    assert trades[0].exit_min == 15 * 60 + 55


def test_short_side():
    path = flat_range() + [(100.4, 100.4, 99.4, 99.5), (99.5, 99.6, 99.4, 99.5)]
    path += [(99.5, 99.5, 96.0, 96.5)]   # target = 99.5 - 2*(101-99.5) = 96.5
    t = simulate_day(make("orb"), "TEST", "d", Bars.from_frame(day_frame(path)),
                     25_000, RiskConfig(), NO_COST)[0]
    assert (t.side, t.exit_reason, t.exit) == ("short", "target", 96.5) and t.pnl > 0


def test_slippage_costs_money():
    path = flat_range() + [(100.6, 101.6, 100.6, 101.5)] + [(101.5, 101.8, 101.3, 101.6)] * 50
    frame = day_frame(path)
    free = simulate_day(make("orb"), "T", "d", Bars.from_frame(frame), 25_000, RiskConfig(), NO_COST)[0]
    paid = simulate_day(make("orb"), "T", "d", Bars.from_frame(frame), 25_000, RiskConfig(), CostModel(5))[0]
    assert paid.pnl < free.pnl and paid.costs > 0


class Spy(Strategy):
    """Records how many bars it is shown, to prove there is no lookahead."""
    name = "spy"
    DEFAULTS = {}

    def reset(self, symbol, day):
        self.seen = []

    def on_bar(self, bars, position):
        self.seen.append((len(bars), int(bars.minute[-1])))
        return None


def test_strategy_never_sees_the_future():
    bars = Bars.from_frame(day_frame(flat_range()))
    s = Spy()
    simulate_day(s, "T", "d", bars, 25_000, RiskConfig(), NO_COST)
    for n, last_minute in s.seen:
        assert last_minute == bars.minute[n - 1]   # the last bar shown is the one that just closed


def test_position_size_and_halts():
    cfg = RiskConfig(risk_per_trade=0.01, max_position_frac=0.5)
    assert position_size(10_000, 100, 99, cfg) == 50      # cap: 5000/100 = 50 < risk 100/1 = 100
    assert position_size(10_000, 100, 98, cfg) == 50
    assert position_size(10_000, 100, 100, cfg) == 0
    assert halt_reason(10_000, 9_700, 0, RiskConfig(daily_loss_limit=0.02))
    assert halt_reason(10_000, 9_900, 0, RiskConfig(daily_loss_limit=0.02)) is None


def test_run_backtest_end_to_end():
    up = flat_range() + [(100.6, 101.6, 100.6, 101.5), (101.5, 101.6, 101.4, 101.5), (101.5, 105, 101.5, 104.9)]
    down = flat_range() + [(100.6, 101.6, 100.6, 101.5), (101.5, 101.6, 101.4, 101.5), (101.5, 101.5, 99.0, 99.5)]
    frame = pd.concat([day_frame(up, "2026-03-02"), day_frame(down, "2026-03-03")])
    res = run_backtest("orb", {}, {"TEST": frame}, start_equity=25_000, cost=NO_COST)
    m = res.metrics
    assert m["trades"] == 2 and m["win_rate"] == 0.5 and len(res.equity) == 2
    assert m["expectancy_r"] == pytest.approx(0.5, abs=0.01)   # (+2R - 1R) / 2


def test_unknown_param_rejected():
    with pytest.raises(ValueError):
        make("orb", {"rnage_minutes": 5})


def test_max_drawdown():
    assert max_drawdown(pd.Series([100, 120, 90, 130])) == pytest.approx(0.25)
