---
name: go-live-check
description: Check a strategy against the written go-live gate, criterion by criterion with evidence, and give a verdict (GO for the owner to decide, NOT YET, or KILL). Use when the owner asks about trading real money, "are we ready?", or when a paper experiment reaches its sample size. Never flips the bot to live.
---

# Go-live check

The gate is `wiki/playbook/go-live.md`. It was written before any results;
apply it as written.

1. **Name the candidate**: one strategy, one frozen version (commit hash), one
   paper experiment page.
2. **Check every criterion** in the gate. For each: PASS or FAIL, the number,
   and the evidence (experiment page, journal days, run folder). No rounding
   up, no "basically passes".
3. **Check the rule changes.** `git log` on the strategy file and params since
   the paper experiment started. Any change after the start means the paper
   clock should have restarted; if it didn't, criterion 2 fails.
4. **The PDT and account check** (criterion 9): look up the current US pattern
   day trader rule and Alpaca's account requirements, cite the source and the
   date, and say what it means for the owner's planned starting amount.
5. **Verdict.**
   - **GO (owner decides)**: every criterion passes. Lay out the live rules
     from the gate and `wiki/playbook/risk.md`, and the back-to-paper triggers.
     The owner sets `TRADING_MODE=live` and `LIVE_CONFIRM` in `.env` by hand,
     with live keys, and records the decision and the starting amount in
     `wiki/decisions.md`. **You never edit `.env`, never set those values and
     never place an order.**
   - **NOT YET**: name the failing criteria and what would fix each (usually:
     more paper days).
   - **KILL**: the paper results contradict the backtest in a way more time
     won't fix. Record it in `wiki/decisions.md`.
6. Record the check on the experiment page, update `wiki/status.md` and
   `wiki/log.md`, lint, commit, push.

Be blunt. You can explain trade-offs and risks, but you're not a financial
adviser, and whether to risk real money is the owner's decision.
