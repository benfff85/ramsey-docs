# Solver-status fix and focused row-window pilot — September 13, 2026

> **Finished** · 2026-09-13 · [September 2026: offline SAT around the 25,439 record](README.md) · [Home](../../README.md)
>
> **In short:** Eight row-only SAT windows on graph 3334326: seven completed with no improvement, one timed out inconclusive with a cleanup warning. Also fixed a Z3 status check that could treat partial output as locked.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

## Completed pilot — September 13, 16:41 EDT

The batch ran from 16:38:35 to 16:41:31 EDT, **176.550 seconds** including the anchor and orchestration. It finished all eight attempted windows within the overall budget: seven completed normally with no improvement; the eighth reached its 120-second limit and is inconclusive.

| Window | Free row edges | Selection | Guardian seconds | Result |
|---|---:|---|---:|---|
| 00 | 24 | Balanced random | 2.476 | Completed; delta 0 |
| 01 | 24 | Balanced random | 2.452 | Completed; delta 0 |
| 02 | 24 | Hotspot-seeded | 3.956 | Completed; delta 0 |
| 03 | 24 | Hotspot-seeded | 2.933 | Completed; delta 0 |
| 04 | 32 | Balanced random | 9.810 | Completed; delta 0 |
| 05 | 32 | Balanced random | 18.618 | Completed; delta 0 |
| 06 | 32 | Hotspot-seeded | 10.765 | Completed; delta 0 |
| 07 | 32 | Hotspot-seeded | 120.445 | Timeout; inconclusive |

The seven completed solves each exited 0 and fully recounted 25,439 before and after. No candidate file was produced in any window. There is no new graph to promote or recount, and no new Ramsey bound. These negative results concern only seven specific windows; they do not exclude larger or differently placed coordinated changes.

The timed-out job recorded `PermissionError: [Errno 1] Operation not permitted` during guardian cleanup. The controller consequently retains **CLEANUP_ERROR**, not COMPLETED; the scientific classification of that eighth window is independently recorded as **INCONCLUSIVE_TIMEOUT_WITH_CLEANUP_WARNING**. The initial OS-level cause remains unresolved, as with the earlier campaign warning. No warning or terminal record was erased or relabeled.

The post-stop audit found **zero members of all nine owned process groups, zero remaining guardian PIDs, no other research solver processes and no held lane locks**. Launch/ready/result/controller tokens matched. Input, executable, source, Z3, guardian and runner hashes were unchanged. The timeout's 2,808,711-byte SMT file is retained for reproducibility. Peak sampled RSS was 1,294,880 KiB (about 1.24 GiB), below the 6 GiB guard. Output totals about 2.9 MiB.

Middleware/MySQL/Redis remain UP, both m1 and m4-max remain PAUSED on campaign 10, the host is on AC, disk free is about 50 GiB and memory-pressure free percentage 53%. No solver remains running and no replacement campaign was launched. The old launcher stays disabled; the research follow-up remains active.

Detailed records and hashes: audit.json (local file `results/row-window-pilot-sep13/audit.json`). The actual terminal state and warning remain in state.json (local file `results/row-window-pilot-sep13/state.json`). The earlier launch-state descriptions below are historical.

### Assessment and next decision

The result provides a small, completed local exclusion rather than another long timeout: the incumbent is optimal within these seven exact row windows under the unchanged encoding. There is no evidence here supporting a new multi-day row-only campaign. The eighth window remains open; do not relabel it locked or silently extend its budget.

A future short comparison could include selected core edges as well as row edges, allowing changes that this row-only pilot forbids. That is a proposed research direction, not a launched or established improvement. Before another unattended long run, investigate the recurring cleanup permission warning with a controlled owned-process reproduction; preserve real permission failures instead of broadly suppressing them. Do not restart this one-shot runner or the expired 72-hour portfolio.

## Current state

The user approved this bounded fix and short pilot after the 72-hour boundary campaign closed. The old campaign stays retired; its cleanup warning and all artifacts are preserved. Both production fleets remain paused on campaign 10.

The fix is verified and the new one-shot pilot has ended with seven completed no-improvement windows and one inconclusive timeout. All jobs are stopped. Its retained cleanup warning is in state.json (local file `results/row-window-pilot-sep13/state.json`). Do not start a duplicate or restart the old portfolio. No new improvement has been established.

## Correctness fix

