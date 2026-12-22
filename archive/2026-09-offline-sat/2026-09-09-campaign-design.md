# Durable boundary-repair campaign

> **Finished** · 2026-09-09 · [September 2026: offline SAT around the 25,439 record](README.md) · [Home](../../README.md)
>
> **In short:** Design for a 72-hour, resource-guarded local campaign of resumable boundary-repair lanes, comparing clause sharing against controls from the 25,439 baseline. Production fleets stayed paused.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

## Authority and objective

On September 9 the user authorized continued trials using available local compute, potentially for days. This extends the approved full-loop clause-sharing experiment. No cloud spending or usage-credit redemption is authorized. We need a zero-mono-K8 graph on 282 vertices; the independently verified retained baseline is graph 3334326, 25,439 cliques, in `results/g3334326-sep09.txt`.

This is an offline research campaign, not a change to production campaign 10. Both production fleets remain paused with their mappings preserved. No production source or database mutation is needed.

## Design

Use a portfolio of independently seeded boundary repairs. The treatment transports every sampled clique constraint to all equal-sized subsets of the free boundary (at most three vertices initially); the control retains only sampled constraints. Literal signs must be recomputed from each target edge's seed color. This strengthens a relaxation of the full Ramsey formula without excluding full Ramsey witnesses. It does not guarantee improved proposals.

Prefer bounded, resumable solver epochs over either one unsupervised multi-day process or throwing away learned constraints every few minutes. Keep the verified input immutable. Save an atomic checkpoint after every harvested proposal, before entering a potentially long solve. The checkpoint carries the exact problem identity, all sound clauses, best graph and progress. Resume rejects corrupt, truncated, mismatched or invalid clauses and recounts the best. Fresh CaDiCaL is the initial unattended backend; production defaults remain unchanged.

An external Python standard-library supervisor owns each process group, wall-clock deadline, RSS polling limit and stdout file. It reserves host headroom, refuses low disk, stops on battery, serializes access to a campaign directory, and checkpoints scheduler state atomically. It preserves all prior evidence; reaching a storage limit pauses the campaign rather than deleting results. A STOP file requests a graceful stop. On macOS the active runner owns a scoped idle-sleep assertion, released on exit. No persistent power-setting change is needed.

Review refinement: each epoch has a small detached guardian holding an inherited lane lock and a read-only parent lifeline pipe. It exclusively owns the solver process group, cleans it up on lifeline EOF/controller death, and writes its result before releasing the lock. Restart checks lane locks rather than trusting persisted PIDs, closing the spawn-to-PID-write race. A recorded missing checkpoint pauses the lane; it never silently drops learned work. The supervisor owns immutable per-epoch launch records with exact command, seed, source checkpoint and effective resource envelope, plus result records. These are lifecycle protections, not a new distributed service.

Start with a 72-hour envelope, 30-minute epochs and a ramp to at most 12 single-threaded solver lanes on the 48-GiB/16-core M4, capped at 2 GiB RSS per process group and 20 GiB fleet RSS. Require 20 GiB free disk and cap campaign output at 8 GiB. These are sampled watchdog limits, not kernel-enforced instantaneous memory guarantees. Preserve service headroom and lower concurrency if health worsens. M1 participation depends on an existing reachable execution channel; do not claim it is running without checking. No GPU path exists for these SAT trials.

Keep independent boundary/seed lanes rather than copying flip-literal clauses across different variable maps. Each lane resumes its own checkpoint, varies solver seed between epochs, and records lineage. A candidate below the retained baseline is preserved and flagged for an independent primitive-notebook recount. A reported zero stops the portfolio for verification, never automatically declares a Ramsey bound. UNSAT applies only to the fixed-core subspace, and UNKNOWN is not proof of anything.

Initial six boundary sets (each paired sharing/off): `{157,281}`, `{0,1,281}`, `{131,157,281}`, `{157,227,281}`, `{65,227,281}`, `{7,42,281}`. These mix the historical reference with clique-participation targets and a less-targeted contrast. `pair_coupling` on graph 3334326 enumerated 25,439 cliques: vertex 157 participates in 1,449; the highest co-occurring core pair is blue (131,157), 319 cliques; the highest red pair in the ranking is (65,227), 267 cliques. The mixed-color boundary changes both sides at once. These are selection heuristics, not evidence of a better basin or a bound.

The Codex thread heartbeat should inspect progress every two hours, verify candidates and adapt the research based on evidence. Numerical jobs do not require an active model turn. Host sleep, shutdown and usage limits can delay follow-ups.

## Acceptance gates

1. Literal-sign fixture and exhaustive toy-graph oracle pass; a sign mutation is detected.
2. Production-size clause closure agrees with the independent JavaScript prototype.
3. Resume preserves all clauses and the best; malformed/mismatched checkpoints are rejected.
4. Real subprocess tests exercise timeout, child cleanup, duplicate-run exclusion, STOP and resource refusal.
5. Run a short production smoke, inspect checkpoint/resume and service health, then launch durable jobs.

## Status

Design recorded; implementation and launch are tracked in [`2026-09-09-durable-boundary-progress.md`](2026-09-30-handoff-log.md). Do not infer deployment from this design.
