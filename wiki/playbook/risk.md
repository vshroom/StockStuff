# Risk — the rules the code enforces

**Summary**: Position sizing, the daily loss limit, the trade cap and the kill
switch. These defaults live in `src/stockstuff/risk.py`; change both together
and record why in [[decisions]].

**Last updated**: 2026-11-30

---

| Rule | Paper default | Live default (see [[go-live]]) | Why |
|---|---|---|---|
| Risk per trade | 0.5% of equity | 0.25% | a 10-loss streak costs about 5% (2.5% live), survivable |
| Max position size | 25% of equity | 25% | no single stock dominates the account |
| Daily loss limit | 2% of start-of-day equity | 1% | stop the bleeding on a bad day; no revenge trading |
| Max trades per day | 10 across all symbols | 5 | caps damage from a bug firing repeatedly |
| Flat by | 15:55 ET | 15:55 ET | day trading means no overnight risk |

**Sizing.** Shares = (equity × risk per trade) ÷ (entry − stop), capped by the
max position size. So a wide stop means fewer shares, and every trade risks
about the same dollars. That's why results are measured in R ([[glossary]]).

**Kill switch.** Create an empty file named `KILL` in the repo root. On its
next loop (about every 15 seconds) the bot cancels orders, closes every
position and opens nothing new. Delete the file to allow trading the next day.

**Halts are logged** in the day's journal and reviewed in `daily-review`. A
halt from a bug goes in [[traps]].
