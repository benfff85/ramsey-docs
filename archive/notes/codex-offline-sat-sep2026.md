# Codex offline SAT windows around 25,439, Sep 2026

> **Finished** · 2026-08-30 to 2026-10-03 · [Working notes, 2026](README.md) · [Home](../../README.md)
>
> **In short:** Sep 9 to Oct 3 2026: offline MaxSAT and SAT windows around graph 3334326 (25,439) gave about 180k null solves; wound down 2026-10-03 with m1 re-paused.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

Between 2026-08-30 and 2026-10-03 the user worked with **Codex** (OpenAI agent; `AGENTS.md`,
"Codex heartbeat" in the docs). Reviewed by Claude on 2026-10-03.

- **Fleet history.** Campaign 3 benchmark Aug 4–31; repointed to campaign 10 on Sep 1. The fast
  engine set records **25,565 (Sep 2)** and **25,439 (Sep 7, graph 3334326)**; ILS kicks fire about
  every 6 h. The user paused both fleets 2026-09-09.
- **Offline work** (`single-flip-check/`, not git): boundary_repair SAT, clause sharing, a 72 h
  CaDiCaL portfolio, joint-row SATLike, row windows, week-long Z3 windows, forced core departure,
  targeted repair, wide windows, and the continuous core-distance min1/min2 run. **All null —
  nothing below 25,439.** Handoff doc: [`single-flip-check/docs/2026-09-09-durable-boundary-progress.md`](../2026-09-offline-sat/2026-09-30-handoff-log.md).
- **Wind-down, 2026-10-03:** core-distance stopped via its STOP file (stagnant since the Sep 30
  review, ~138k solves) and its launchd agent unloaded and disabled. m4-max is resumed on campaign 10
  with the new worker. **m1 was resumed and then RE-PAUSED (user decision, 2026-10-03).** The M1 runs an OLD pre-selector
image: with it running, the fleet made **990 M u/s at 2.55 stages/s**; paused, **1,974 M u/s at 5.09
stages/s**, everything else unchanged. Its slow batches gate every ~200 ms stage (exhausted p90
559 ms, max 8.6 s). Portainer only manages the M4, so the M1 can't be updated from here. **The user
will pull `<user>/ramsey-worker-rust:develop` on the M1 and recreate its workers; only then
resume m1, and verify it ADDS throughput** (compare the fleet counter and stage rate, paused vs
running).
- Codex's uncommitted GPU work was recovered → see [[project_row_selector_oct2026]].
- **Codex leftovers REMOVED 2026-10-03** (user request): the 6 `codex/*` worktrees and branches,
  6 research launch agents, `.codex/`, `.agents/`, `AGENTS.md`, and 17 GB of run output in
  `single-flip-check/results` (summaries, docs and source kept). `~/.codex` (the app) was left alone;
  Codex has no automations defined.

**How to apply:** don't relaunch small-window MaxSAT variants; they've been exhausted. See
[[project_frozen_paley_core]] for the corrected Paley+1 math and the extension-SAT pilot plan.
