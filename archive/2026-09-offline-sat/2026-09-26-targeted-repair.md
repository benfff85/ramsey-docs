# Targeted repair comparison — September 26

> **Finished** · 2026-09-26 · [September 2026: offline SAT around the 25,439 record](README.md) · [Home](../../README.md)
>
> **In short:** Four-hour, sixteen-lane test of targeted versus control window repairs: 11,811 solves, 27 improvement events across ten distinct graphs; best intermediate 25,904, no candidate.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

## CLOSED — September 26, 19:51 EDT

The run stopped at its fixed 19:25:36 deadline, cleanup completed 3.6 seconds later. All jobs stopped; the numeric launcher is now disabled/unloaded, plist preserved. **11,811 completed solves, ten deadline interruptions, zero timeouts**, no errors/candidates. All artifact pins, guardian identities/locks and completed-output hashes checked consistently; no unassessed output or lower-count proposal exists. See `results/targeted-repair-sep26-closeout.json`.

Controls completed 5,107 jobs with zero parent improvements; targeted fixed completed 3,517 with two; mobile-a completed 1,597 with fourteen; mobile-b completed 1,590 with eleven. Every completed targeted result has a completed matched control: all 27 improvement events beat their matched control, remaining comparisons tie. There are **ten distinct improvement-output hashes**, not 27 independent discoveries; six new graphs remain in the pool. All improved outputs still differ from the reference by exactly **one core edge**. The best retained count remains **25,904** and the verified incumbent remains **25,439**. These finite results support testing the local operator further but do not demonstrate a route to zero or establish global impossibility.

Only 1,586 quartets are fully complete among 5,108 keys; report comparisons pairwise and do not hide missing slower-arm outcomes. About 523 MB output retained. The user explicitly requested continuation at 19:49: next activity is a separate smoke of 64/80/96/128-edge windows from the final pool, using unchanged pinned code and safeguards. The old deadline is not extended. No Codex schedules have been added.

The user approved implementation, validation and a **four-hour, sixteen-lane local experiment** after reviewing the completed core-departure pilot. This is a new bounded run; neither old campaign is restarted. **No Codex automation or model check-in is created.** Production m1 and m4-max stay PAUSED on campaign 10. Do not delete user data, rent compute, reset usage credits or extend the eventual fixed deadline.

## Hypothesis and comparisons

The previous run produced distinct core departures with native counts down to 25,904, but almost every protected repair stalled. Its windows chose vertices using adjacency similarity and randomness. Here targeted windows use actual monochromatic K8s present in the parent but absent in the reference coloring, weighted by how often each edge belongs to those newly created violations. This is a selector heuristic, not an approximate score used to accept graphs: the complete window objective and full native recount still decide each completed solve.

Four groups of four slots each share a frozen parent graph, count and window-size budget per group/ordinal quartet:

| Arm | Slots | Window | Core constraint |
|---|---:|---|---|
| control | 4 | Existing overlapping random/similarity repair | Fixed anchor |
| target_fixed | 4 | Newly created clique membership, weighted sampling | Same fixed anchor |
| target_mobile_a | 4 | Exactly the same selected window as target_fixed | At least one core edge differs from reference |
| target_mobile_b | 4 | Independent weighted selection | At least one core edge differs from reference |

The targeted windows include **all** existing changed-core edges so they can be reverted/replaced together. The mobile constraint is a disjunction over core differences, not a particular permanently pinned edge. It is a labeled difference constraint, not an isomorphism certificate. Parent feasibility means repair cannot worsen the total count. Sizes are 32/48/64/48 by group; native enumeration/selection, encoding, solve and recount are all inside the same 180-second owned-job budget.

All arms feed a shared pool of at most sixteen distinct labeled core-change signatures. This is a paired **local-operator** comparison, not four independent population trajectories; do not interpret shared-pool results as independent arm-level campaign performance. Fixed/mobile-a use the same selector seed and window. Mobile-b adds replication, not three times the evidence for a pooled treatment win. Match completed quartets or pairwise arms explicitly, record censored/time-limited jobs separately, and report improvement per attempt and elapsed job time. Faster arms can leave unmatched quartet entries at the deadline.

