"""Strategy registry. Add a new strategy here after its wiki spec exists."""
from __future__ import annotations

from .base import Signal, Strategy
from .orb import OpeningRangeBreakout

REGISTRY: dict[str, type[Strategy]] = {
    OpeningRangeBreakout.name: OpeningRangeBreakout,
}


def make(name: str, params: dict | None = None) -> Strategy:
    try:
        cls = REGISTRY[name]
    except KeyError:
        raise SystemExit(f"Unknown strategy {name!r}. Known: {', '.join(sorted(REGISTRY))}")
    return cls(params=dict(params or {}))


__all__ = ["REGISTRY", "Signal", "Strategy", "make"]
