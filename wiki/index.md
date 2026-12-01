# StockStuff wiki — index

**Summary**: The table of contents for everything this lab knows. It is the one
page loaded every session. Read it, then open only the pages you need.

**Last updated**: 2026-11-30

---

## Read these first

| Page | What it holds |
|---|---|
| [[status]] | **what is true right now**: the phase, this week, what the next session starts with |
| [[pipeline]] | every strategy, its stage and its next step. The dashboard |
| [[go-live]] | the written gate between paper and real money. **Written before any results** |

Before proposing anything, read [[decisions]] (what was chosen, killed or
parked, **and why**) and [[traps]].

## The method

| Page | What it holds |
|---|---|
| [[testing]] | the research ladder, data splits, the fill model, pass bars, what counts as evidence |
| [[risk]] | position sizing, daily loss limit, kill switch: the rules the code enforces |
| [[go-live]] | the gate to real money and the rules for the first live weeks |

## Strategies, experiments, days

Strategy pages live in `wiki/strategies/`, experiment pages in
`wiki/experiments/`. [[pipeline]] indexes both. Paper-trading days are indexed
in [[journal]].

## Tools

| Page | What it holds |
|---|---|
| [[alpaca]] | the broker and data source: accounts, keys, data feeds, limits |
| [[jev]] | TypeSafe's Jev model, and the plan to test it as a trade filter |

## Record

| Page | What it holds |
|---|---|
| [[benchmarks]] | what buy-and-hold SPY, QQQ, bonds and T-bills made over our test periods: the bar to beat |
| [[ledger]] | paper account results by week, and every real dollar spent |
| [[glossary]] | R, expectancy, drawdown, slippage, in/out-of-sample and the rest |
| [[log]] | append-only record of every session. Grep it; don't read it front to back |

## Skills, not wiki pages

Procedures live in `.claude/skills/` and are **invoked**, not paraphrased.

| Skill | Invoke it when |
|---|---|
| `capture` | an idea, link, file or observation needs filing |
| `new-strategy` | an inbox idea becomes a spec, code and tests |
| `backtest` | a strategy needs testing on history |
| `daily-review` | after each paper-trading day |
| `weekly-review` | once a week, or "where are we?" |
| `go-live-check` | real money comes up, or a paper period ends |

## How to work in this wiki

- **Answering a question**: read this index, open the pages it names, cite them.
  If the answer is not here, say so, then offer to file it.
- **Authority**: [[status]] and [[decisions]] beat everything else. The
  playbook beats the rest. A run folder or journal beats the wiki's summary.
- **Every change** updates the page and its **Last updated** line, updates this
  index if the page set changed, and appends to [[log]].
- **Page names** are lowercase-with-hyphens and unique across the wiki.
- **Linting**: `.venv/Scripts/python.exe wiki/lint.py`. Errors: broken links,
  orphans, format violations, strategies missing from [[pipeline]], experiments
  without a verdict line, dead `raw/` or `templates/` citations. Warnings:
  [[status]] older than 7 days, files waiting in `raw/`, journal days not reviewed.
