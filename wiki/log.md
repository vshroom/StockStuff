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
