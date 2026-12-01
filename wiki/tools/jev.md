# Jev (TypeSafe AI)

**Summary**: A classification model that answers typed questions (yes/no,
choice, score) about a JSON state with calibrated probabilities. Candidate use:
a trade filter on top of a rule-based strategy, tested with and without on the
same data.

**Last updated**: 2026-11-30

---

## What it is

Source: Wikipedia, "Jev (AI model)", read 2026-11-30. Claims are TypeSafe's
own unless noted.

- Made by TypeSafe AI (San Francisco, founded 2024). Limited early access
  since 2026-09-15. API and docs at docs.typesafe.ai; no open weights or
  technical paper.
- A **discriminative** model: it classifies and scores rather than generating
  text. Input is a `state` (string, JSON or list of strings) plus typed
  questions. Output is a probability distribution per question, with confidence.
- Trained only on synthetic data with a method aimed at calibration (so a 70%
  should mean right about 70% of the time). Unpublished details.
- Claimed 70–500 ms per call and much cheaper than chat models (TypeSafe's own
  benchmarks).
- Nothing in the source about finance, prices or time series.

## How it could fit here

Not as a price predictor. As a **filter**: when a strategy fires, send Jev the
setup as JSON (range width, gap, volume vs average, time of day, recent
headlines) and ask, for example, "is this breakout on real news?" (yes/no) or
"setup quality" (score). Take the trade only above a threshold.

## The experiment (when it's time)

- Prerequisite: a strategy with a measured out-of-sample baseline ([[decisions]]).
- Run the same backtest with and without the filter. Jev must improve
  expectancy out-of-sample by more than the variants tried would explain.
- Watch for lookahead: headlines must be timestamped before the signal bar.
- Cost per call goes in [[ledger]].

## Status

Not started. Owner to request early access at typesafe.ai if wanted.
