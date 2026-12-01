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
| 2026-11-30 | ORB only on high-volatility days (e.g. VIX or prior-day range above a threshold). Hint found in [[orb-baseline]] data, so judge it on the clean out-of-sample period | [[orb-baseline]] |
| 2026-11-30 | Fewer, bigger trades: anything that trades less often per symbol so the ~0.04R cost per trade matters less | [[orb-baseline]] |

## In progress

None. Next: pick the next idea from the inbox (`new-strategy`).

## Live

None.

## Graveyard

| Strategy | Status | Why | Revive trigger |
|---|---|---|---|
| [[opening-range-breakout]] | PARKED 2026-11-30 | [[orb-baseline]] failed: −0.03R/trade after costs, ~0 before ([[decisions]]) | a volatility-filter experiment (inbox) |
