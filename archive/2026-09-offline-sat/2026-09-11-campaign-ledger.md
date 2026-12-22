# SDD ledger — plan: 2026-09-09-durable-boundary-plan.md

> **Finished** · 2026-09-09 to 2026-09-11 · [September 2026: offline SAT around the 25,439 record](README.md) · [Home](../../README.md)
>
> **In short:** Ledger of the 12-lane boundary campaign through Sept 11: two six-hour epochs, no new proposals, no improvement over 25,439; sharing showed no benefit.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

> **Historical ledger.** The campaign closed on 2026-09-13 ([`2026-09-13-boundary-campaign-closeout.md`](2026-09-13-campaign-closeout.md)), so the "RUNNING" status below is out of date.

Latest health check: September 11, 08:17 EDT — all twelve epoch-000013 lanes remain healthy; no new proposal or candidate. The scientific assessment below is unchanged.

**Current status, September 11, 06:16 EDT: RUNNING, EPOCH-000013.** All 12 lanes have now completed two six-hour epochs (000011 and 000012), cleanly but without a new SAT proposal or improved graph in either arm. All twelve retained epoch-000012 graphs exactly match the independently verified 25,439 baseline. The controller automatically resumed every lane into epoch-000013 and remains healthy. The earlier wider-boundary and three-pair joint-objective probes also found no improvement; no auxiliary probe jobs remain. Keep the original 72-hour deadline (September 13 around 12:02 EDT) and resource guards unchanged; no expansion of clause sharing or additional timeout extension is justified by these results. See [`2026-09-11-boundary-six-hour-assessment.md`](2026-09-11-six-hour-epochs.md) and [`2026-09-11-joint-objective-spike.md`](2026-09-11-joint-rows.md). Finite negative budgets are not impossibility proofs.

## Context and deviations

User explicitly authorized autonomous multi-day local trials; the implementation serves that request. The root and pilot are non-Git directories, so worktree/commit/review-package scripts cannot be used. Preserve before-copies and diffs in this plan's own research results directory; do not initialize Git or touch neighboring repositories. Keep this ledger as durable scientific evidence rather than deleting it at completion.

## Preflight interface scan

| Tasks | Shared interface | Check |
|---|---|---|
| 1,2 | CLI flags, checkpoint.cnf, summary.txt | Supervisor uses only documented outputs; new directory per epoch. |
| 1,3 | Closure and exact graph count | Independent JS prototype remains unchanged; notebook is final independent gate. |
| 2,3 | Config, status and STOP | Launch follows subprocess/resource tests, not just source review. |
| 1 | Tests vs implementation | Sign fixture is hand-derived; resume retains constraints and recounts best. |
| 2 | Tests vs implementation | Real child processes and actual lock/filesystem, not source-string assertions. |
| 3 | Tests vs operations | Require observed processes/progress before claiming launch. |

Baseline: 19 boundary_repair + 14 boundary_split Rust tests pass before edits; existing dependency warnings retained. Latest quota check: 79% of five-hour window used; reset credit untouched. M4: 48 GiB RAM, 16 CPUs, 61 GiB disk free. Fleets m1/m4-max both PAUSED on campaign 10.

Task 1: implementation in progress (`durable_boundary_solver`). The first agent run was interrupted by the five-hour usage cap with partial Rust edits; it was resumed after the normal 00:33 reset on September 10. Preserved pre-change source and binary remain in `results/durable-campaign-development-sep09/`. No reset credit used.
Task 2: implemented; 15 Python behavioral tests pass, with an actual parent-only-kill mutation caught by the descendant leak test. Task review running (`review_boundary_supervisor`); do not launch unattended jobs until it passes. Reports/diff are in the development results directory.
Task 3: in progress. Heartbeat `continue-ramsey-r8-8-research` is ACTIVE every two hours in this thread. It has already fired once; numerical jobs are not yet installed. One guarded 300-second legacy control (`results/guarded-control-sep10`) is running to collect a longer reference while implementation proceeds. M1 has no configured SSH host and no remote Docker context; user asked asynchronously for hostname/user. M4 services healthy, ~61 GiB free, both fleets still PAUSED on campaign 10.

## Longer control result (September 10)

The guarded legacy CaDiCaL-fresh control finished successfully: 300.017 seconds, seed 42, B={0,1,281}, 59 proposals, 60,000 retained clauses, UNKNOWN, best 25,439 unchanged. Its final completed proposal was at 87.607 seconds; the remainder yielded no additional model. More wall time alone did not improve this particular run. This does not prove the subspace infeasible. The new portfolio varies boundary sets and seeds and compares sharing against paired controls.

