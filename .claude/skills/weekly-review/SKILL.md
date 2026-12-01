---
name: weekly-review
description: The weekly review - last week's priorities against what happened, paper results versus backtest expectations, open experiments, raw/ and inbox triage, and at most three priorities for next week written into status.md. Use once a week, or when the owner asks "where are we?", "what next?" or "review".
---

# Weekly review

About 20 minutes. Output: an updated `wiki/status.md` and a short reply.

1. **Last week.** Read "This week" in `wiki/status.md`. Mark each item done or
   not, and why. Facts only.
2. **Missed days.** Any paper-trading day without a journal page? Run
   `daily-review` for it first.
3. **Numbers.** Fill this week's row in `wiki/ledger.md`. For each running
   paper experiment: trades so far, expectancy in R, max drawdown, and how
   that compares to its out-of-sample backtest. Flag it if paper is running
   below half the backtest expectancy after 50+ trades.
4. **Experiments.** Close any whose time box or trade count is reached (verdict
   per the `backtest` skill). If a paper experiment reached the
   `wiki/playbook/go-live.md` sample size, offer `go-live-check`.
5. **Triage.** File anything in `raw/` (`capture`). If the inbox has ideas and
   nothing is in BACKTESTING, suggest the most promising one for `new-strategy`.
6. **Next week.** At most three priorities, each concrete and finishable.
7. **Write it down.** Update `wiki/status.md` ("This week", "Next session
   starts with", "Last weekly review" with today's date). Add a `wiki/log.md`
   entry, run pytest and lint, commit and push.

Reply with three lines on where things stand, the numbers table, and next
week's three priorities. No essay.
