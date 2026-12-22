# Stage turnover latency fix and storage prune

> **Finished** · 2026-08-24 · [Working notes, 2026](README.md) · [Home](../../README.md)
>
> **In short:** Stage-turnover latency was the fleet's biggest non-compute cost; the event-driven fix gave +15-20% stage rate, steady state 6.2-6.3M units/sec/worker, and daily storage prune.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

**Full writeup: `ramsey-mw/docs/investigations/post-hoist-bottleneck-review.md` Part 4.** Read that
before re-deriving anything below.

Shipped 2026-08-24, all merged to develop and deployed to **m4-max only**:
- worker #111 per-stage Redis key TTLs, #112 announce stage completion, #113 production-scale hoist
  carry validation, #105 redis crate 1.6.0; qm #84 progress on completion; mw #190/#191 docs.
- Closed worker #108 (another model's inner-loop restructure, ~1.05x not the claimed 4.2x; branch
  deleted, reasoning left as a PR comment). Second independent measurement — treat as settled.

**Steady state (2026-08-24, m1 paused, clean protocol): 6.2-6.3 M units/sec/worker, idle ~3.5%.**
Use that as the reference point, not any earlier figure in this file's history.

**The measurement lesson worth keeping:** the 2026-08-23 `STAGE_PROGRESSION_FREQUENCY_MS` 1000->100
A/B read NULL and the conclusion drawn ("exhaustion detection is not the source of the idle") was
WRONG — polling 10x more recovers latency AND burns CPU on a saturated box, so the A/B only showed
the net. What settled it was a **quantisation histogram**: bucket exhausted stage lifetimes by
`ms mod 1000`; 66% sat within 100ms of a whole second (flat = 20%). One SQL query, no deploy,
isolates the variable. Prefer that shape of test over an A/B whenever a fix changes two things.

**Operational state to check before more perf work:**
- **m1 fleet is still on the old build** — gets neither win, and its bare `SET` strips
  `stage_work_index` TTLs on campaign 3, so the leak fix is only half-deployed.
- **Storage prune RUN 2026-08-24** (the owner approved): 529,142 rows nulled, `graph` 25.21 -> 4.94 GB,
  `data_free` 0.00 -> 20.20 GB. Verified clean against the 2026-07-30 failure mode.
  **Now automated**: `ramsey-mw/database/prune-graph-edge-data.sh` runs DAILY at 04:15 via the
  LaunchAgent `<launchd-label>.ramsey.graph-prune` (log `~/Library/Logs/ramsey-graph-prune.log`).
  Daily, not weekly, because the 20,000-stage retention window is now SHORTER than a day (~30,000
  stages/day). Has a lock, an explicit PATH for launchd, and a post-run check for NULL live base
  graphs. Manual runs and `--dry-run` are safe any time. Storage should no longer need attention;
  if it does, check that log first.
- Docker build cache on the M4 had 19.7 GB reclaimable, mostly from this session's image builds.

**Why:** every throughput win makes the storage problem worse, so perf and retention are coupled.
**How to apply:** check `data_free` before celebrating a throughput gain; upgrade m1 before
measuring anything fleet-wide. Related: [[project_throughput_best_novel]], [[project_pair_hoist]],
[[project_frozen_paley_core]].
