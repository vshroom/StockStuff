"""Download and cache Alpaca minute bars as parquet under data/bars/."""
from __future__ import annotations

from datetime import datetime, timedelta, timezone

import pandas as pd

from .config import BARS_DIR, settings


def _path(symbol: str):
    return BARS_DIR / f"{symbol.upper()}.parquet"


def fetch(symbols: list[str], start: str, end: str | None = None, feed: str | None = None) -> None:
    """Download 1-minute, split-adjusted bars month by month and merge them into the cache."""
    from alpaca.data.enums import Adjustment, DataFeed
    from alpaca.data.historical import StockHistoricalDataClient
    from alpaca.data.requests import StockBarsRequest
    from alpaca.data.timeframe import TimeFrame

    s = settings()
    client = StockHistoricalDataClient(s.api_key, s.secret_key)
    feed_enum = DataFeed(feed or s.feed_historical)
    t0 = pd.Timestamp(start, tz="UTC")
    # Free plans cannot query the most recent 15 minutes of SIP data; stop at yesterday.
    t_end = pd.Timestamp(end, tz="UTC") if end else pd.Timestamp(datetime.now(timezone.utc) - timedelta(days=1)).normalize()
    BARS_DIR.mkdir(parents=True, exist_ok=True)

    for sym in symbols:
        chunks = []
        cur = t0
        while cur < t_end:
            nxt = min(cur + pd.DateOffset(months=1), t_end)
            req = StockBarsRequest(symbol_or_symbols=sym, timeframe=TimeFrame.Minute,
                                   start=cur.to_pydatetime(), end=nxt.to_pydatetime(),
                                   feed=feed_enum, adjustment=Adjustment.SPLIT)
            df = client.get_stock_bars(req).df
            if not df.empty:
                df = df.xs(sym, level="symbol") if "symbol" in df.index.names else df
                chunks.append(df[["open", "high", "low", "close", "volume"]])
            print(f"  {sym} {cur.date()} -> {nxt.date()}: {0 if df.empty else len(df)} bars")
            cur = nxt
        if not chunks:
            print(f"  {sym}: no data")
            continue
        new = pd.concat(chunks)
        p = _path(sym)
        if p.exists():
            new = pd.concat([pd.read_parquet(p), new])
        new = new[~new.index.duplicated(keep="last")].sort_index()
        new.to_parquet(p)
        print(f"  {sym}: {len(new)} bars cached in {p.relative_to(BARS_DIR.parent.parent)}")


def load(symbol: str, start: str | None = None, end: str | None = None) -> pd.DataFrame:
    """Cached bars for one symbol, optionally clipped to [start, end] (dates, inclusive)."""
    p = _path(symbol)
    if not p.exists():
        raise SystemExit(f"No cached bars for {symbol}. Run: python -m stockstuff fetch --symbols {symbol} --start ...")
    df = pd.read_parquet(p)
    if df.index.tz is None:
        df.index = df.index.tz_localize("UTC")
    if start:
        df = df[df.index >= pd.Timestamp(start, tz="America/New_York")]
    if end:
        df = df[df.index < pd.Timestamp(end, tz="America/New_York") + pd.Timedelta(days=1)]
    return df


def cached_symbols() -> list[str]:
    return sorted(p.stem for p in BARS_DIR.glob("*.parquet")) if BARS_DIR.exists() else []
