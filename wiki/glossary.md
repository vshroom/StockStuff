# Glossary

**Summary**: The vocabulary used across the wiki, in plain words. Add a term the
first time it comes up in a session.

**Last updated**: 2026-11-30

---

| Term | Meaning |
|---|---|
| **R** | the money risked on a trade: (entry − stop) × shares. A trade that makes twice what it risked is +2R; a full stop-out is −1R. Comparing trades in R ignores position size. |
| **Expectancy** | average result per trade, in R or dollars. Positive after costs = the strategy makes money on average. |
| **Win rate** | share of trades that made money. Meaningless alone: 30% wins at +3R beats 60% wins at +0.5R. |
| **Profit factor** | gross profit ÷ gross loss. 1.0 = break-even; above 1.2 is decent for intraday. |
| **Drawdown** | fall from the highest equity so far. Max drawdown = the worst one. |
| **Sharpe (daily)** | average daily return ÷ its volatility, annualized. Rough risk-adjusted return. |
| **t-stat** | how many standard errors the mean R is above zero. Under ~2 could easily be luck. |
| **Slippage** | the gap between the price you expected and the price you got. Modelled in bps. |
| **bps** | basis points: 1 bp = 0.01%. 2 bps on a $100 stock = 2 cents. |
| **In-sample / out-of-sample** | data you tuned on / data held back to test on once. See [[testing]]. |
| **Overfitting** | tuning until history looks great; the rules then fit noise, not an edge. |
| **Lookahead bias** | a backtest that accidentally uses information from the future. |
| **Opening range** | the high and low of the first N minutes of the session. See [[opening-range-breakout]]. |
| **VWAP** | volume-weighted average price since the open; a common intraday "fair value" line. |
| **Gap** | the difference between today's open and yesterday's close. |
| **Bracket order** | an entry order with an attached stop-loss and take-profit; when one fills, the other cancels. |
| **Paper trading** | simulated trading with fake money on real market data. |
| **SIP / IEX** | full-market data feed / one exchange's feed. See [[alpaca]]. |
| **PDT** | pattern day trader: the US rule on day trading in small margin accounts. See [[traps]]. |
| **Kill switch** | the `KILL` file that makes the bot flatten and stop. See [[risk]]. |
