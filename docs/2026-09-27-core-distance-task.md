# Core distance constraint — approved bounded implementation

User approved a minimum-two-core-edge comparison with the existing minimum-one control, now requesting continuous 16-lane computation and first decision after 24 hours, not frequent model polling. Preserve all historical artifacts, use no production writes/cloud/credits/deletion. Verified record is 25,439; zero on 282 needed. Same resource guards and independent verification stop. This directory is NOT git: no commit/worktree; frozen snapshots substitute for review base.

## Task 1 — Rust solver (delegated)

Own only src/bin/wmaxsat_pilot.rs and docs/2026-09-27-core-distance-rust-report.md. Use TDD. Extend existing repair-window guard mode to accept `mobile:1` and `mobile:2`; old `mobile` and `fixed:u,v,color` retain exact behavior. Generalize core-change guard to an exact minimum Hamming distance from the reference on vertices 0..n-2, counting immutable differences too. Assert requested minimum is feasible in mutable core space; validate final full graph distance. Prefer helper wrapping old solve_exploration_guarded so old tests/call sites stay compatible. Only minimums 1 and 2 are needed, reject invalid modes/values. Use sum of Boolean-difference ITEs or exact cardinality encoding, never count row edges. A parent with distance < requested minimum is a forced departure and may worsen; a parent satisfying the guard must not worsen. Save min_core_distance and parent_core_distance metadata in result.json for mobile:N mode. Keep native full recount/objective-delta checks and unique output dirs. Do not change counting kernels.

Tests: independently brute-force small graph optima with minimum 1/2, immutable core differences counted, row differences excluded, infeasible bound rejected, old minimum-one behavior compatible, parent initially infeasible may worsen with consistent recount. Watch tests fail before implementation. Run focused Rust tests with pinned Z3 available, then full cargo suite once (known unrelated hoist_carry_validate API failure must be reported). Build release binary. No other code edits, no launch or production mutations, no subagents. Report RED/GREEN commands/results and concerns to report file; concise final.

## Task 2 — Python policy/controller (main)

Add separate core-distance experiment using identical frozen parent/selector seed in paired min1/min2 arms. Maintain separate retention strata for one vs at-least-two core changes, shared pair inputs, preserve pairing on restarts. Departures may worsen; feasible-parent repairs may not. Existing guard handles saved below-baseline outputs. Continuous mode must be explicit (`continuous: true`, deadline null), leaving old finite deadlines unchanged and no missing/invalid deadline silently enabling continuous runs. AC/memory/output/STOP/candidate guards remain. No periodic LLM polling.

## Task 3 — validation/launch/review

Run full Python suite, independent review, frozen artifacts, 16-lane bounded smoke then new continuous numeric LaunchAgent. Independently verify a changed smoke graph with primitive notebook oracle. Measure live CPU utilization, preserve all evidence. First review due 24h after launch. Scheduling tool absent at discovery: never claim an AI check-in exists without confirmation. Daily checkpoint summary may be local numerical work only; no model calls as workaround.

## Coordination ledger

Ruling: use preserved artifact snapshots rather than git scripts/worktrees because standalone research tree is not a Git repository and skill explicitly forbids committing it.

| Interface | Check |
|---|---|
| Task 1 ↔ Task 2 | `repair-window ... mobile:1/mobile:2`; result before/after/f0/f1 plus distance metadata; same selected windows per seed |
| Task 2 ↔ Task 3 | Explicit continuous config; first review timestamp separate from numeric deadline; all old guards retained |
| Task 1 self | Tests cover exact constraint and infeasible-parent departure, not just string encoding |
| Task 2 self | Policy validates distance and deltas; separate strata prevent one-edge parents evicting two-edge treatment |
| Task 3 self | No claim of bound from sampled SAT, timeout or intermediate; no unconfirmed schedule claim |

Task 1: focused Rust 15/15 passing; full suite/release build in progress. Task 2: implemented; full Python suite 112/112 passing; RED missing policy/unsupported null deadline observed before implementation. Task 3: pending review/smoke/launch.

Numerical interpretation: minimum-two feasible space is a subset of minimum-one for matched windows. Measure departure cost and later multi-core repair improvements, never call a larger constrained optimum an immediate win. No pairwise-isomorphism claim. Daily automatic Codex review cannot currently be scheduled with available tools; keep that handoff gap explicit.