`src/bin/wmaxsat_pilot.rs` previously ignored the Z3 process exit and solve status. Missing assignments retained the input coloring, allowing UNKNOWN/empty/partial output to become a “window locked” verdict; some partial/failed outputs could also produce a recounted candidate without a completed optimization. This was reproduced through the real CLI, substituting only the external Z3 process response.

The updated boundary accepts only exit success, no stderr diagnostics, SAT status and a syntactically complete Boolean model with each declared canonical x1..xn present exactly once. Missing, duplicate, out-of-range, noncanonical, malformed or truncated assignments are rejected. UNKNOWN/UNSAT and trailing errors are inconclusive failures, not lock certificates. Unsupported output forms fail conservatively. All four window/sweep modes share this gate; fatal failures retain the CLI's existing nonzero/panic convention. No clique-count kernel, encoding, search strategy or production service was changed.

Review found an identifier edge case: Rust integer parsing accepted x01 and x+1 as x1. Both new regressions were observed failing before canonical-name validation was added; both now pass. The scoped re-review found no remaining launch blocker.

Verification:

- Existing Rust suite: **16 passed** before the change and **16 passed** after it.
- New black-box CLI suite: the initial 15-test version produced **16 failing assertions** on the old implementation (including four UNKNOWN mode subcases), while its two positive cases passed. After the identifier regression was added, **all 16 tests pass**.
- Existing owned-process/guardian suite: **23 passed**, including lifeline EOF, stop/deadline cleanup, memory limits and preservation of live-group permission failures.
- The standalone Paley(17), k=3 anchor passed. An independent JavaScript triangle enumerator evaluated all 16 assignments of the same four-edge window and found optimum **136**, matching the executable's result. This tiny anchor is not a production-size counting proof.
- Builds still emit pre-existing worker dependency warnings and the pre-existing unused helper warning; no unrelated cleanup was made.

The original source is preserved in wmaxsat_pilot.before.rs (local file `results/window-status-fix-sep13/wmaxsat_pilot.before.rs`). Regression harness: `scripts/test_wmaxsat_solver_status.py`. Build with `cargo build --release --locked --bin wmaxsat_pilot`, then run the harness directly with Python. This offline directory is not a Git repository.

Z3's soft constraints encode weighted penalties; repeated clauses retain multiplicity ([official Z3 guide](https://microsoft.github.io/z3guide/docs/optimization/softconstraints/)). The encoding itself is unchanged. Timeout or an available partial model is not treated as completed optimization.

## Pilot question and limits

Can concentrated, simultaneous recoloring of small sets of vertex 281's connections improve the current graph, where older mostly-core random windows did not?

All eight windows start from the same independently verified graph 3334326 at **25,439** monochromatic K8s. Four windows have 24 edges, four have 32. Within each size, two are balanced random selections and two additionally include the previously investigated hotspot vertices 65, 131, 157 and 227. Each input selection has equal red/blue edges; output row degree is **not** constrained. Seeds and exact windows are fixed in config.json (local file `results/row-window-pilot-sep13/config.json`).

Limits: one low-priority solver group at a time; 120 seconds per entire window, 60 seconds for the anchor and 1,200 seconds for the batch. The existing guardian owns all descendants and closes them when the controller lifeline ends. Sampled group RSS cap 6 GiB, free-disk floor 20 GiB, output cap 128 MiB, AC required. Each job has its own TMPDIR inside the bounded output tree. Resource guards are sampled watchdogs, not instantaneous kernel caps. There is no new LaunchAgent, heartbeat, cloud instance or fleet mutation.

The throwaway runner refuses a second run once its state exists. Any saved candidate ends the pilot for independent primitive-notebook recount before promotion. A timed-out window is recorded as **INCONCLUSIVE_TIMEOUT**, never “locked.” A completed no-improvement result only concerns that exact window, not the whole row, basin or existence of an R(8,8) witness.

## Provenance

The immutable configuration records input, executable, source, Z3, guardian and runner SHA256s, exact window lists and the independent anchor counts. Each job retains its launch token, solver log, guardian-ready/result and controller-result records. The per-job controller record is written before the final verdict classification; completed-window verdicts are retained in `state.json`. The cleanup warning stopped classification of window 07, so its derived timeout-with-warning verdict is in `audit.json`; the original state remains untouched. Its retained SMT input lives under that job's `tmp/` directory.

No candidate should be promoted on the basis of sampled SAT or a tool-reported count alone. A zero on 282 vertices still requires independent full verification before any new-bound claim.
