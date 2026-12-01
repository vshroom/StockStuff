# StockStuff

A private lab for learning automated day trading: design intraday strategies,
backtest them honestly on real minute data, paper trade the survivors on
Alpaca, and keep everything learned in a wiki. Real money only after a written
go-live gate is passed.

It is run with [Claude Code](https://claude.com/claude-code). Open this folder
in Claude Code and talk to it:

| Say | What happens |
|---|---|
| "I have a strategy idea: ..." / pastes a link | filed in the inbox, no judgment (`capture`) |
| "turn X into a strategy" | a full spec, the code, tests (`new-strategy`) |
| "backtest X" | pass bar written first, in-sample then out-of-sample, a verdict (`backtest`) |
| "how did today go?" | the day's paper trades reviewed against expectations (`daily-review`) |
| "weekly review" / "where are we?" | the numbers, open experiments, next three priorities (`weekly-review`) |
| "are we ready for real money?" | the go-live gate, criterion by criterion (`go-live-check`) |

## Setup

1. Make a free account at [alpaca.markets](https://alpaca.markets), switch to
   the **Paper** account, and create API keys.
2. `copy .env.example .env` and paste the keys in. `.env` is git-ignored.
3. Python environment (uses [uv](https://docs.astral.sh/uv/)):

   ```powershell
   uv venv --python 3.12 .venv
   uv pip install --python .venv\Scripts\python.exe -e ".[dev]"
   ```
4. Check it: `.venv\Scripts\python.exe -m pytest -q`

## Using it

```powershell
# download two years of minute bars for the default universe
.venv\Scripts\python.exe -m stockstuff fetch --start 2024-11-01

# backtest the opening-range breakout on the in-sample period
.venv\Scripts\python.exe -m stockstuff backtest --strategy orb --start 2024-11-01 --end 2025-12-31

# paper trade it today (start before 09:30 ET; it stops itself at 15:55 ET)
.venv\Scripts\python.exe -m stockstuff paper --strategy orb

# the day's fills and P&L
.venv\Scripts\python.exe -m stockstuff report
```

**Emergency stop:** create an empty file named `KILL` in the repo root. The bot
closes every position and opens nothing new until the file is removed.

## Layout

```
CLAUDE.md           how Claude runs this lab (read automatically)
src/stockstuff/     data, strategies, backtester, paper trader, risk rules
tests/              pytest on synthetic bars
data/journal/       the bot's log of every paper day (committed)
wiki/index.md       table of contents, the entry point
wiki/status.md      what is true right now: the handoff between sessions
wiki/pipeline.md    every strategy and where it is in the funnel
wiki/playbook/      how we test, the risk rules, the go-live gate
wiki/strategies/    one page per strategy
wiki/experiments/   one page per test, pass bar written first
wiki/journal/       one page per paper-trading day
raw/                drop zone for links, papers, notes
templates/          page skeletons
.claude/skills/     the procedures above
```

Not financial advice. Most day traders lose money; this repo exists to find out
honestly whether a given strategy is an exception.
