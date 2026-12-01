"""The bot's append-only daily journal: data/journal/YYYY-MM-DD.jsonl (committed)."""
from __future__ import annotations

import json
from datetime import datetime
from zoneinfo import ZoneInfo

from .config import JOURNAL_DIR, TZ


class Journal:
    def __init__(self, day: str):
        JOURNAL_DIR.mkdir(parents=True, exist_ok=True)
        self.path = JOURNAL_DIR / f"{day}.jsonl"

    def log(self, event: str, **fields) -> None:
        rec = {"t": datetime.now(ZoneInfo(TZ)).strftime("%H:%M:%S"), "event": event, **fields}
        with self.path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(rec, default=str) + "\n")
        print(f"[{rec['t']}] {event} " + " ".join(f"{k}={v}" for k, v in fields.items()))


def read(day: str) -> list[dict]:
    p = JOURNAL_DIR / f"{day}.jsonl"
    if not p.exists():
        return []
    return [json.loads(line) for line in p.read_text(encoding="utf-8").splitlines() if line.strip()]
