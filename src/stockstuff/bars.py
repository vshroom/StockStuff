"""A light, slice-able view of one symbol's minute bars for one trading day.

Strategies only ever see a Bars object that ends at the bar that just closed,
in the backtest and in paper trading alike. That is how lookahead is ruled out
by construction: there is no future data in the object to peek at.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd

from .config import MARKET_CLOSE_MIN, MARKET_OPEN_MIN, TZ


@dataclass(frozen=True)
class Bars:
    minute: np.ndarray   # bar start, minutes since midnight New York time
    open: np.ndarray
    high: np.ndarray
    low: np.ndarray
    close: np.ndarray
    volume: np.ndarray

    def __len__(self) -> int:
        return len(self.close)

    def upto(self, n: int) -> "Bars":
        """The first n bars (numpy views, so this is cheap)."""
        return Bars(self.minute[:n], self.open[:n], self.high[:n],
                    self.low[:n], self.close[:n], self.volume[:n])

    @property
    def vwap(self) -> np.ndarray:
        """Running VWAP from the first bar, using each bar's typical price."""
        typical = (self.high + self.low + self.close) / 3.0
        vol = np.cumsum(self.volume)
        with np.errstate(divide="ignore", invalid="ignore"):
            return np.where(vol > 0, np.cumsum(typical * self.volume) / vol, self.close)

    @classmethod
    def from_frame(cls, df: pd.DataFrame) -> "Bars":
        """df: one day, tz-aware DatetimeIndex (bar start), columns open/high/low/close/volume."""
        idx = df.index.tz_convert(TZ) if df.index.tz is not None else df.index.tz_localize(TZ)
        minute = (idx.hour * 60 + idx.minute).to_numpy(dtype=np.int32)
        return cls(minute,
                   df["open"].to_numpy(float), df["high"].to_numpy(float),
                   df["low"].to_numpy(float), df["close"].to_numpy(float),
                   df["volume"].to_numpy(float))


def regular_hours(df: pd.DataFrame) -> pd.DataFrame:
    """Keep 09:30-15:59 New York bars and convert the index to New York time."""
    if df.empty:
        return df
    idx = df.index.tz_convert(TZ) if df.index.tz is not None else df.index.tz_localize("UTC").tz_convert(TZ)
    df = df.set_axis(idx)
    m = idx.hour * 60 + idx.minute
    return df[(m >= MARKET_OPEN_MIN) & (m < MARKET_CLOSE_MIN)]


def split_days(df: pd.DataFrame):
    """Yield (date, day_frame) for each trading day in a regular-hours frame."""
    if df.empty:
        return
    for day, g in df.groupby(df.index.date):
        yield day, g
