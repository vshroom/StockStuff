"""Paths, settings and the paper/live guard."""
from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
DATA = REPO / "data"
BARS_DIR = DATA / "bars"
JOURNAL_DIR = DATA / "journal"
RUNS_DIR = DATA / "runs"
KILL_FILE = REPO / "KILL"  # create this file to halt the bot and flatten everything

TZ = "America/New_York"
MARKET_OPEN_MIN = 9 * 60 + 30    # 09:30 ET
MARKET_CLOSE_MIN = 16 * 60       # 16:00 ET
FLATTEN_MIN = 15 * 60 + 55       # 15:55 ET: every position is closed by here

DEFAULT_UNIVERSE = ["SPY", "QQQ", "AAPL", "MSFT", "NVDA", "AMD", "TSLA", "META", "AMZN", "GOOGL"]

LIVE_CONFIRM_VALUE = "I_ACCEPT_REAL_LOSSES"


def _load_dotenv() -> None:
    try:
        from dotenv import load_dotenv
    except ImportError:
        return
    load_dotenv(REPO / ".env")


@dataclass(frozen=True)
class Settings:
    api_key: str
    secret_key: str
    mode: str                 # "paper" or "live"
    feed_historical: str      # "sip" or "iex"
    feed_live: str

    @property
    def paper(self) -> bool:
        return self.mode != "live"


def settings() -> Settings:
    _load_dotenv()
    key = os.environ.get("ALPACA_API_KEY", "").strip()
    secret = os.environ.get("ALPACA_SECRET_KEY", "").strip()
    if not key or not secret:
        raise SystemExit("Set ALPACA_API_KEY and ALPACA_SECRET_KEY in .env (copy .env.example).")
    mode = os.environ.get("TRADING_MODE", "paper").strip().lower()
    if mode not in ("paper", "live"):
        raise SystemExit(f"TRADING_MODE must be 'paper' or 'live', got {mode!r}.")
    if mode == "live" and os.environ.get("LIVE_CONFIRM", "").strip() != LIVE_CONFIRM_VALUE:
        raise SystemExit(
            "TRADING_MODE=live but LIVE_CONFIRM is not set. Live trading must pass "
            "wiki/playbook/go-live.md first, and only the owner sets LIVE_CONFIRM.")
    return Settings(
        api_key=key,
        secret_key=secret,
        mode=mode,
        feed_historical=os.environ.get("DATA_FEED_HISTORICAL", "sip").strip().lower(),
        feed_live=os.environ.get("DATA_FEED_LIVE", "iex").strip().lower(),
    )