The default 30-minute epochs checkpoint mathematical constraints but do not preserve solver-internal learned clauses. If later epochs repeatedly stall at the same constraint set, assess longer uninterrupted solver budgets or a different lead; do not report fresh restarts as cumulative CDCL proof progress.

## Current gates

- Rust Task 1 implemented: 25 boundary-repair + 14 boundary-split tests pass, target sign mutation caught and restored, release build passed. Source SHA256 `0d14f354f3bbedefc587cfbf9bf53798942ffae2067f32e5fc78697c9def179c`; binary `4e71881c7fb220cfde66338dabac96882962aec7260fb486a68ad18642cddc57`. Task review is running (`review_boundary_checkpoint`).
- Production-size external closure oracle passed: 1,000 sampled K8 clauses from n282/B={0,1,281} expanded to exactly the same 3,000-clause set in Rust and the unchanged independent JavaScript prototype. Input count stayed 25,439. A zero-budget resume retained all 3,000 clauses and the same best count. Artifacts: `results/closure-oracle-{off,sharing}-sep10/`, `results/closure-resume-oracle-sep10/`.
- Supervisor task review found genuine pre-launch blockers: abrupt controller SIGKILL can orphan groups; missing recorded checkpoint silently restarts; per-epoch lineage and live STOP/signal coverage need strengthening. Fix design requested. No unattended LaunchAgent installed.
- A short, attended 25-second production-size supervisor smoke is being run with two lanes and 5-second epochs. Its purpose is interface/checkpoint integration, not a performance claim or permission to bypass lifecycle fixes.

The smoke finished `CAMPAIGN_WINDOW_ENDED`, five epochs started per lane, best 25,439 unchanged. The fourth completed sharing epoch retained 83,252 constraints (74,621 resumed) and cumulative model round 24. Final in-flight epochs were deliberately stopped at the overall envelope; their latest atomic snapshots are the resume points. No longer-running launch has occurred yet.

Post-smoke inspection found a cleanup error (`Operation not permitted`) on the sharing lane, leaving its scheduler status RUNNING even though process inspection showed no solver/guardian/caffeinate processes remained. This is another lifecycle/state consistency regression to address in the guardian fix, not evidence that work is still running. Middleware/DB/Redis stayed healthy.

Task 2 fix design accepted: per-epoch guardian with parent pipe EOF cleanup and inherited lane flock; STARTING reservation before spawn; restart excludes locked lanes regardless of recorded PID; missing recorded checkpoint halts; immutable supervisor-owned launch/result lineage; live SIGKILL/STOP/SIGTERM tests. Fix wave is delegated after the Rust implementation completed; production remains undeployed.

## September 10, 06:15 restart

The second usage-limit interruption stopped both review/fix agents. Guardian code was NOT implemented; the Python source is still the pre-fix 369-line supervisor. There are no numerical processes running and no campaign LaunchAgent installed. Do not infer launch from the scheduled heartbeat.

Rust review report was saved before interruption: its sole finding is missing enforcement of checkpoint sharing-mode identity. The mathematical clause sets remain sound, but manual cross-mode resume can mislabel a treatment as control. A narrow fix plus both-direction CLI regression was assigned to the original Rust implementer. The new five-hour window is 0% used, weekly usage 78%; no reset credit used. Resume guardian implementation after the small Rust fix completes, then do one scoped/final review and launch a verified safe campaign. Avoid redoing prior experiments or reading unrelated docs.

06:18: Rust mismatch fix completed: 26 repair + 14 split tests pass (40 total), real both-direction CLI tests reject mode mismatch before creating output. Source SHA `ac3c108c5cb79c5adce3bfafb775152afcb869e731941878e119b371019964a5`, release SHA `9c2f1d74fca30103f4ddc520dc8cfc33b2037c289b458d6e08d01e71a73b53f7`. Pinned new binary `results/durable-campaign-development-sep09/boundary_repair.campaign-v2`; old pinned binaries/evidence preserved. Guardian fix resumed with the original reviewer/implementer. Final review remains required before launch.

