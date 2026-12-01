"""Performance numbers. Definitions are in wiki/glossary.md."""
from __future__ import annotations

import math

import numpy as np
import pandas as pd


def max_drawdown(equity: pd.Series) -> float:
    """Largest peak-to-trough fall, as a positive fraction (0.12 = 12%)."""
    if equity.empty:
        return 0.0
    peak = equity.cummax()
    return float(((peak - equity) / peak).max())


def summarize(trades: pd.DataFrame, equity: pd.Series, start_equity: float,
              benchmark: dict | None = None) -> dict:
    out: dict = {"start_equity": start_equity, "days": int(len(equity))}
    if trades.empty:
        out.update(trades=0, note="no trades")
        return out

    pnl = trades["pnl"]
    wins, losses = pnl[pnl > 0], pnl[pnl <= 0]
    gross_loss = -losses.sum()
    end = float(equity.iloc[-1]) if not equity.empty else start_equity
    daily = pd.concat([pd.Series([start_equity]), equity.reset_index(drop=True)]).pct_change().dropna()
    sharpe = float(daily.mean() / daily.std() * math.sqrt(252)) if daily.std() > 0 else 0.0

    out.update(
        trades=int(len(trades)),
        trades_per_day=round(len(trades) / max(len(equity), 1), 2),
        win_rate=round(float((pnl > 0).mean()), 3),
        avg_win=round(float(wins.mean()), 2) if len(wins) else 0.0,
        avg_loss=round(float(losses.mean()), 2) if len(losses) else 0.0,
        expectancy_r=round(float(trades["r"].mean()), 3),
        expectancy_usd=round(float(pnl.mean()), 2),
        profit_factor=round(float(wins.sum() / gross_loss), 2) if gross_loss > 0 else float("inf"),
        net_pnl=round(float(pnl.sum()), 2),
        total_costs=round(float(trades["costs"].sum()), 2),
        total_return=round(end / start_equity - 1, 4),
        max_drawdown=round(max_drawdown(pd.concat([pd.Series([start_equity]), equity])), 4),
        sharpe_daily=round(sharpe, 2),
        exit_reasons=trades["exit_reason"].value_counts().to_dict(),
        by_side={k: round(float(v), 2) for k, v in trades.groupby("side")["pnl"].sum().items()},
    )
    # Rough check on whether the edge is distinguishable from noise: the t-stat
    # of mean R. Under ~2 means "could easily be luck". See wiki/playbook/testing.md.
    r = trades["r"].to_numpy(float)
    if len(r) > 1 and np.std(r, ddof=1) > 0:
        out["t_stat_r"] = round(float(np.mean(r) / (np.std(r, ddof=1) / math.sqrt(len(r)))), 2)
    if benchmark:
        out["buy_and_hold"] = {k: round(v, 4) for k, v in benchmark.items()}
    return out


def format_metrics(m: dict) -> str:
    keys = ["trades", "trades_per_day", "win_rate", "avg_win", "avg_loss", "expectancy_r",
            "expectancy_usd", "profit_factor", "t_stat_r", "net_pnl", "total_costs",
            "total_return", "max_drawdown", "sharpe_daily", "exit_reasons", "by_side",
            "buy_and_hold", "days", "note"]
    return "\n".join(f"  {k:<16} {m[k]}" for k in keys if k in m)
