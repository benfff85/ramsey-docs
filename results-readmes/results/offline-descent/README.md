# Offline fleet descent

`target/release/offline_descent` (src/bin/offline_descent.rs): the fleet's best-novel walk on one machine, for graphs
that are not in the DB. Each stage scans every DUAL_EDGE_CARDINALITY_WITH_SINGLES unit with the worker's hoisted
evaluation and moves to the lowest-count neighbour never visited before; after `kick_stale` stages without a new
basin floor it flips `kick_flips` random edges. Every new base is recounted and must match the prediction.

    offline_descent <bits> <n> <k> <stages> <out_dir> [threads] [slack] [seed] [kick_stale] [kick_flips]

- `record-s1/` (finished, no floor below 24,927; see the doc): from `../symmetric-row-min/paley281-h7-24927.bits`, 1,000 stages, 3 threads, slack 200, seed 1,
  kick 150/60. `walk.log` has one line per stage, `current.bits` the latest base, `floor-COUNT.bits` every floor
  below the start. Console copy in `record-s1.out`.

Context and results: `docs/2026-10-30-symmetric-row-record.md`, section "Offline fleet descent".
