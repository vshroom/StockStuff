# Opening-range breakout (ORB)

**Summary**: Trade the first break of the first 15 minutes' high or low, stop
at the other side of the range, target 2R, flat by 15:55. The first strategy,
chosen to learn the full loop on.

**Status**: PARKED — [[orb-baseline]] FAILED on 2026-11-30 (−0.03R/trade after
costs, no edge before costs). Revive trigger: a volatility-regime filter
experiment, judged on the clean out-of-sample period.

**Last updated**: 2026-11-30

---

## Hypothesis

The first minutes of the session absorb overnight orders and news. When price
leaves the opening range with conviction, it is often institutional flow that
keeps going for a while (momentum). Who is on the other side: traders fading
the move and stops resting just outside the range. Widely known and traded,
so any edge is likely small and may have been competed away (unverified).

## Rules (code: `src/stockstuff/strategies/orb.py`)

1. Opening range = high and low of bars from 09:30 to 09:30 + `range_minutes`.
2. Skip the day if the range is narrower than `min_range_pct` or wider than
   `max_range_pct` of price, or if the 09:30 bar is missing.
3. After the range, on the first bar that **closes** above the high (long) or
   below the low (short), before `last_entry`: enter at the next bar's open.
4. Stop = the other side of the range. Target = entry + `target_r` × risk.
5. One trade per symbol per day. Exit at stop, target, or 15:55.

| Param | Default |
|---|---|
| `range_minutes` | 15 |
| `target_r` | 2.0 |
| `last_entry` | 11:30 |
| `min_range_pct` | 0.2% |
| `max_range_pct` | 3% |
| `direction` | both |

## Experiments

| Experiment | Period | Verdict |
|---|---|---|
| random-walk control (unit test, not a page) | synthetic, 250 days × 10 symbols | as expected: −0.09R/trade, t = −3.4 (costs only) |
| [[orb-baseline]] | IS 2024-11 → 2025-12 (OOS unused) | FAIL: best variant −0.028R, t −1.49; 7 variants |

## Notes

- Full-range stops on wide-range days mean few shares; the size cap rarely binds.
- 2026-11-30: most trades (55%) end at the 15:55 close, not at stop or target:
  breakouts on these names tend to drift, not run.
- Worth testing later: a stop at the range midpoint, a VWAP filter, longs only
  in ETFs. One change per experiment.
