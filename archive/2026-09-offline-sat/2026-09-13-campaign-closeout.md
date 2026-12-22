# Boundary campaign closeout — September 13, 2026

> **Finished** · 2026-09-10 to 2026-09-13 · [September 2026: offline SAT around the 25,439 record](README.md) · [Home](../../README.md)
>
> **In short:** Closeout of the 72-hour boundary campaign ending 2026-09-13: eleven six-hour epochs, no improvement, retained graph still 25,439 monochromatic K8s. Proposed MaxSAT fix and pilot await approval.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

## Outcome

The original 72-hour trial ended at **12:02:04 EDT on September 13**. All twelve final guardian records were written around 12:02:05. State is `CAMPAIGN_WINDOW_ENDED`; no research solver, guardian, joint-pilot or scoped caffeinate process remains. The trial was not extended and no successor trial has launched.

The retained graph is still **25,439 monochromatic K8s**: graph 3334326, 282 vertices. Its independently verified count is 12,223 red + 13,216 blue. No improved graph or new Ramsey lower bound was found. The machine-readable closeout audit (local file `results/boundary-campaign-sep10-closeout-sep13.json`) records all twelve final checkpoint hashes, terminal statuses and the verified worse proposal.

## Final scientific results

The long-budget phase completed eleven six-hour epochs (000011–000021), followed by a roughly 55-minute partial epoch (000022) interrupted by the original deadline. Earlier short epochs are documented in the historical assessment; the totals below refer specifically to the long-budget phase.

| Phase | Newly generated control models | Newly generated sharing models | Improvements |
|---|---:|---:|---:|
| Eleven complete six-hour epochs | 1 | 0 | 0 |
| Final partial epoch | 0 | 0 | 0 |

The final audit checked all **132 complete lane-epoch summaries and guardian results**. All were UNKNOWN / best 25,439, with exit 0 and no cleanup errors. All 132 retained best files were byte-for-byte equal to the primitive-notebook-verified seed. The eleven complete epochs represent **792 solver-hours of nominal wall budget**, not measured CPU-hours; that number excludes the early short phase and final partial epoch.

The one new long-phase control proposal was already independently verified at **76,492** (38,530 red + 37,962 blue), 51,053 worse than the incumbent. Its full graph and recount are preserved in the recovery evidence (local file `results/boundary-campaign-sep10-recovery-sep12/row2-control-epoch18-round51.json`). It was not promoted, and no recount is pending.

Epoch-000021 took 21,600.052–21,600.083 solver-reported seconds per lane. Its added constraints were 2,500 for controls and 7,190 for sharing, entirely from re-harvesting the saved best. No model counter increased.

All twelve epoch-000022 launches resumed their own epoch-000021 checkpoint; launch, ready, guardian and controller tokens matched. Final checkpoints retained best 25,439 with zero best-assignment flips and unchanged model counters. Controls added 2,488 constraints and sharing added 6,862, again from saved-best re-harvesting. Guardian durations were 3,275.141–3,283.123 seconds, totaling 10.931 guardian wall-hours across lanes—not measured solver CPU-hours. All stopped with return code -15 / `PARENT_LIFELINE_EOF`. There is no epoch-000023. Missing normal summaries for interrupted epoch-000022 are expected, and it is not a twelfth complete six-hour round.

These results provide no demonstrated quality benefit from clause sharing or longer solves on this portfolio. They do not prove the fixed-core regions impossible or the basin locked. Sampled-CNF SAT is not a Ramsey witness; UNKNOWN is not UNSAT. Model counters do not establish distinct or nonisomorphic graphs. Checkpoints retain harvested constraints, not CaDiCaL's internal learned clauses.

## Shutdown and retained warning

One final job, `mixed-hot-control/epoch-000022`, recorded `PermissionError: [Errno 1] Operation not permitted` during cleanup and remains labeled `CLEANUP_ERROR`. The guardian code retries cleanup after the initial error; this record has no secondary cleanup-error suffix. The initial cause is unresolved, and the record has not been suppressed or relabeled clean.

A full process snapshot found **zero members of all twelve recorded final process groups and zero remaining guardian PIDs**, including the warned job. Lane lock files had no holders; a final name-based process check also found no research processes. No old PID was signaled during the audit. Thus the stopped state is verified, but the shutdown was not warning-free.

The expired numeric trial's LaunchAgent, `gui/501/<launchd-label>.ramsey.boundary-campaign`, is now **disabled and unloaded**. Its plist remains installed. This retires its ten-minute retries without changing its deadline, configuration or checkpoints. The separate `continue-ramsey-r8-8-research` follow-up automation was not disabled or modified.

Middleware, MySQL and Redis are UP. Both production fleets remain PAUSED on campaign 10. The post-stop host check showed AC attached, approximately 50 GiB disk free, 55% memory-pressure free percentage and 1.5 GiB of campaign output. All artifacts are retained; no production source/configuration changes, cloud rentals or usage-reset redemptions were made. Terminal state timestamps are no longer expected to refresh.

## Proposed next step — not implemented or launched

A bounded correctness fix is needed before trying the legacy windowed MaxSAT tool. Source inspection found that `wmaxsat_pilot.rs::solve_z3` ignores Z3's process exit status and solve status, and accepts missing assignments. `run_window` can then report an unchanged graph as “window locked.” A failed, unknown or incomplete solve can therefore become a false negative certificate. This is a source-level diagnosis, not a reproduced failure of the completed boundary trial, which uses a different solver path.

Proposed fix: explicitly classify process failures, UNKNOWN and incomplete model output; never claim a locked window without validated successful optimization. Add regression tests for failed/unknown/truncated output and a small brute-force correctness anchor. Positive candidates still require independent full-graph recounts.

Then run a **short, guarded row-window pilot** on the current incumbent: at most eight windows of 24–32 edges confined to vertex 281's row, at most 120 seconds per window and about 20 minutes total including the anchor. One low-priority owned process group, an outer wall limit, AC requirement, 6 GiB sampled RSS cap and 20 GiB free-disk floor would bound it. Existing sweep budgets are only checked between solver calls, so they are not sufficient alone.

The hypothesis is that concentrated row windows explore useful coordinated changes missed by older random windows, which mostly selected edges in the unchanged core. It is not a claim that a solution exists in those windows. Under the brainstorming design-approval gate, the correctness change and pilot are awaiting approval. Do not silently launch another days-long experiment or restart the expired trial.

## Related evidence

- [Current handoff](2026-09-30-handoff-log.md).
- [Six-hour assessments and wider-boundary probes](2026-09-11-six-hour-epochs.md).
- [Completed objective-driven joint-row spike](2026-09-11-joint-rows.md).
- [Operations runbook](README.md); its launch instructions are not authorization to reactivate this retired trial.
