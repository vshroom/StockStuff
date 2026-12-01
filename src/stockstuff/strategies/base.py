"""The strategy interface shared by the backtester and the paper trader."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from ..bars import Bars


@dataclass(frozen=True)
class Signal:
    action: str                    # "long", "short" or "exit"
    stop: float | None = None      # required for long/short
    target: float | None = None    # optional take-profit
    reason: str = ""


@dataclass
class Strategy:
    """Subclass this. One instance per symbol; reset() is called each morning.

    on_bar() is called after every completed regular-hours bar with today's bars
    so far (the last one is the bar that just closed) and the current signed
    position in shares. Return a Signal or None. Entries fill at the next bar's
    open in the backtest and at market in paper trading.
    """
    params: dict[str, Any] = field(default_factory=dict)
    # Class attributes, not dataclass fields (no annotations on purpose).
    name = "base"
    DEFAULTS = {}

    def __post_init__(self) -> None:
        self.params = {**self.DEFAULTS, **self.params}
        unknown = set(self.params) - set(self.DEFAULTS)
        if unknown:
            raise ValueError(f"{self.name}: unknown params {sorted(unknown)}")

    def reset(self, symbol: str, day) -> None:
        self.symbol, self.day = symbol, day

    def on_bar(self, bars: Bars, position: int) -> Signal | None:
        raise NotImplementedError
