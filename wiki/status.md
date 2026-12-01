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
| 0. Setup | repo, wiki, code, tests, Alpaca paper keys in `.env`, data downloaded | **done** 2026-11-30 |
| 1. Research | at least one strategy passes an out-of-sample backtest ([[testing]]) | **in progress**: first strategy failed |
| 2. Paper | a passing strategy paper trades to the [[go-live]] sample size | not started |
| 3. Live, small | the owner signs off in [[decisions]]; live rules in [[go-live]] | not started |

## Active strategy

None. [[opening-range-breakout]] was PARKED on 2026-11-30 after
[[orb-baseline]] failed: −0.03R/trade after costs, no edge before costs. The
out-of-sample period (2026-01 → 2026-10) is still clean.

## Data on hand

SIP 1-minute bars, 2024-11-01 → 2026-11-27, for the 10-symbol default
universe: 519 trading days, no missing opens (checked 2026-11-30).

## This week (2026-11-30 → 12-06)

1. ~~Alpaca paper account and keys~~ done 2026-11-30 (owner).
2. ~~Download data, pre-register and run `orb-baseline`~~ done: FAIL.
3. **Pick the next strategy** from the [[pipeline]] inbox and spec it
   (`new-strategy`). Candidates: VWAP mean-reversion on SPY/QQQ, gap fade,
   ORB with a volatility filter.
4. **Optional, owner**: request early access to [[jev]].

## Next session starts with

- [ ] The owner's pick for the next strategy
- [ ] Optional: a one-day paper-trading smoke test of the bot with ORB at
      minimum size, to prove the order plumbing works (not evidence about
      the strategy)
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
