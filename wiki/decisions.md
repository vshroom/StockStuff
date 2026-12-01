# Decisions — what was chosen, killed or parked, and why

**Summary**: Every decision that shapes the lab, newest first, with the reason.
Check here before proposing anything; a KILLED idea comes back only with new
information.

**Last updated**: 2026-11-30

---

## 2026-11-30 — Real money is managed in MoneyBrain

The owner's real finances now live in a separate private repo, MoneyBrain.
StockStuff stays a fake-money lab. Any real trading money is capped and
gated there (its fun-money page: emergency fund full, no high-interest debt,
an amount the owner can lose entirely) on top of [[go-live]] here.

## 2026-11-30 — Strategies must beat buy-and-hold, not just zero

The owner asked how results compare with holding SPY and long bonds. Over the
ORB in-sample period SPY made +21.7%, T-bills +4.9%, ORB −25.7%
([[benchmarks]]). Added [[go-live]] criterion 11: a strategy must beat
buy-and-hold SPY on Sharpe and clearly beat T-bills. This tightens the gate,
which is allowed; loosening is not.

## 2026-11-30 — Opening-range breakout PARKED

[[orb-baseline]] failed in-sample: all 7 pre-planned variants lost money after
costs (best −0.028R/trade), and before costs it was +0.011R, t = 0.54 — no
edge. The out-of-sample period (2026-01 → 2026-10) was **not** used, so it
stays clean for the next experiment. Not KILLED because the strategy made
money in the volatile spring of 2025; a volatility filter is the revive
trigger, tested as its own experiment.

## 2026-11-30 — Backtest equity $100k

The paper account starts at $100,000, so the backtest default matches it.
Sizing is a percentage of equity, so this changes dollar figures only.

## 2026-11-30 — Setup decisions

- **Alpaca for paper trading and data.** Free paper account with a real API,
  free historical minute data, and the same code goes live by swapping keys.
  Alternatives considered: Interactive Brokers (more powerful, much harder API,
  not needed yet), yfinance (no reliable minute history beyond a few weeks, no
  paper trading). See [[alpaca]].
- **Python, one codebase for backtest and paper.** Strategies see the same
  `Bars` object in both, which rules out lookahead by construction and keeps
  paper results comparable to the backtest.
- **First strategy: [[opening-range-breakout]].** Simple, well documented,
  few parameters (so less room to overfit), trades once a day per symbol. A
  good first thing to learn the whole loop on, not a bet that it works.
- **The go-live gate is written before any results** ([[go-live]]). Written
  now so that results can't bend it later.
- **Jev waits until a rule-based strategy has a measured baseline.** Then it
  gets tested as a filter in a with/without experiment on the same data. Adding
  it first would leave nothing to compare against. See [[jev]].
- **Claude never switches to live or places real orders.** Live mode needs two
  settings only the owner sets by hand (`TRADING_MODE`, `LIVE_CONFIRM`).
- **Repo**: its own private GitHub repo, `vshroom/StockStuff`, beside the other
  project folders, set up like BusinessBrain (wiki, skills, templates, lint).
