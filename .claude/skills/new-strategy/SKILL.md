---
name: new-strategy
description: Turn a strategy idea into a written spec, working code and unit tests, ready for its first backtest. Use when the owner says "turn X into a strategy", "let's try X", or picks an idea from the pipeline inbox.
---

# New strategy

Output: a strategy page in `wiki/strategies/`, a class in
`src/stockstuff/strategies/`, tests, and the pipeline row moved to QUEUED.

1. **Check history.** Read `wiki/decisions.md` and the pipeline Graveyard. If a
   similar strategy was KILLED, say what is different this time or stop.
2. **Research briefly.** What is known about this kind of strategy: where it
   comes from, typical results, why it might have stopped working. Cite
   sources; mark anything unchecked `(unverified)`. Save useful sources in `raw/`.
3. **Write the hypothesis first.** Why should the edge exist, and who loses to
   it? If there's no good answer, say so to the owner before coding; a
   strategy without a reason is a data-mining exercise.
4. **Write the spec** from `templates/strategy.md`. Rules numbered and
   unambiguous; as few parameters as possible (each one is a way to overfit);
   every default with a reason.
5. **Code it** as a `Strategy` subclass (see `strategies/base.py` and `orb.py`).
   - Decide only on `bars` passed in: the last bar is the one that just closed.
   - Keep per-day state in `reset()`. No reading files, clocks or other symbols.
   - Register it in `strategies/__init__.py`.
6. **Test it** in `tests/` on synthetic bars: each entry rule, each exit, a day
   that should produce no trade, and the random-walk control (it must lose
   about its costs on random prices; copy the pattern from the ORB control).
7. **Update** the pipeline (inbox row → In progress, QUEUED), the index if
   needed, and offer the `backtest` skill as the next step.
