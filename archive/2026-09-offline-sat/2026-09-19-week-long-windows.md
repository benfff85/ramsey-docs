# Seven-day mixed-window Ramsey search

> **Superseded** by [The week-long window search: twelve lanes](2026-09-23-twelve-lanes.md) · 2026-09-19 to 2026-09-26 · [September 2026: offline SAT around the 25,439 record](README.md) · [Home](../../README.md)
>
> **In short:** Seven-day plan for four M4 Z3 lanes searching 48-96-edge core-and-row windows around graph 3334326 (25,439). Superseded by the twelve-lane continuation on Sept 23.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

**Current execution changed September 23:** the user-approved twelve-lane continuation is now active. Read the [current handoff](2026-09-23-twelve-lanes.md) before using any commands below. This document's four-lane paths, envelope and STOP example are historical; do not start the September 20 root alongside the current run. The original September 26 deadline is unchanged.

## Run and objective

The user requested a local experiment that can run for about a week while model quota is scarce. Its original immutable stop time is **September 26, 2026 at 05:58:27 EDT** (09:58:27 UTC; epoch 1790416707). The deployed September 19 v3 run stopped after 239 attempts when a process-health read timed out. An audited continuation was loaded **September 20 at 09:13 EDT**, preserving the original deadline and all scheduling progress. See the [recovery report](2026-09-20-week-long-recovery.md) and live launch audit (local file `results/window-week-sep20-artifacts/launch-audit.json`). This does not restart or extend the expired September 10 boundary campaign.

The objective is to improve graph 3334326, n=282, k=8. Its independently verified baseline remains **25,439 monochromatic K8s** (12,223 red + 13,216 blue). A zero count is required for an R(8,8) >= 283 witness. No new bound is claimed.

Four low-priority M4 lanes use 48-, 64-, 80- and 96-edge free sets. Each lane independently cycles both colors and sparse/dense coupled core-and-row patterns, seeded by actual monochromatic K8s through vertex 281. Core endpoints also have their edge to vertex 281 free. Every attempt starts from the immutable verified seed, with total mono-K8 count as the objective; neither degrees nor a K8-free core are imposed as hard constraints. Exact free edges, RNG seed and pattern are retained per job. These are heuristic neighborhoods, not a uniform sample or a complete search.

## Envelope

- At most four solver groups, each `nice 15`, with **15 minutes per attempted window**.
- Sampled RSS limits: **1 GiB per group, 4 GiB aggregate**. These are watchdog limits, not kernel-enforced instantaneous caps.
- At least **12 GiB free disk**. The original v3 output budget was **3 GiB**; its 55,105,872 retained bytes leave **3,166,119,600 bytes (about 2.95 GiB)** for the continuation directory. Restarting does not replenish this budget. Artifacts outside the run directories are additional; the free-disk guard also applies. About 43 GiB was free at the September 20 launch. No existing user data was deleted to make room.
- AC power required. A scoped `caffeinate -i` assertion prevents idle sleep while the controller is active; it does not override closed-lid sleep or shutdown. Keep the Mac plugged in, logged in, and its lid open.
- Absolute seven-day deadline is part of the configuration identity and is never reset on restart. There is no automatic extension.

Both production fleets remain PAUSED on campaign 10; only the M4 native offline jobs are enrolled. No M1 execution, cloud rental, production deploy, database mutation or usage reset was performed.

## Restart and stop behavior

The numeric job runs through macOS, independently of an active chat or model quota. The separate Codex research heartbeat retains its two-hour schedule; on September 20 its instructions were updated to supervise this continuation and leave expired trials stopped. It is not required for numeric execution.

The user LaunchAgent runs at login and retries every ten minutes when its controller has exited. Clean interruptions and resource stops can resume within the original deadline. Finished attempts are not repeated; timed-out/interrupted windows are inconclusive and the scheduler advances to new attempts. **This saves attempt progress, not Z3's internal learned/search state.** Logout/reboot pauses computation until the user session is available again. A hard machine shutdown is not guaranteed to leave every active job's final record; missing required guardian evidence fails closed for inspection.

Each detached guardian owns one newly launched process group, a lane lock and a parent lifeline. Controller death closes the lifeline and triggers cleanup. Recovery checks locks and tokens; it never signals persisted PIDs. The macOS EPERM fallback permits a short fresh-snapshot polling interval for a transient exiting group, but accepts only absent/zombie-only groups. Persistent live/unknown states and unreadable process tables remain errors.

