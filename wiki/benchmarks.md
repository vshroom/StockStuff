# Benchmarks — what doing nothing would have made

**Summary**: Buy-and-hold returns of index, bond and cash ETFs over the same
periods as our backtests. Every strategy is compared against these: an
intraday strategy has to beat holding SPY or T-bills, not just beat zero.

**Last updated**: 2026-11-30

---

Source: Alpaca daily bars, adjusted for splits and dividends, pulled
2026-11-30. Sharpe is daily, annualized (BIL's is huge only because its
volatility is near zero).

## In-sample period, 2024-11-01 → 2025-12-31

| Holding | Total return | Max drawdown | Sharpe |
|---|---|---|---|
| SPY (S&P 500) | +21.7% | 18.8% | 1.00 |
| QQQ (Nasdaq 100) | +27.8% | 22.8% | 1.04 |
| TLT (20+ yr Treasuries) | −0.5% | 9.4% | 0.03 |
| IEF (7–10 yr Treasuries) | +6.7% | 4.0% | 1.00 |
| AGG (US bond market) | +6.5% | 3.2% | 1.19 |
| BIL (T-bills, ~cash) | +4.9% | 0.0% | — |
| 60/40 SPY/TLT, daily rebalance | +13.0% | 12.7% | 0.90 |
| **ORB v1 (our strategy)** | **−25.7%** | **35.9%** | **−1.20** |

## Full download, 2024-11-01 → 2026-11-27

| Holding | Total return | Max drawdown | Sharpe |
|---|---|---|---|
| SPY | +31.0% | 18.8% | 0.84 |
| QQQ | +35.9% | 22.8% | 0.75 |
| TLT | −3.5% | 12.5% | −0.09 |
| IEF | +5.1% | 6.8% | 0.46 |
| AGG | +6.2% | 4.6% | 0.67 |
| BIL | +8.5% | 0.0% | — |
| 60/40 SPY/TLT | +17.0% | 12.7% | 0.70 |

## Why intraday strategies start behind

- A day trader is flat every night, so they never earn the market's
  overnight return. Research has long found that a large share of US stock
  returns accrue overnight, between the close and the next open (unverified
  here; worth testing on our own data).
- Costs are paid on every round trip: about 0.04R per trade in [[orb-baseline]].
- The money sitting in cash during the day earns about what BIL earns, so
  the honest bar is "beat T-bills plus the risk taken", and the practical
  bar is "beat holding SPY".

See [[go-live]] criterion 11.
