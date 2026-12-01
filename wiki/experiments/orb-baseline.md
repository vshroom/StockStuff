# orb-baseline

**Summary**: Does the opening-range breakout, close to its textbook defaults,
make money after costs on 10 liquid US stocks and ETFs over two years of minute
data?

**Verdict**: PENDING

**Last updated**: 2026-11-30

---

## Question

Is there any edge in [[opening-range-breakout]] worth paper trading? Baseline:
zero expectancy after costs (the random-walk control lost −0.09R/trade, which is
roughly what costs alone do).

## Setup (fixed before running)

| Item | Value |
|---|---|
| Strategy and params | `orb`, defaults: range 15 min, target 2R, last entry 11:30, range 0.2%–3%, both directions |
| Universe | SPY, QQQ, AAPL, MSFT, NVDA, AMD, TSLA, META, AMZN, GOOGL (hand-picked liquid names: survivorship bias flatters longs, [[traps]]) |
| Data | Alpaca SIP 1-minute bars, split-adjusted, regular hours only |
| In-sample period | 2024-11-01 → 2025-12-31 |
| Out-of-sample period | 2026-01-01 → 2026-10-31 (the last full month, per [[testing]]) |
| Costs | 2 bps per side, plus a 5 bps check |
| Starting equity | $100,000 (matches the paper account) |
| Risk | defaults from [[risk]]: 0.5% per trade, 25% max position, 2% daily loss limit, 10 trades/day |

## Pass bar (written and committed BEFORE any run)

The defaults from [[testing]], unchanged, applied to the **out-of-sample** run:

| Measure | Bar |
|---|---|
| Trades | ≥ 100 |
| Expectancy after 2 bps | > +0.05R per trade |
| Profit factor | ≥ 1.15 |
| t-stat of mean R | ≥ 2.0 |
| Max drawdown | ≤ 15% |
| Expectancy at 5 bps | > 0 |
| No single month delivers more than half the profit | yes |

To spend the out-of-sample run, the chosen in-sample variant must first show
expectancy > +0.05R and t ≥ 2.0 (t ≥ 2.5 if more than 10 variants were tried).
If no variant clears that, the verdict is FAIL without touching out-of-sample,
and the out-of-sample period stays clean for the next idea.

**Exploration plan** (at most ~10 variants, one change at a time):
v1 defaults → range 5 / 30 min → target 1.5R / 3R → long only / short only →
one combination of whatever helped.

## Variants tried

| # | Params | Trades | Exp. (R) | PF | t | Note |
|---|---|---|---|---|---|---|

## Results

Not run yet.

## Verdict and why

Pending.
