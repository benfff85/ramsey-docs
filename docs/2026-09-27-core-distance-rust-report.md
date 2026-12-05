# Core-distance Rust report — 2026-09-27

## Delivered

- `repair-window` accepts legacy `mobile`, `fixed:u,v,color`, plus explicit
  `mobile:1` and `mobile:2`; other `mobile:N` values are rejected.
- Explicit mobile modes constrain the exact Hamming distance over the whole
  core (`0..n-2`), including immutable core differences and excluding row
  edges. The SMT guard sums Boolean-difference ITEs, and validates the final
  full-graph distance after solving.
- `mobile:N` result JSON includes `min_core_distance` and
  `parent_core_distance`. A parent below the requested distance may worsen;
  a feasible parent retains the no-worsening assertion. Legacy modes preserve
  their old output schema and guard behavior.

## TDD evidence

- RED: `PATH="$PWD/results/window-week-sep19-artifacts:$PATH" cargo test --bin wmaxsat_pilot mobile_distance_cli_matches -- --nocapture`
  failed before implementation with `guard mode` for `mobile:1`.
- GREEN: `PATH="$PWD/results/window-week-sep19-artifacts:$PATH" cargo test --bin wmaxsat_pilot exploration_tests -- --nocapture`
  passed 15/15. Coverage includes independent brute-force min-1/min-2
  optima, immutable core differences, row exclusion, infeasible bounds,
  legacy min-1 compatibility, forced-worsening departure, full recount delta,
  result metadata, and invalid modes.
- Release: `cargo build --release --bin wmaxsat_pilot` passed; artifact is
  `target/release/wmaxsat_pilot`.

## Full-suite result

`PATH="$PWD/results/window-week-sep19-artifacts:$PATH" cargo test` was run
once and is blocked by the known unrelated `src/bin/hoist_carry_validate.rs`
API drift: `carry_forward` now needs a third `usize` argument and returns a
`(usize, usize)` tuple that the old caller treats as a scalar (five compile
errors). The scoped solver tests passed before that unrelated compile failure.

## Concern

At 2026-09-27 15:37:58 -0400, the command
`cargo fmt -- --check || cargo fmt` ran from `single-flip-check`. Its fallback
reformatted these unrelated files (formatter-only; no intended semantic edit):

- `src/main.rs`
- `src/bin/bound_headroom.rs`, `campaign1_ordering_backtest.rs`,
  `cayley282.rs`, `clique_census.rs`, `construction_search.rs`,
  `cyclotomic_wide.rs`, `derive_chain_equiv.rs`, `hoist_carry_validate.rs`,
  `hoist_carryover.rs`, `hoist_equiv_replay.rs`, `hoist_incr_batch.rs`,
  `hoist_incremental.rs`, `joint_pilot.rs`, `k7free.rs`,
  `kernel_equiv_replay.rs`, `pair_coupling.rs`, `pair_hoist_check.rs`,
  `rowopt_pilot.rs`, `stage_setup_cost.rs`, `star_enrichment.rs`,
  `threshold_cost.rs`, and `triple_analysis.rs`.

Read-only mtime inspection found no files changed in
`../ramsey-worker-rust/src` in that time window, and no paths outside
`single-flip-check/src` were touched by this formatter invocation. I did not
restore from snapshots (which could erase user changes) and did not run the
formatter again. The spillovers need review or an authoritative safe restore
before freezing the workspace.
