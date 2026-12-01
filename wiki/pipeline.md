# Pipeline — every strategy and where it is

**Summary**: The dashboard. Every strategy idea, from one-line inbox entry to
live, with its status and next step. Experiments are listed on each strategy's
own page.

**Last updated**: 2026-11-30

---

Statuses, in order: **INBOX** (one line, unjudged) → **QUEUED** (spec and code
exist) → **BACKTESTING** → **PAPER** → **LIVE**. Off-ramps: **PARKED** (with a
revive trigger) and **KILLED** (with the why), both recorded in [[decisions]].

## Inbox

Ideas captured with no judgment. `new-strategy` turns one into a spec.

| Date | Idea | Source |
|---|---|---|
| 2026-11-30 | VWAP mean-reversion: fade large moves away from VWAP in liquid ETFs | Claude, initial setup |
| 2026-11-30 | Gap fade: fade opening gaps of 1–3% in large caps that have no news | Claude, initial setup |
| 2026-11-30 | Jev as a trade filter on top of whichever rule-based strategy works first ([[jev]]) | owner, 2026-11-30 |

## In progress

| Strategy | Status | Latest result | Next step |
|---|---|---|---|
| [[opening-range-breakout]] | QUEUED | unit tests pass; random-walk control loses −0.09R/trade as expected | `orb-baseline` experiment on real data |

## Live

None.

## Graveyard

None yet. KILLED and PARKED strategies move here with a link to the
[[decisions]] entry.
