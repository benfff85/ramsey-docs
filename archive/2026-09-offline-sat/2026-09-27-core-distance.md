# Continuous minimum-core-distance comparison

> **Finished** · 2026-09-27 to 2026-10-03 · [September 2026: offline SAT around the 25,439 record](README.md) · [Home](../../README.md)
>
> **In short:** Matched min1 versus min2 core-distance search, closed 2026-10-03 with a null result. At the 24-hour review: 17 distinct improved multi-core outputs, best 26,434 versus verified 25,439.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

> **Closed 2026-10-03**, when the offline SAT program was wound down; the result was null. The "RUNNING" status below is historical.

Status: RUNNING since September 29, 2026, 22:01:24 EDT.

Config `results/core-distance-sep29-config.json`; root `results/core-distance-sep29/`; launcher `<launchd-label>.ramsey.core-distance`. First review due September 30 at 22:01:24 EDT; **no model review is automatically scheduled**. Frozen September 27 artifacts remain the tested runtime. Sixteen lanes use 32/40-edge windows. Size 32 completed constrained-repair validation; 40 is an exploratory intermediate size, with per-window memory/time censoring preserved. Larger 48–96 windows had substantial memory/time failures.

September 29 preflight: all eight smaller smoke jobs completed, four matched pairs at sizes 8/16/24/32 passed parent/window/subset checks. Native min2 preserved the feasible two-edge parents. Fresh 112 Python/31 Rust tests passed. Initial live audit: 311 finalized solves, three memory limits, four distinct improved multi-core outputs, best multi-core count 26,479 (not independently verified, not a record), verified baseline unchanged at 25,439. See current durable handoff and machine-readable launch audit.

User approved 8 GiB cumulative output on September 29. Active continuation config is now `results/core-distance-sep29-8g-config.json`, root `results/core-distance-sep29-8g/`, same launcher. Original root preserved/pinned; its 103,793,576 bytes are deducted from the new-root allowance (8,486,141,016 bytes). Original creation and review timing unchanged. All completed progress/pools/pair cache/ordinals preserved; thirteen in-flight solves interrupted during controlled restart. Initial CPU sample used about 74% of the host; sixteen configured lanes do not guarantee constant 100% occupancy.

### First 24-hour decision — September 30, 22:14 EDT

Continue this run for another review interval. Combined-root audit found 17 distinct improved outputs from feasible min2 parents; best reaches 26,434 at depth 2 from 26,506, with a distinct depth-3 output at 26,437. These are 995+ above the verified record, but the multi-core stratum is finding new descendants. 18,037 matched complete pairs passed parent/window identity and subset-order checks; no mismatches. 44,382 saved full/partial outputs were checked, none below baseline; no pending candidate. Current run output ~1.83 GB combined; disk ~59 GiB free; AC and 84% free memory pressure. No automatic Codex check-in exists. Full audit in `results/core-distance-sep29-24h-review.json`.

## Authorized scope

User approved minimum-two-core-edge versus minimum-one comparison, then requested 24 hours before the first decision, continuous running rather than two-hour shutdowns, full local CPU utilization, and no frequent LLM check-ins. This supersedes prior finite-deadline-only authorization for this new experiment, not the preserved old runs. Target remains zero monochromatic K8 on 282 vertices; verified incumbent graph 3334326 has 25,439. Equal/worse graphs are research intermediates.

## Experiment

Eight matched pairs (sixteen nice-15 lanes). Each pair freezes the same parent, size and selector seed: arm min1 requires at least one changed core edge; min2 requires at least two. The native complete MaxSAT objective and full recount are unchanged. Row differences never count toward the core-distance minimum. All currently changed core edges stay inside the selected repair window. This is a labeled constraint, not a nonisomorphism certificate.

The min2 feasible set is a subset of min1 for the same parent/window: a completed exact min2 solve cannot beat its matched exact min1 solve immediately. The useful measurements are departure penalty, later improvement while retaining multiple core changes, diversity, and verified absolute counts—not a misleading treatment-win rate. Timeouts and memory limits are censored, never optima or global proofs.

Pool budget sixteen, split into eight one-edge and eight multiple-edge signatures, best count per signature. Matched pairs alternate source stratum when available. Shared pools compare local operators, not independent population searches. Departures from one-edge parents may worsen; repairs from a parent already satisfying the chosen minimum must not worsen. Maximum excess 2,048 and depth 32 remain. Historical pool/outputs preserved; new-run depth starts at zero.

## Unattended safety

- Explicit continuous mode with null deadline; legacy finite-deadline configs retain original semantics. No implicit missing deadline may enable continuous work.
- Same 180-second job budget; sampled 1 GiB/group and 12 GiB aggregate RSS; 12 GiB free-disk floor; user-approved 8 GiB cumulative output cap; AC required. Output limit may end work before review; do not enlarge it again without approval.
- Native launchd may retry the same checkpoint every ten minutes after recoverable interruptions, without invoking a model or consuming Codex quota. STOP/candidate/solver-error states stay terminal. No duplicate process groups; locks and guardian lifelines remain intact.
- Any saved count below 25,439 halts for the pinned primitive-notebook independent recount, including incomplete outputs. No automatic promotion. No production changes, cloud or usage-reset credits, deletion or relaxed resource guards.
- Production fleets last confirmed paused on campaign 10. Middleware/Docker were unresponsive during the preceding check; do not claim fresh confirmation or restart them without authorization.

## First review (24 hours after launch)

Audit actual processes/state/counters, matched windows and parents, complete and incomplete proposals, hashes, guards, disk/memory/AC. Compare initial versus final multiple-core pool, depth, distinct improved outputs and exact counts; independently recount any record candidate. Stop and preserve evidence for correctness failures, exhausted useful novelty, or a stagnant multi-core stratum despite substantial completed repair coverage. Continue only with a concrete improving/novel lead, without automatically relaxing constraints or creating a new experiment. Finite failures are not global impossibility proofs.

Scheduling limitation: the available tools include no automation_update/scheduler or computer-use facility. No Codex check-in has been scheduled. Do not claim a 24-hour model review will occur automatically. The operator can schedule one check-in in the app using this runbook; numerical launchd retries are not model check-ins. This is a remaining handoff action, not a reason to spend quota on continuous model waiting.

## Implementation evidence

Python RED: new policy missing and continuous null deadline unsupported; intended tests failed. GREEN: full `python3 -m unittest discover -s scripts -p 'test_*.py'` suite **112 passed** (28 seconds), including continuous resource/STOP/candidate guards, legacy deadline identity, new-policy dispatch, pairing/recovery, constrained-departure versus feasible-parent repairs, core-only distance, separate strata, deltas/hashes/immutable edges and recount-pending status. Rust report and independent review follow before launch.
