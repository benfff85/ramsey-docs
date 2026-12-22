# Wider targeted repair — bounded follow-up

> **Finished** · 2026-09-26 to 2026-09-27 · [September 2026: offline SAT around the 25,439 record](README.md) · [Home](../../README.md)
>
> **In short:** Larger targeted repair windows (64-96 edges), closed September 27: 10,570 solves, 65 parent improvements giving nine distinct outputs; best retained 25,904, baseline 25,439 unchanged.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

## CLOSED — September 27, 15:28 EDT audit

Stopped **06:41:40 EDT on battery**, not at 10 a.m.; no automatic restart. Audit over both preserved roots: 10,570 completed, 42 timeouts, 28 interruptions (14 controlled-extension restart +14 battery), no record/candidate/error. Best intermediate 25,904; verified baseline 25,439 unchanged. Sixty-five parent improvements produce nine distinct output hashes, all one-core-edge departures and several rediscoveries. One newly retained 25,972 intermediate independently verified at 11,972 red +14,000 blue. Full audit (local file `results/targeted-wide-sep27-closeout.json`), primitive verification (local file `results/targeted-wide-sep27-25972-primitive-verification.json`). Launcher now disabled/unloaded; all artifacts preserved, no ongoing solver or replacement. A minimum-two-core-edge comparison is proposed in the durable handoff, awaiting design approval.

## User-authorized extension — September 26, 23:35 EDT

The user explicitly requested extending this run until **September 27, 2026, 10:00 a.m. EDT (1790517600)**. This supersedes the original 02:32 deadline below. Current config: `results/targeted-wide-sep27-10am-config.json`; current state/new jobs: `results/targeted-wide-sep27-10am/`. The same one-shot LaunchAgent `<launchd-label>.ramsey.targeted-wide` now points here. No Codex schedule added.

Controlled unload preserved 1,417 completed solves, four timeouts and all scientific outputs; fourteen in-flight solves were interrupted with evidence retained. Old state ends CONTROLLER_INTERRUPTED, active/candidate lists empty, locks free, no cleanup errors or lower saved count. Its config/root and original launcher copy are preserved. Continuation starts at job 1435 with identical counters, per-slot ordinals, pool depths, frozen quartet parents and original creation time; only checkpoint identity/deadline change. Old state/config are additionally hash-pinned. Audit the two roots together, including cross-root matched quartets.

No solver or search-policy changes. The cumulative 1 GiB output ceiling is preserved by subtracting the old root's 67,717,634 bytes: new-root cap 1,006,024,190 bytes. All other limits and verification stops remain unchanged. The controller may stop before 10 a.m. for any safety limit or candidate. No automatic successor or production resume.

User authorized continuing the search after the four-hour targeted-repair run. New run started September 26, 2026 at **22:32:25 EDT**, with fixed **September 27, 02:32:25 EDT deadline (1790490745)**. This is a new budget/root, not an extension of the expired run.

## Why this test

Previous run: 11,811 completed solves, ten deadline interruptions, no timeouts and no record. Targeted arms produced 27 parent-improvement events (ten distinct output hashes), versus zero for control. All improved graphs still differ from the reference by just one core edge; the best retained graph stays 25,904. These are worse intermediates, not advances on the independently verified 25,439 incumbent. See closeout (local file `results/targeted-repair-sep26-closeout.json`).

The hypothesis is that larger windows allow coordinated repairs missed by smaller windows. It is not established that this will escape the construction. We keep matched controls and a finite budget rather than interpreting more solves as progress.

The 16-job smoke at 64/80/96/128 free edges completed 15 jobs with no improvement; one 128-edge control exceeded the sampled 1 GiB/group limit. All twelve 64–96 jobs completed. Accordingly this run uses four matched quartets at **64, 80, 96, 80 edges**. Other parents/seeds may still hit a guard. No limit was relaxed. Smoke audit (local file `results/targeted-wide-sep26-smoke-audit.json`).

## Run identity and safeguards

- Config: `results/targeted-wide-sep26-config.json`; state/jobs: `results/targeted-wide-sep26/`.
- LaunchAgent: `<launchd-label>.ramsey.targeted-wide`; plist in `~/Library/LaunchAgents/`. One-shot RunAtLoad, no StartInterval or KeepAlive; no Codex check-in was created.
- Unchanged pinned controller, solver, oracle and hooks in `results/targeted-repair-sep26-artifacts/`; pinned Z3 in `results/window-week-sep19-artifacts/`.
- All sixteen retained parents from the previous final pool are hash-pinned. New-run depth starts at zero; historical lineage remains in preserved predecessor files. Seed 2609262230 differs from smoke.
- Sixteen nice-15 lanes: four old-method controls, four targeted fixed-anchor, eight targeted mobile-core. Each quartet freezes the same input graph. All arms share a pool, so results compare local operators, not independent population searches. Group sizes are fixed; aggregate size effects are confounded with parent history, not a randomized size trial.
- Same 180 s/job, sampled 1 GiB/group and 12 GiB aggregate RSS, 12 GiB disk floor, 1 GiB output cap, AC requirement, pool size 16, excess allowance 2048, depth cap 32.
- A saved count below 25,439 stops the run for independent primitive-notebook verification, including outputs from incomplete jobs. No automatic promotion. Zero on 282 is required for the target bound.
- Production m1 and m4-max remain PAUSED on campaign 10. No cloud, usage-reset credits, production writes or deletion.

## Verification and handoff

Independent notebook recount of the new 25,958 intermediate confirmed **13,007 red + 12,951 blue**; graph SHA256 `56fc9ed8869acb8d2a6d4d65444123f7eee118f6d2fdec0df7cc3a3029c47779`. Evidence (local file `results/targeted-repair-sep26-25958-primitive-verification.json`). This verifies a changed graph, not the unchanged seed again. Incumbent remains graph 3334326 at 25,439.

Launch check: fresh RUNNING state, sixteen active owned groups, completed results increasing, pins match, no candidate/error. Host approximately 100 GiB free, 85% memory-pressure free, AC attached; middleware/MySQL/Redis UP. Old targeted-repair launcher disabled/unloaded with plist preserved.

At next user check, inspect fresh state, actual processes, guards and saved results; independently recount any lower candidate. At terminal deadline audit matched outcomes (exclude censored pairs), distinct graph improvements/core distances, objective deltas, hashes and incomplete outputs. Confirm all numeric jobs stopped and disable/unload this launcher while preserving its plist. No automatic successor, deadline reset or fleet resume. Finite window optima/timeouts are not global impossibility proofs.