Pool retention keeps the best count per core signature; same-core row improvements can replace a parent. A different core/full red-degree multiset from the reference and its complement is a sufficient novelty certificate for retention, not a complete isomorphism test. Equal histograms are conservatively excluded; distinct retained graphs are not claimed pairwise nonisomorphic. Up to 32 repair steps from this run's initial pool are allowed. Counts up to incumbent +2,048 may be retained as intermediates. No intermediate updates the verified record.

## Validation

- 25 focused Rust tests passed, including independent exhaustive triangle optima, newly-created-clique score fixtures, anchor reversal under the mobile constraint, and immutable/reference-core safeguards.
- All 94 Python tests passed, including quartet pairing despite pool changes, checkpoint replay, parent hashes, immutable edges, full/objective count consistency, and halting on a lower saved output even if its process times out. The ninth targeted-policy regression explicitly shows that a reserved-but-unlaunched attempt censors its quartet rather than mixing parents across quartet keys.
- Full `cargo test --release --locked` was attempted; it fails in the pre-existing `hoist_carry_validate.rs` harness because `carry_forward` gained an argument and returns a tuple. This unrelated harness was not changed. Existing worker compiler warnings remain.
- Sixteen-lane smoke: sixteen completed jobs, zero interruptions/timeouts/errors, four verified matched quartets; fixed/mobile-a actual windows match. All counts stayed at their parents (25,904–25,949); this validates operation, not efficacy. Input/code/binary pins, output hashes and guardian identities/locks checked consistently.
- Primitive notebook oracle independently confirmed the new 25,904 starting intermediate: **13,007 red + 12,897 blue**. It is worse than the independently verified **25,439** incumbent (graph 3334326). This was not another recount of the unchanged incumbent.
- Evidence: `results/targeted-repair-sep26-validation.json`, smoke config/root `results/targeted-repair-sep26-smoke*`; frozen executables/source in `results/targeted-repair-sep26-artifacts/`.

## Operation and stopping

The main config is `results/targeted-repair-sep26-config.json`; state/jobs are `results/targeted-repair-sep26/`. Its deadline is set once at actual launch, four hours ahead, and never reset. Sixteen nice-15 CPU lanes share sampled caps of 1 GiB/group and 12 GiB aggregate RSS; AC required, disk floor 12 GiB, output cap 1 GiB. These are watchdogs, not kernel-enforced instantaneous limits. No GPU solver is used. The local numeric runner does not require Codex to stay open or consume model quota. A launchd one-shot launch (no periodic interval or KeepAlive) is intended; any early safe resource stop leaves evidence for inspection rather than scheduling new model work.

At deadline the existing controller stops all owned jobs and saves terminal state. Do not automatically launch a successor or resume production. Since there are no Codex check-ins, no AI closeout notification is scheduled; read state and audit output on the next user request. Terminal state timestamps need not refresh. Preserve all roots and files. If interrupted externally, inspect guardians/locks and terminal errors before considering recovery; only the same config/deadline may be used.

Any saved proposal below 25,439 halts the runner for independent primitive recount, including an output written just before a timeout/deadline. Such an interrupted output is not called an optimal solve. A malformed result also stops safely for inspection. No automatic promotion occurs. The independent counter is the pinned `primitive_notebook_recount.py`; run it with a bounded owned process, preserve graph hash and both color counts. Zero monochromatic K8s on 282 vertices is required for the target R(8,8) bound. Finite local-window failures, resource stops and timeouts are not global impossibility proofs.

## Launch status

**RUNNING**, launched September 26 at **15:25:36 EDT**, fixed deadline **19:25:36 EDT (1790465136)**. Label `<launchd-label>.ramsey.targeted-repair`; plist `~/Library/LaunchAgents/<launchd-label>.ramsey.targeted-repair.plist`. This one-shot has no `StartInterval` or `KeepAlive`; there are no Codex schedules. A read-only Terra review found no launch blockers. Fresh checks found sixteen owned live groups at nice 15, sixteen active slots, nine completed jobs and no error/candidate; all pins match. Host free disk about 24 GiB, memory-pressure free percentage 75%, AC attached and middleware/MySQL/Redis UP. Production fleets remain paused. These are launch checks, not a claim of research improvement or a sustained utilization measurement.
