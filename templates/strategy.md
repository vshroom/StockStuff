# <Strategy name>

**Summary**: one or two sentences: what it trades, when, and how it exits.

**Status**: QUEUED — <one line on where it stands>

**Last updated**: YYYY-MM-DD

---

## Hypothesis

Why should this edge exist? Who is on the other side of the trade, and why do
they keep losing to it? Why hasn't it been competed away?

## Rules (code: `src/stockstuff/strategies/<file>.py`)

Numbered, unambiguous. Two people reading this should write the same code.

1. Universe and time window
2. Entry condition (decided on a completed bar's close)
3. Stop
4. Target / exit
5. Max trades per day

| Param | Default | Why this value |
|---|---|---|

## Experiments

| Experiment | Period | Verdict |
|---|---|---|

## Notes

Ideas for variations (one change per experiment), observations from paper days.