06:26: Four guarded 300-second hotspot probes completed normally (all exit 0, UNKNOWN, unchanged best 25,439). Blue B={131,157,281}, seed44: off 59 proposals/60,000 clauses; sharing 27 proposals/83,897 clauses. Red B={65,227,281}, seed46: off 61 proposals/62,000 clauses; sharing 26 proposals/80,830 clauses. Artifacts in `results/hotspot-sep10-{blue,red}-{off,boundary}/`. These ran concurrently under a preserved bounded supervisor while the new guardian implementation was developed. More learned clauses are not proof of efficacy; no speedup or lower-bound improvement is claimed. The numeric jobs all finished before this update.

Guardian implementer reports red tests for missing checkpoint, missing immutable lineage, EPERM handling and an actual SIGKILL descendant leak. Core guardian/lifeline/lock code has been written; scheduler integration remains in progress, so do not run the edited controller until its full gate passes.

## September 10 final launch gates

Guardian implementation completed after the prior quota interruption: all 23 Python behavioral tests passed. A fresh parent-run suite passed again (12.492 seconds), including actual controller SIGKILL, live STOP/SIGTERM, no descendant leak, lane-lock restart exclusion, required checkpoint and immutable epoch lineage. See the appended review-fix evidence in `results/durable-campaign-development-sep09/task-2-report.md`.

The new production-size smoke `results/boundary-campaign-smoke-v2-sep10/` completed normally with the pinned v2 solver: CAMPAIGN_WINDOW_ENDED, five epochs per lane, both lanes READY, both latest checkpoints at epoch-000004, no cleanup errors and no remaining numerical/guardian/caffeinate processes. The fourth completed control epoch retained 51,767 constraints (44,874 resumed); sharing retained 83,323 (77,626 resumed). Best count stayed 25,439. This validates integration and resume, not an efficacy or throughput claim.

Pre-launch host check: 59 GiB disk free, memory-pressure free percentage 49%, AC attached; middleware, MySQL and Redis UP. Both m1 and m4-max fleet mappings remain PAUSED on campaign 10. No boundary LaunchAgent installed yet. A single independent final launch review is in progress (`final_boundary_launch_review`); operator instructions are in `2026-09-10-boundary-campaign-operations.md`. The actual long-running deployment remains gated on that review.

## Durable deployment — September 10, 12:02 EDT

Final review approved the code/configuration gate with no proven P1/P2 findings; report: `results/durable-campaign-development-sep09/final-launch-review.md`. The independent reviewer verified guardian ownership, missing-checkpoint refusal, immutable lineage, STOP/resource guards and Rust's both-direction sharing-mode rejection. No further implementation changes were needed after the passing smoke.

Installed the reviewed plist at `~/Library/LaunchAgents/<launchd-label>.ramsey.boundary-campaign.plist`, linted it, and successfully bootstrapped `gui/501/<launchd-label>.ramsey.boundary-campaign`. Actual controller PID at launch was 88766, parent launchd (PID 1). State creation time 1789056124.6660612 marks the start of the 72-hour window. Do not use those diagnostic PIDs as durable identities.

Observed all 12 solver processes, 12 guardians, CaDiCaL children in their owned groups and the controller-bound caffeinate assertion. All lanes were RUNNING with no cleanup errors. After roughly 30 seconds every lane had an atomic checkpoint: 43,000–49,000 clauses in the controls, 51,111–77,927 in the sharing lanes. These figures document activity, not relative performance. Campaign output was about 25 MiB, and the latest log best was unchanged at 25,439. Middleware, MySQL and Redis remained UP; the host memory-pressure free percentage was 40% during the initial launch.

The existing two-hour heartbeat was confirmed present via its automation view. Numerical execution is now an independent local LaunchAgent and does not depend on model turns or model quota. Battery, sleep/logout/shutdown, storage/resource guards or the 72-hour deadline can still stop/pause it. No reset credit was consumed. Both original fleets remain PAUSED on campaign 10; M1 is not enrolled without a reachable authenticated execution channel. No cloud resources were rented.

## First live assessment and longer-epoch phase — September 10, 17:07 EDT

The controller survived five hours without errors, completed ten 30-minute epochs in every lane, and had entered epoch-000010. All prior summaries were UNKNOWN with best 25,439. Compared with the first completed epoch, controls produced only four further SAT proposals and sharing lanes only one; none appeared in the last five completed epochs. Clause growth without a new model was confirmed to come from re-harvesting `best_flips` on resume, not a new construction. Detailed counts and interpretation are in [`2026-09-10-boundary-first-check.md`](2026-09-10-five-hour-check.md).

