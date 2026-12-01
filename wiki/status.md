# Status — what is true now

**Summary**: The cross-session handoff: the goal, the phase, this week's
priorities and what the next session starts with. **Update this page at the end
of every working session.**

**Last updated**: 2026-11-30

---

## The goal

Find out, honestly, whether an automated intraday strategy can make money after
costs. If one passes [[go-live]], trade it with a small amount of real money
under the live rules there. If none does, the win is the knowledge and the tool.

## Phases

| Phase | What done looks like | State |
|---|---|---|
| 0. Setup | repo, wiki, code, tests, Alpaca paper keys in `.env`, data downloaded | **in progress**: everything but the keys and data |
| 1. Research | at least one strategy passes an out-of-sample backtest ([[testing]]) | not started |
| 2. Paper | a passing strategy paper trades to the [[go-live]] sample size | not started |
| 3. Live, small | the owner signs off in [[decisions]]; live rules in [[go-live]] | not started |

## Active strategy

[[opening-range-breakout]], status QUEUED: coded and unit-tested, not yet
backtested on real data.

## This week (2026-11-30 → 12-06)

1. **Owner**: make the free Alpaca account, switch to Paper, create API keys,
   copy `.env.example` to `.env` and paste them in ([[alpaca]]).
2. **Claude**: download about two years of minute bars for the default
   universe, then write the first experiment page for the ORB baseline with its
   pass bar *before* running it (`backtest` skill).
3. **Owner, optional**: request early access to [[jev]] if you want it ready
   for the filter experiment later.

## Next session starts with

- [ ] Are the Alpaca keys in `.env`? If yes: `fetch --start 2024-11-01`
- [ ] Write `orb-baseline` experiment page, commit it, then run in-sample
- [ ] Decide how the bot runs each market day: the owner starts it by hand,
      or a Windows scheduled task does (needs the owner's OK)

## Known gaps in the code

- The backtester sizes each symbol-day from start-of-day equity and applies the
  daily loss limit in symbol order, not true time order ([[testing]]).
- Live paper data is IEX-only (a few percent of volume) while history is
  full-market SIP. Expect paper fills and signals to differ a little from the
  backtest ([[alpaca]], [[traps]]).

## Health

| Check | Baseline |
|---|---|
| `pytest` | 11 passed (2026-11-30) |
| `wiki/lint.py` | clean (2026-11-30) |
| Last weekly review | never run |
