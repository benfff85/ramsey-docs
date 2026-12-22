# Mixed core-and-row window pilot — September 13, 2026

> **Finished** · 2026-09-13 · [September 2026: offline SAT around the 25,439 record](README.md) · [Home](../../README.md)
>
> **In short:** Eight mixed core-and-row SAT windows around graph 3334326 (25,439) all completed with zero improvement in 28 seconds. Negative for those windows only; not an impossibility result.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

## Result — completed at 22:21:31 EDT

All eight mixed windows completed with **delta 0**: 25,439 before and after. No timeout, solver error, cleanup warning or candidate file occurred. The whole pilot, including the anchor and orchestration, took **28.409 seconds** (22:21:03–22:21:31 EDT). All nine owned process groups are empty, their guardians are absent and their lane locks are free.

This is a negative result for eight explicit subproblems, not an impossibility result for the graph or R(8,8). No new lower bound or improved graph was found. The narrow conclusions are stronger than a timeout because every listed solve completed; they do not generalize to larger or differently selected windows.

Full evidence: audit.json (local file `results/mixed-core-row-pilot-sep13/audit.json`), terminal state (local file `results/mixed-core-row-pilot-sep13/state.json`), runner log (local file `results/mixed-core-row-pilot-sep13/runner.log`), launch review (local file `results/mixed-core-row-pilot-sep13/launch-review.md`). No job remains running and this one-shot pilot must not be restarted.

## Question and authorization

The user approved a short mixed core-and-row experiment after the row-only pilot and supervisor cleanup fix. Does freeing selected core edges together with their connections to vertex 281 expose an improvement that row-only windows forbid?

This is a bounded research spike, not a new durable campaign. All windows start independently from the verified graph 3334326: **25,439 monochromatic K8s**, 12,223 red + 13,216 blue. The seed remains immutable. A timeout is inconclusive; even a completed no-improvement result excludes only that particular window, not larger moves or a new Ramsey witness.

## Fixed window selection

Each window is seeded by an actual monochromatic K8 containing vertex 281 and the previously measured hotspot pair: red (65,227) or blue (131,157). Randomized clique extension uses recorded seeds. The exact clique, edges and seeds are preserved in config.json (local file `results/mixed-core-row-pilot-sep13/config.json`).

| Window | Seed color | Selection | Core + row edges | Guardian seconds | Delta |
|---|---|---|---|---:|---:|
| 00 | Red | Sparse coupled | 4 + 20 = 24 | 3.126 | 0 |
| 01 | Blue | Sparse coupled | 4 + 20 = 24 | 2.984 | 0 |
| 02 | Red | Dense clique patch | 15 + 9 = 24 | 1.855 | 0 |
| 03 | Blue | Dense clique patch | 15 + 9 = 24 | 1.828 | 0 |
| 04 | Red | Sparse coupled | 8 + 24 = 32 | 3.563 | 0 |
| 05 | Blue | Sparse coupled | 8 + 24 = 32 | 4.225 | 0 |
| 06 | Red | Dense clique patch | 21 + 11 = 32 | 2.146 | 0 |
| 07 | Blue | Dense clique patch | 21 + 11 = 32 | 2.390 | 0 |

Every free core-edge endpoint also has its connection to vertex 281 free. Sparse windows sample core edges from the seed clique and pad row selections equally by input color. Dense windows free all internal edges on six or seven core vertices, their row connections, and three or four opposite-color extra row edges. These are heuristic placements, not a random sample suitable for estimating global success probabilities.

The objective is total monochromatic K8s across all 282 vertices. There is no fixed-degree constraint and no hard requirement that the 281-vertex core stay K8-free. This permits a tradeoff between cliques involving vertex 281 and cliques elsewhere; only a lower full count matters.

## Runtime and verification

One owned, low-priority process group at a time; 120 seconds per whole window, 60 seconds for the tiny anchor, 1,200 seconds overall. Sampled RSS guard 6 GiB, free-disk floor 20 GiB, output cap 128 MiB and AC required. Each job has an owned TMPDIR. These are sampled watchdogs, not instantaneous kernel caps. The unchanged throwaway runner refuses reuse once its state exists and uses the fixed guardian/lifeline cleanup path.

Any candidate ends the pilot for independent primitive-notebook recount before promotion. No production graph, fleet mapping, service or solver source is changed. Both production fleets remain paused on campaign 10. The old 72-hour trial and prior row-only pilot remain retired with their original warning records intact.

Fresh preflight: 28 supervisor tests and 16 black-box solver-status tests passed. The independent JavaScript Paley(17) anchor again enumerated all 16 four-edge assignments, optimum 136. The real executable anchor must also pass before the eight production-size windows begin. Executable, source, guardian, runner and Z3 hashes are recorded in the immutable configuration.

## Execution status

Terminal state is COMPLETED. The real executable anchor matched independent optimum 136. All launch/ready/guardian/controller tokens matched, all input/code/binary/Z3 hashes stayed unchanged and no candidate recount is pending. Peak sampled group RSS was 68,256 KiB (66.7 MiB); short jobs can finish between one-second samples, so this is not a continuous peak measurement. Numerical run files totaled 57,641 bytes before adding the final audit and report artifacts.

Middleware/MySQL/Redis remain UP, both production fleets remain PAUSED on campaign 10, AC is attached, approximately 49.4 GiB is free and memory-pressure free percentage is 52%. The retired numeric LaunchAgent remains disabled; the research follow-up was not changed. Old campaign and row-window state/config hashes are unchanged, including their historical cleanup warnings.

## Next decision

The 1.8–4.2-second completed solves suggest room to try larger coupled windows; they do not show that extra time on the already solved windows would help. A useful next short experiment would expand to 48–64 free edges, keep the same 120-second/window and 20-minute total limits, preserve the core/row coupling, and stop on any candidate for primitive recount. That growth pilot is a proposal, not a launched job or authorization to restart these eight windows. There is no evidence yet supporting a new multi-day run of this configuration.
