# Traps — mistakes worth not repeating

**Summary**: The well-known ways trading research fools people, each with the
guard this lab uses. The "Paid for" section grows only from what actually
happened here.

**Last updated**: 2026-11-30

---

## The meta-trap

> **A great backtest is usually a bug or luck.** When a result looks too good,
> look for lookahead, missing costs, or too many variants tried before
> believing it.

## Inherited: well-known traps, not yet paid for here

- **Overfitting (curve fitting).** Tuning parameters until history looks great;
  the result describes the past, not an edge. Guard: few parameters, tune only
  in-sample, one out-of-sample shot, count variants ([[testing]]).
- **Lookahead bias.** Using information the bot couldn't have had at the time
  (today's high, the close of the bar you trade on). Guard: strategies only see
  completed bars, entries fill at the next bar's open, a test proves it.
- **Ignoring costs.** Slippage and spread turn many small-edge strategies
  negative. Guard: 2 bps per side by default; every experiment also reports a
  harsher 5 bps run.
- **Small samples.** 20 trades prove nothing; a coin flip streaks. Guard: the
  t-stat in every report and the trade minimums in [[go-live]].
- **Backtest and live disagree.** Different data (SIP vs IEX), partial fills,
  rejected orders, latency. Guard: same code path; paper period compares
  paper results to backtest expectations before any real money.
- **Changing the rules mid-test.** Tweaking after a few bad days resets the
  evidence to zero. Guard: any change restarts the paper clock as a new experiment.
- **Regime change.** What worked in a calm year can fail in a volatile one.
  Guard: the out-of-sample period is a different stretch of time; look at
  results by month, not only in total.
- **Survivorship bias.** Testing only today's winners (NVDA, say) flatters any
  long strategy. Guard: include ETFs and note it when the universe is
  hand-picked.
- **Pattern day trader rule (US).** Margin accounts used to need $25k of equity
  to make four or more day trades in five business days. alpaca-py's own
  deprecation warning (seen 2026-11-30) says the PDT flag was removed from
  Alpaca's API on 2026-07-06 "following the FINRA intraday-margin migration",
  so the old rule appears to be replaced by intraday margin requirements. Read
  the current FINRA and Alpaca rules before going live (unverified beyond that warning).
- **Hindsight inside the model.** An AI that judges 2024–25 headlines (Claude,
  or any model trained after them) may already know what happened next, so a
  backtest of "AI reads the news" looks better than it can be live. Guard:
  text-based signals are judged only on news after the model's training
  cutoff, or forward in paper trading. Jev's makers say it is trained only on
  synthetic data, which would help, but that is their claim ([[jev]]).
- **Web pages are not timestamped evidence.** Articles get edited and search
  results today reflect hindsight. Guard: only use sources with a reliable
  publish time (Alpaca news, SEC EDGAR acceptance times), and only data from
  before the signal bar.
- **Going live because paper "felt good".** Guard: [[go-live]] is a written
  checklist and the owner signs it in [[decisions]].

## Paid for

Nothing yet.
