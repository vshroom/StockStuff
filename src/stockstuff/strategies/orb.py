"""Opening-range breakout. Spec: wiki/strategies/opening-range-breakout.md."""
from __future__ import annotations

from ..bars import Bars
from ..config import MARKET_OPEN_MIN
from .base import Signal, Strategy


def _hhmm(s: str) -> int:
    h, m = s.split(":")
    return int(h) * 60 + int(m)


class OpeningRangeBreakout(Strategy):
    name = "orb"
    DEFAULTS = {
        "range_minutes": 15,     # opening range = first N minutes
        "target_r": 2.0,         # take profit at N times the risk (entry to stop)
        "last_entry": "11:30",   # no new entries after this time (ET)
        "min_range_pct": 0.002,  # skip days whose range is under 0.2% of price (noise)
        "max_range_pct": 0.03,   # skip days whose range is over 3% (stop too wide)
        "direction": "both",     # "long", "short" or "both"
    }

    def reset(self, symbol, day) -> None:
        super().reset(symbol, day)
        self.taken = False

    def on_bar(self, bars: Bars, position: int) -> Signal | None:
        p = self.params
        if self.taken or position != 0 or len(bars) == 0:
            return None
        range_end = MARKET_OPEN_MIN + int(p["range_minutes"])
        now = int(bars.minute[-1])
        if now < range_end or now > _hhmm(p["last_entry"]):
            return None
        if bars.minute[0] > MARKET_OPEN_MIN + 5:   # missing the open: no valid range today
            self.taken = True
            return None

        in_range = bars.minute < range_end
        hi, lo = float(bars.high[in_range].max()), float(bars.low[in_range].min())
        close = float(bars.close[-1])
        width = (hi - lo) / close
        if not (p["min_range_pct"] <= width <= p["max_range_pct"]):
            self.taken = True   # the day does not qualify; stop looking
            return None

        if close > hi and p["direction"] in ("long", "both"):
            self.taken = True
            risk = close - lo
            return Signal("long", stop=lo, target=close + p["target_r"] * risk,
                          reason=f"close {close:.2f} broke range high {hi:.2f}")
        if close < lo and p["direction"] in ("short", "both"):
            self.taken = True
            risk = hi - close
            return Signal("short", stop=hi, target=close - p["target_r"] * risk,
                          reason=f"close {close:.2f} broke range low {lo:.2f}")
        return None
