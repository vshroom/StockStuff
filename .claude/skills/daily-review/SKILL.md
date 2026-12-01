---
name: daily-review
description: Review one paper-trading day - pull fills from the broker and the bot's journal, compare against what the backtest rules would have done, write the day's wiki/journal page, update the ledger. Use after the market closes, when the owner asks "how did today go?", or when lint warns about unreviewed paper days.
---

# Daily review

Takes about 10 minutes. One page per day: `wiki/journal/YYYY-MM-DD.md`.

1. **Gather.**
   - The bot's log: `data/journal/YYYY-MM-DD.jsonl` (start, signals, orders,
     errors, halts, end).
   - The broker's view: `.venv/Scripts/python.exe -m stockstuff report --date YYYY-MM-DD`.
2. **Reconcile.** Every order in the journal should have fills in the report,
   and vice versa. Anything unexplained (a rejected order, a fill nobody
   ordered, a position still open after 15:55) is a bug: say it first.
3. **Compare to the backtest.** Once the day's SIP bars are available
   (the next day), run the backtest for that single day with the same params:
   `backtest --start D --end D --name paper-check-D`. Did it take the same
   trades? Different entries usually mean IEX vs SIP data; note it. This
   comparison is how the paper period tests the backtest.
4. **Write the page** from `templates/daily-review.md`. Numbers, each trade
   with its R, two lines on the market, one or two lines learned. Keep it short.
5. **Update** the row in `wiki/journal.md`, the week's row in
   `wiki/ledger.md`, and the paper experiment's running totals (trades,
   expectancy) on its page.
6. If something went wrong that cost money or a day, add it to `wiki/traps.md`
   under "Paid for".
7. Lint, commit ("Paper day YYYY-MM-DD: <takeaway>"), push.

Reply in three lines: the numbers, whether the bot behaved, the takeaway.
Don't draw conclusions about the strategy from one day; the running total on
the experiment page is what matters.
