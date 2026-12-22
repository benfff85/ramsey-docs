# Offline fleet descent

> **Finished** · 2026-11-02 · [Paley(281) and its neighbourhood](README.md) · [Home](../../README.md)
>
> **In short:** Usage of the offline_descent binary, a single-machine fleet walk for graphs not in the DB. The record-s1 run (1,000 stages, 3 threads) found no floor below 24,927.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

`target/release/offline_descent` (src/bin/offline_descent.rs): the fleet's best-novel walk on one machine, for graphs
that are not in the DB. Each stage scans every DUAL_EDGE_CARDINALITY_WITH_SINGLES unit with the worker's hoisted
evaluation and moves to the lowest-count neighbour never visited before; after `kick_stale` stages without a new
basin floor it flips `kick_flips` random edges. Every new base is recounted and must match the prediction.

    offline_descent <bits> <n> <k> <stages> <out_dir> [threads] [slack] [seed] [kick_stale] [kick_flips]

- `record-s1/` (finished, no floor below 24,927; see the doc): from `../symmetric-row-min/paley281-h7-24927.bits`, 1,000 stages, 3 threads, slack 200, seed 1,
  kick 150/60. `walk.log` has one line per stage, `current.bits` the latest base, `floor-COUNT.bits` every floor
  below the start. Console copy in `record-s1.out`.

Context and results: [`docs/2026-10-30-symmetric-row-record.md`](2026-10-30-record-24927.md), section "Offline fleet descent".
