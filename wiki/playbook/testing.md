# Testing — how a strategy earns trust

**Summary**: The research ladder from idea to paper trading, the data split,
the backtester's fill model, and the default pass bars. The `backtest` skill
follows this page.

**Last updated**: 2026-11-30

---

## The ladder

Each rung is cheaper than the next. A strategy climbs only by passing a bar
written down before the test ran.

1. **Spec**: rules precise enough that two people would code the same thing.
   Includes the hypothesis: *why* the edge should exist and who is on the
   other side of the trade. (`new-strategy`)
2. **Unit tests** on synthetic bars: entries, exits, edge cases. Plus the
   **random-walk control**: on random prices the strategy must lose about its
   costs. If it makes money on noise, there is a bug.
3. **In-sample backtest**: the only data that may be used for tuning.
4. **Out-of-sample backtest**: run **once**, with params frozen from step 3.
5. **Paper trading** on Alpaca to the sample size in [[go-live]].
6. **Live, small**: only via [[go-live]].

## Data split

Default for the first round, with history starting 2024-11-01:

| Period | Dates | Use |
|---|---|---|
| In-sample | 2024-11-01 → 2025-12-31 | tune and explore freely |
| Out-of-sample | 2026-01-01 → the last full month | one run per experiment, then it's spent |
| Forward | paper trading from today | the real test |

Once an out-of-sample period has been looked at for a strategy, it's no longer
clean for later versions of that strategy. Say so on the experiment page.

## Default pass bars

An experiment page may set stricter bars; it may not loosen these without a
[[decisions]] entry.

| Measure | Out-of-sample bar |
|---|---|
| Trades | ≥ 100 |
| Expectancy (after 2 bps costs) | > +0.05R per trade |
| Profit factor | ≥ 1.15 |
| t-stat of mean R | ≥ 2.0 (with variants tried counted: see below) |
| Max drawdown | ≤ 15% |
| Still positive at 5 bps slippage | yes |
| No single month delivers more than half the profit | yes |

**Variants tried.** If you tried N parameter sets in-sample and kept the best,
the best one's numbers are inflated. Rule of thumb: for N > 10, require a
t-stat ≥ 2.5 in-sample before spending the out-of-sample run.

## The fill model (what the backtester assumes)

- Signal on a bar's close; entry at the **next** bar's open plus slippage.
- Stops fill at the stop price, or at the open if the bar gaps through it, plus slippage.
- Targets are limit orders: they fill at the target, no slippage.
- If one bar touches both stop and target, **the stop wins** (pessimistic).
- Everything is closed at the 15:55 ET bar's close.
- Slippage defaults to 2 bps per side; Alpaca charges no commission.

Known simplifications: each symbol-day is sized from start-of-day equity; the
daily loss limit and max trades are applied in symbol order, not time order;
no short-borrow availability check; no regulatory sell fees. These flatter
results slightly. Fix them before trusting a marginal strategy.

## What counts as evidence

A run folder in `data/runs/` (git-ignored, so the experiment page copies the
numbers and the exact command), a paper day in `data/journal/`, or a cited
source. "It looked good on the chart" is not evidence.
