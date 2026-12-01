# Log

**Summary**: Append-only record of every working session, newest at the bottom.
Grep it; don't read it front to back once it's long.

**Last updated**: 2026-11-30

---

## 2026-11-30 — Lab set up

- Created the repo with a BusinessBrain-style wiki, skills, templates and lint.
- Wrote the code: Alpaca data download, `Bars` view, strategy interface,
  [[opening-range-breakout]], minute-bar backtester with a pessimistic fill
  model, risk rules, paper trader with kill switch, daily report, CLI.
- 11 unit tests pass. Random-walk control: ORB loses −0.09R/trade (costs
  only), so the backtester doesn't invent an edge from noise.
- Wrote the [[go-live]] gate before any results. Recorded setup choices in
  [[decisions]]. Read about [[jev]]; parked it until there is a baseline.
- Next: Alpaca keys, data download, `orb-baseline` experiment ([[status]]).

## 2026-11-30 — First backtest: ORB fails

- Owner set up the Alpaca paper account ($100k). Connection check passed.
  alpaca-py says the PDT flag was dropped after FINRA's intraday-margin
  change ([[traps]]).
- Downloaded two years of SIP minute bars for 10 symbols; data checked clean.
- Pre-registered [[orb-baseline]] (commit 9abff03), then ran 7 in-sample
  variants. All lost after costs; before costs, no edge (t = 0.54). Verdict
  FAIL; out-of-sample left unused. [[opening-range-breakout]] PARKED.
- Lessons: costs are ~0.04R/trade and dominate; ORB worked only in the
  volatile spring of 2025; the "SPY/QQQ looked best" subset is noise (t = 0.41).

## 2026-11-30 — Benchmarks added

- Owner asked about Jev and how results compare with SPY and long bonds.
  Pulled dividend-adjusted daily bars: in-sample SPY +21.7%, QQQ +27.8%, TLT
  −0.5%, AGG +6.5%, T-bills +4.9%, 60/40 +13.0% vs ORB −25.7% ([[benchmarks]]).
- Tightened [[go-live]] with criterion 11: beat buy-and-hold SPY on Sharpe
  and clearly beat T-bills. Jev still unused, waiting on a baseline ([[jev]]).
