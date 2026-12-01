# <strategy>-<what is tested>

**Summary**: one sentence: what question this experiment answers.

**Verdict**: PENDING

**Last updated**: YYYY-MM-DD

---

## Question

What exactly is being tested, against what baseline. Strategy: [[<strategy-page>]].

## Setup (fixed before running)

| Item | Value |
|---|---|
| Strategy and params | |
| Universe | |
| In-sample period | |
| Out-of-sample period | |
| Costs | 2 bps per side (plus a 5 bps check) |
| Starting equity | $100,000 (matches the paper account) |

## Pass bar (written and committed BEFORE any run)

Copy the defaults from [[testing]] and tighten if needed. Do not loosen.

| Measure | Bar |
|---|---|

## Variants tried

Every parameter set run, in order, with its in-sample headline numbers. The
count matters (see [[testing]]).

| # | Params | Trades | Exp. (R) | PF | t | Note |
|---|---|---|---|---|---|---|

## Results

In-sample (chosen variant) and out-of-sample, with the exact commands and run
folder names.

## Verdict and why

PASS / FAIL / INCONCLUSIVE, against the pass bar, criterion by criterion. What
was learned, and what the next experiment should be.