Applied the previously documented longer-uninterrupted-budget adjustment: set `epoch_seconds` from 1800 to 21600. Used the campaign STOP file for a clean stop; all twelve lanes became READY with epoch-000010 checkpoints, every guardian lock was free, no solver processes remained, and launchd recorded exit 0. Validation confirmed that this was the only normalized-config change, campaign identity and creation timestamp were unchanged, and all required checkpoints existed. Removed the temporary STOP file and kickstarted the SAME LaunchAgent; no duplicate campaign was created and no evidence was deleted.

Post-restart verification: all twelve lanes RUNNING at epoch-000011, each immutable launch record specifies 21,600 seconds and its own epoch-000010 source checkpoint, with six sharing and six control lanes. All twelve new atomic checkpoints exist and retain cumulative model counts. Twelve CaDiCaL processes were observed consuming about twelve CPU cores; middleware/MySQL/Redis stayed UP. Best count remains 25,439; there is no improved candidate awaiting independent verification. Diagnostic controller PID at restart was 94808; use the LaunchAgent identity, not this PID, for future control.

Next: allow at least this first six-hour epoch to complete (approximately 23:07 EDT on September 10), unless safety limits or a verified candidate require intervention. The two-hour follow-up should inspect without restarting stalled-looking but healthy solves prematurely. The experiment tests the restart-budget hypothesis, not a proven optimization. Keep both production fleets paused on campaign 10. Original campaign deadline remains September 13 around 12:02 EDT. No cloud resources or usage-reset credits were used.

## Health follow-up — September 10, 18:07 EDT

One hour into the first six-hour epoch, all twelve lanes remain RUNNING at epoch-000011 under the same controller, with a one-second-old state heartbeat, twelve active CaDiCaL processes and no errors. All checkpoint best counts remain 25,439 and cumulative proposal counts are unchanged; no new candidate requires an independent recount. This is an ongoing hard solve, not a completed negative result. Research-group RSS is about 3.4 GiB, output 692 MiB, disk 56 GiB free and memory-pressure free percentage 45%; AC is attached. Middleware/MySQL/Redis are UP and both production fleets remain PAUSED on campaign 10. Left all jobs, checkpoints, budgets and mappings untouched so the uninterrupted six-hour test can complete. No cloud spend or reset credit used.

## Health follow-up — September 10, 20:07 EDT

Three hours into epoch-000011, the same twelve lanes and controller remain healthy; twelve CaDiCaL processes have about three hours of uninterrupted elapsed time. No new proposal or improved checkpoint has appeared: best remains 25,439, with no verification flags or errors. Research-group RSS is about 4 GiB, campaign output remains 692 MiB, disk has 55 GiB free and memory-pressure free percentage is 46%. AC attached, middleware/MySQL/Redis UP, and both production fleets still PAUSED on campaign 10. Kept the six-hour experiment unchanged; its first completed result is still due around 23:07 EDT. No new jobs, source/config changes, cloud spend or reset-credit redemption.

## Health follow-up — September 10, 22:07 EDT

Five hours into epoch-000011, all twelve lanes still run under the same controller with fresh state, no errors and twelve live CaDiCaL processes. Checkpoint best counts and proposal rounds remain unchanged; there is no improved candidate to recount. Research-group RSS is about 5.1 GiB, output remains 692 MiB, disk has 55 GiB free and memory-pressure free percentage is 48%; AC attached. Middleware/MySQL/Redis remain UP and both production fleets remain PAUSED on campaign 10. Preserved the final hour of the six-hour test without intervention. The next scheduled follow-up should assess completed epoch-000011 summaries against the saved proposal counts before deciding on another research-policy adjustment. No source/config changes, duplicate jobs, cloud spending or reset credit used.

## Completed long-epoch assessment and wider spike — September 11

All twelve epoch-000011 summaries are clean exit 0 / UNKNOWN with approximately 21,600 seconds elapsed and no additional model rounds in any lane. Best stays 25,439. No improvement or subspace impossibility was established. The same controller automatically resumed all twelve lanes into epoch-000012 with no errors; health check showed middleware/MySQL/Redis UP, 54 GiB disk free, about 4.5 GiB research RSS and both original fleets still PAUSED on campaign 10.

Under the user's explicit authority for new local research trials, used the existing CLI (no code changes/builds) for two bounded larger-boundary probes: B={0,1,2,281} and B={0,1,2,3,4,281}, sharing OFF, 300-second budgets with existing guardian lifelines and a 330-second outer deadline, AC/disk and 2 GiB-per-group guards. The original portfolio was never paused or restarted. Config and artifacts are in `results/boundary-wider-spike-sep11-config.json` and `results/boundary-wider-spike-sep11/`.

