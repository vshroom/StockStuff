---
name: backtest
description: Run a properly controlled backtest experiment on a strategy - pass bar written and committed first, tuning in-sample only, one out-of-sample run, costs stress-tested, verdict recorded. Use when the owner says "backtest X", "does X work?", "try param Y", or a strategy is QUEUED.
---

# Backtest experiment

The method is `wiki/playbook/testing.md`. This is the procedure.

## 1. Before any run

1. Check data is cached: `ls data/bars`. If not, fetch it:
   `.venv/Scripts/python.exe -m stockstuff fetch --start 2024-11-01` (needs `.env` keys).
2. Create `wiki/experiments/<strategy>-<what>.md` from `templates/experiment.md`.
   Fill in the question, setup and **pass bar** (defaults from testing.md;
   tighten if there's a reason, never loosen). Link it from the strategy page.
3. **Commit that page now**, with a message like "Pre-register <name>". Git
   history is the proof the bar came before the results. Tell the owner the
   bar in one line.

## 2. In-sample

    .venv/Scripts/python.exe -m stockstuff backtest --strategy <s> --start <is-start> --end <is-end> --name <exp>-is-v1 [--param k=v ...]

- Log **every** run in "Variants tried", including bad ones.
- Explore with intent: one change at a time, each with a reason. Stop at ~10
  variants unless there is a reason to go on (and raise the t bar, testing.md).
- Look past the totals: open `data/runs/<folder>/trades.csv` and check results
  by month, by symbol, by side, and by exit reason. A strategy that only works
  on one symbol or one month isn't working.
- Pick the variant to take forward **and write why** before step 3.

## 3. Out-of-sample: once

Same command with the out-of-sample dates and the frozen params, then the same
command with `--slippage-bps 5`. Record both. Do not tweak and re-run; a tweak
is a new experiment with a new page.

## 4. Verdict

- Check each pass-bar line: PASS or FAIL, with the number.
- **PASS** → strategy status BACKTESTING → PAPER candidate; propose starting
  a paper experiment (its own page, with paper pass bars from `wiki/playbook/go-live.md`).
- **FAIL** → say plainly what failed. Next experiment, PARKED, or KILLED (with
  a `wiki/decisions.md` entry).
- **INCONCLUSIVE** (too few trades) → say what data would settle it.
- Update the experiment page's **Verdict** line, the strategy page's table and
  Status, `wiki/pipeline.md`, `wiki/status.md`, `wiki/log.md`. Lint, commit, push.

Report to the owner in plain words: what was tested, the headline numbers in
R and dollars, the verdict, and what it means. Define any term they may not know.
