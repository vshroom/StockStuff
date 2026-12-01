"""Position sizing and the rules that stop trading for the day.

The defaults here are the ones in wiki/playbook/risk.md. Change both together.
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class RiskConfig:
    risk_per_trade: float = 0.005     # fraction of equity lost if the stop is hit
    max_position_frac: float = 0.25   # max notional of one position, as a fraction of equity
    daily_loss_limit: float = 0.02    # stop opening trades after losing this much of start-of-day equity
    max_trades_per_day: int = 10      # across all symbols


def position_size(equity: float, entry: float, stop: float, cfg: RiskConfig) -> int:
    """Whole shares such that hitting the stop loses about risk_per_trade of equity,
    capped so one position never exceeds max_position_frac of equity."""
    per_share = abs(entry - stop)
    if equity <= 0 or entry <= 0 or per_share <= 0:
        return 0
    by_risk = equity * cfg.risk_per_trade / per_share
    by_cap = equity * cfg.max_position_frac / entry
    return max(0, int(min(by_risk, by_cap)))


def halt_reason(day_start_equity: float, equity: float, trades_today: int,
                cfg: RiskConfig) -> str | None:
    """Why no new trade may be opened right now, or None if trading may continue."""
    if equity <= day_start_equity * (1 - cfg.daily_loss_limit):
        return f"daily loss limit hit ({cfg.daily_loss_limit:.1%} of start-of-day equity)"
    if trades_today >= cfg.max_trades_per_day:
        return f"max trades per day reached ({cfg.max_trades_per_day})"
    return None
