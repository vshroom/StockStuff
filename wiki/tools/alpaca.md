# Alpaca — broker and market data

**Summary**: The broker API behind paper trading and the source of minute bars.
Setup steps, the two data feeds and why they differ, and the limits that
matter for this lab.

**Last updated**: 2026-11-30

---

## Setup (owner)

1. Sign up at https://alpaca.markets (free).
2. In the dashboard, switch to the **Paper** account (top-left account picker).
3. Generate API keys there. Paper keys only work on the paper account.
4. `copy .env.example .env`, paste `ALPACA_API_KEY` and `ALPACA_SECRET_KEY`.
5. The paper account starts with $100,000 of simulated cash, and the backtest
   default matches it. Sizing is a percentage of equity, so the amount only
   scales dollar figures, not R or percentages.

Done by the owner on 2026-11-30. Connection check that day: account ACTIVE,
equity $100,000, buying power $200,000 (2× margin), shorting enabled.

## Data feeds

| Feed | What | Used for |
|---|---|---|
| `sip` | every US exchange (the consolidated tape) | historical bars for backtests |
| `iex` | the IEX exchange only, a few percent of volume | real-time bars on the free plan, so paper trading |

On the free plan, SIP history is available except the most recent ~15 minutes,
and real-time data is IEX only (unverified as of 2026-11-30; check
https://docs.alpaca.markets if `fetch` errors). Effect: IEX bars are thinner,
so highs, lows and breakout times can differ from SIP. The paper period
measures this gap; if it turns out to matter, a paid SIP subscription goes in
[[ledger]] as a decision.

## News API

Checked 2026-11-30 with our keys (`GET /v1beta1/news`): works on the free
plan, but **history only starts 2026-04-29**, all from one source
(fiscal.ai). AAPL had about 40–50 items a month. Nothing earlier (2024–25
queries return zero). So a news-driven backtest can only use
2026-04-29 onward; for older events, use SEC EDGAR filing timestamps.

## Paper trading realism

Paper fills are simulated by Alpaca: generally optimistic on fills and with no
market impact. Treat paper results as an upper bound on live (see [[traps]]).

## Rules that apply when live

Pattern day trader rule, settlement on cash accounts, short-selling needs a
margin account and shares available to borrow. All checked at [[go-live]].