Both probes completed: B4 73 proposals/74,000 clauses; B6 107 proposals/108,000 clauses; both UNKNOWN and unchanged best 25,439. Their best files exactly match the notebook-verified seed. Independent raw-bit geometric audits validated all 182,000 final clauses, including complete free-edge coverage, signs and fixed-core colors. Guardian results confirm clean exits; only the original twelve CaDiCaL processes remain. About 14 MiB of scientific artifacts were retained. See [`2026-09-11-boundary-six-hour-assessment.md`](2026-09-11-six-hour-epochs.md) for hashes, controls and limits of the conclusions.

Do not promote these wider windows on proposal count alone; they have not improved quality. Next bounded lead: assess existing objective-driven joint-row repair on the current graph 3334326 instead of another pure SAT-time extension. That next comparison is NOT running yet. Preserve current six-hour jobs and their original September 13 deadline while preparing it. No cloud resources or reset credits were used, and no production files or mappings changed.

## Completed joint-objective spike — September 11, 04:21 EDT check

Ran the pre-existing `joint_pilot` CLI, without a source change or rebuild, under the tested guardian/lifeline mechanism. Its tiny n11/k4 anchor matched the exhaustive joint optimum and final recount. On graph 3334326, pairs (157,281), (131,281) and (227,281), each with 30 seconds per mutual-edge-color case, all retained delta 0 at distance 0. Reported moves were 40,000, 40,464 and 42,224 respectively. Total batch runtime was 186.602 seconds; both anchor and batch exited 0 with no cleanup error. No candidate was emitted. See [`2026-09-11-joint-objective-spike.md`](2026-09-11-joint-rows.md) for exact hashes, budgets and artifacts.

The spike was an incomplete objective-driven heuristic, not a proof of local optimality. Only these three pairs and finite budgets were tested. Fresh process inspection shows no joint-pilot child remains, twelve main CaDiCaL jobs continue at epoch-000012, and the campaign state has no errors. Middleware/MySQL/Redis are UP, both original fleets remain PAUSED on campaign 10, AC is attached, disk has 53 GiB free and memory-pressure free percentage is 49%. No long-running settings or checkpoints were changed; the original September 13 deadline remains. Next follow-up: inspect the second six-hour epoch's completed results before changing the portfolio. No further objective probe is currently running, no cloud resources were rented, and no reset credit was used.

## Second long-epoch assessment — September 11, 06:16 EDT

All twelve epoch-000012 summaries are UNKNOWN with unchanged best 25,439; all guardians exited 0 with no cleanup error. Comparison against epoch-000011 confirms zero new model rounds in every lane. Controls added 3,724 constraints and sharing lanes added 10,781 only through initial re-harvesting, not new graph proposals. Every retained best file matches the primitive-notebook-verified input SHA256; no candidate requires independent promotion. Details and per-boundary cumulative counters are in the appended second-epoch section of [`2026-09-11-boundary-six-hour-assessment.md`](2026-09-11-six-hour-epochs.md).

The same controller has automatically resumed all twelve lanes into epoch-000013. Fresh state, all twelve atomic checkpoints, twelve active CaDiCaL children and launchd status confirm ongoing operation. Numeric-process RSS is about 4.05 GiB, output 832 MiB, disk free 53 GiB and memory-pressure free percentage 51%; AC attached. Middleware/MySQL/Redis remain UP and both original fleets stay PAUSED on campaign 10. Kept the original configuration, checkpoints and September 13 deadline unchanged; no duplicate/new trials, code changes, cloud rentals or reset-credit redemption. There is no demonstrated sharing benefit after two completed six-hour epochs. Continue supervision of the bounded existing portfolio; do not repeatedly describe unchanged in-flight epochs as new scientific results or extend the envelope by default.

## Health follow-up — September 11, 08:17 EDT

About three hours into epoch-000013, the same controller and twelve CaDiCaL children remain active with fresh state and no errors. Every current checkpoint's best count (25,439), model round and clause count matches the preceding check; no new graph needs independent recount. This is an unchanged in-flight solve, not another completed negative result. Numeric-process RSS is 4.94 GiB, campaign output 832 MiB, disk free 53 GiB and memory-pressure free percentage 51%; AC attached. Middleware/MySQL/Redis are UP and both production fleets remain PAUSED on campaign 10. Left jobs, mappings, resource limits and the September 13 deadline untouched. No new jobs, cloud spend or reset-credit use.
