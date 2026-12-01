# orb-baseline

**Summary**: Does the opening-range breakout, close to its textbook defaults,
make money after costs on 10 liquid US stocks and ETFs over two years of minute
data?

**Verdict**: FAIL (2026-11-30) — no in-sample variant was positive after costs,
so the out-of-sample period was not used and stays clean.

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

All in-sample (2024-11-01 → 2025-12-31), 2 bps per side, run on 2026-11-30.
Run folders are `data/runs/20261130-2216xx-orb-baseline-is-<n>` (git-ignored).

| # | Params | Trades | Exp. (R) | PF | t | Note |
|---|---|---|---|---|---|---|
| v1 | defaults | 2469 | −0.032 | 0.91 | −1.64 | net −$25.7k, max DD 35.9%; costs $21.2k |
| v2 | range 5 min | 2579 | −0.047 | 0.94 | −2.10 | shorts lost $17.2k, longs about flat |
| v3 | range 30 min | 2157 | −0.042 | 0.87 | −2.28 | |
| v4 | target 1.5R | 2472 | −0.028 | 0.90 | −1.49 | |
| v5 | target 3R | 2469 | −0.032 | 0.90 | −1.56 | |
| v6 | long only | 1446 | −0.030 | 0.91 | −1.17 | max DD 20.6% |
| v7 | short only | 1445 | −0.038 | 0.88 | −1.43 | |

Seven variants. The planned "combination of whatever helped" was skipped:
nothing helped.

## Results

The headline command:

    .venv/Scripts/python.exe -m stockstuff backtest --start 2024-11-01 --end 2025-12-31 --name orb-baseline-is-v1

Diagnostics on v1 (not variants for selection, just looking):

- **Zero costs**: +0.011R per trade, t = 0.54. Before costs there is no
  measurable edge. Costs average **0.043R per trade**, bigger than any edge.
- **By exit**: 1351 trades ran to the 15:55 close (avg +0.25R), 868 stopped out
  (−1.03R), only 250 reached the 2R target (+1.91R). Most breakouts drift
  rather than run.
- **By symbol** (net R per trade): GOOGL +0.053, TSLA +0.058, SPY +0.033,
  QQQ +0.015, AMZN +0.009; AMD −0.122, AAPL −0.098, NVDA −0.088, MSFT −0.079,
  META −0.076. SPY and QQQ looked best *before* costs (+0.125R, +0.094R).
  But SPY + QQQ together net only +0.022R, t = 0.41: noise, after picking the
  best 2 of 10.
- **By month** (total R): positive only in 2025-02 (+47.5), 2025-03 (+24.9)
  and 2025-04 (+24.0), the high-volatility spring. Every other month lost,
  worst 2025-06 (−36.7) and 2025-11 (−34.4).

## Verdict and why

**FAIL.** Every variant has negative expectancy after costs; none comes close
to the gate (> +0.05R, t ≥ 2.0) for spending the out-of-sample run. Before
costs, the strategy is a coin flip.

What was learned:

1. **Costs decide intraday strategies.** At this trade size, 2 bps per side is
   ~0.04R per trade. An edge has to be clearly bigger than that.
2. **Textbook ORB on large caps had no edge in 2024–25.** Consistent with it
   being widely known and traded.
3. **The one hint is regime**: it worked in the volatile spring of 2025.
   A volatility filter is a hypothesis worth its own experiment, but it was
   found by looking at this data, so it must be judged on the clean
   out-of-sample period.
4. **The SPY/QQQ "winner" is a trap to avoid**: picking the best 2 of 10
   symbols after the fact always finds something.

For context ([[benchmarks]]): over the same period buy-and-hold SPY made
+21.7% and T-bills +4.9%, against ORB v1's −25.7%.

Next: see [[pipeline]] for the follow-up ideas this raised.
