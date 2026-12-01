# Go-live gate — paper to real money

**Summary**: The checklist a strategy must pass before any real money, and the
rules for the first live weeks. Written on 2026-11-30, **before any results
existed**. Loosening it needs a [[decisions]] entry that says why, written
before looking at whether the strategy would then pass.

**Last updated**: 2026-11-30

---

## The gate

All must hold for **one strategy with frozen code and params**. The
`go-live-check` skill checks each one and cites the evidence.

| # | Criterion |
|---|---|
| 1 | Passed its out-of-sample backtest under [[testing]] |
| 2 | At least **20 trading days and 100 trades** of paper trading with no code or param change |
| 3 | Paper expectancy **> 0 after costs**, and at least half the out-of-sample backtest expectancy |
| 4 | Paper profit factor ≥ 1.1 |
| 5 | Paper max drawdown ≤ 10% |
| 6 | Paper results by week: no single week supplies more than half the profit |
| 7 | No unexplained bot errors, missed days or halts in the last 10 trading days |
| 8 | Every paper day has a reviewed [[journal]] page |
| 9 | The current US pattern-day-trader rule has been checked and the account type fits it ([[traps]]) |
| 10 | The owner has chosen a starting amount **they can afford to lose entirely**, written in [[decisions]]. Since 2026-11-30 this amount (the fun-money cap) and its preconditions are set in the MoneyBrain repo (`../MoneyBrain/wiki/fun-money.md`) |
| 11 | Added 2026-11-30 (a tightening, allowed): over the out-of-sample backtest, the strategy beats buy-and-hold SPY on Sharpe, and its annualized return beats T-bills (BIL) by a clear margin. Otherwise holding an index fund is the better use of the money ([[benchmarks]]) |

If any criterion fails, the verdict is NOT YET or KILL. Say which.

## First live weeks

- Live risk defaults from [[risk]]: 0.25% per trade, 1% daily loss limit, 5 trades a day.
- A daily review every live day for the first 20 days.
- **Back to paper** if live drawdown passes 5% of the starting amount, or live
  results trail paper by more than half after 50 trades.
- No adding money in the first 20 live days.
- The owner flips `TRADING_MODE=live` and sets `LIVE_CONFIRM` by hand. Claude
  never does ([[decisions]]).
