# Decisions — what was chosen, killed or parked, and why

**Summary**: Every decision that shapes the lab, newest first, with the reason.
Check here before proposing anything; a KILLED idea comes back only with new
information.

**Last updated**: 2026-11-30

---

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