A per-group memory-limit event cleans and skips only that window; peers continue. The aggregate memory limit stops all lanes for a ten-minute scheduler cooldown. Battery, low disk and output limits stop work and prevent new launches until their conditions clear. An unavailable RSS check now produces recoverable `RESOURCE_CHECK_FAILED`: all owned work is cleaned, and the scheduler retries after ten minutes. A positive own-group RSS preflight is required before launch. Unreadable measurements never permit work. No automatic evidence pruning or guard relaxation occurs. Genuine solver, cleanup or unexpected-result errors remain terminal and need inspection.

Any candidate is retained and halts the portfolio for an independent primitive-notebook recount; it is never automatically promoted. If a solver fails after writing a candidate, both the error and pending candidate path are preserved. Zero is not announced as a bound without full independent verification. A timeout is not a lock certificate or an impossibility result.

To stop persistently, create the exact file `results/window-week-sep20/STOP` with a short reason (using `apply_patch`), then optionally unload the job:

```sh
launchctl bootout gui/501/<launchd-label>.ramsey.window-week
```

STOP is a terminal user stop: removing the file alone does not override the saved terminal status. Do not edit state/deadline to force a restart. SIGTERM alone is a recoverable interruption, so use STOP for an intentional lasting stop. Never kill guessed historical PIDs.

## Locations

- Config: `results/window-week-sep20-config.json`.
- State and exact new job evidence: `results/window-week-sep20/`. New jobs begin at `job-000000239`; state counters include the 239 parent-run attempts.
- Launcher log: `results/window-week-sep20-launchd.log` (a quiet log during a solve is normal; inspect state timestamps).
- LaunchAgent: `~/Library/LaunchAgents/<launchd-label>.ramsey.window-week.plist`.
- Reviewed controller, unchanged guardian, parent-state snapshot, prior-run audit and launch audit: `results/window-week-sep20-artifacts/`.
- Pinned native solver, Z3, Rust source and verified seed: `results/window-week-sep19-artifacts/`.
- Preserved stopped parent: `results/window-week-sep19-v3/`, including its original CONTROLLER_ERROR state and a STOP marker. Older `window-week-sep19` revisions are historical, not active targets.
- First failed native smoke: `results/window-week-sep19-smoke/` — retain its CLEANUP_ERROR record; do not restart.
- Successful second smoke: `results/window-week-sep19-smoke-v2/` — eight clean 20-second timeouts, no candidate, all groups empty and locks free afterward. It is complete, not a running experiment.
- Third smoke: `results/window-week-sep19-smoke-v3/` — eight deliberately memory-limited windows skipped cleanly; not evidence of an improved graph.
- Cleanup reproduction: `results/cleanup-native-sep19/observations-heavy.json`.

Read status from the project directory:

```sh
python3 -m json.tool results/window-week-sep20/state.json
launchctl print gui/501/<launchd-label>.ramsey.window-week
curl --noproxy '*' -fsS --max-time 8 http://localhost:36000/actuator/health
```

## Verification before launch

On September 20, all **25 controller tests, 29 guardian tests and 16 solver-status tests** passed (70 total). The new regressions cover failed/empty RSS preflight, cleanup after a live health-check failure, and restart without repeating completed attempts. Read-only review checked failure precedence and the 239-attempt state migration; its empty-preflight caveat was fixed with a failing-then-passing regression. All eight pins, parent checkpoint, cumulative counters, per-slot ordinals, configuration identity and unchanged deadline were checked before launch.

The unchanged pinned native Paley(17) anchor matched brute force at optimum 136 on September 19; it was not rebuilt or re-derived on September 20. The successful second smoke completed eight timeout/cleanup cycles in about 41 seconds; no cleanup errors, leaked groups or candidates were observed. Reviews also covered the bounded EPERM cleanup handling. At the September 20 09:15 EDT live check, all four Z3 processes were using CPU at nice 15, four resumed windows had completed at delta zero, no candidate existed and the middleware was UP.

Native executables were copied from the already-tested builds, not rebuilt. Active jobs do not use mutable `target/release` or live source files. Preserve all artifact revisions, configurations and prior error records. The older numeric `<launchd-label>.ramsey.boundary-campaign` remains disabled/unloaded. September 20 test and pin verification is retained in verification.json (local file `results/window-week-sep20-artifacts/verification.json`).
