# September 23 twelve-lane window-search continuation

> **Finished** · 2026-09-23 to 2026-09-26 · [September 2026: offline SAT around the 25,439 record](README.md) · [Home](../../README.md)
>
> **In short:** Raised the offline search from four to twelve Z3 lanes, continuing from job 4017. Ended at the September 26 deadline with no candidate; verified baseline remains 25,439 K8s.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

**Final status: ENDED at the original September 26 deadline.** The numeric launcher is disabled/unloaded and its plist preserved; the heartbeat is deleted. No candidate or new bound was found. See the [final handoff](2026-09-30-handoff-log.md) and audit (local file `results/window-week-closeout-sep26.json`). The launch/run instructions below are historical, not authorization to restart.

The user approved increasing the existing four-lane offline R(8,8) search to twelve lanes without losing much progress. The same macOS LaunchAgent, `<launchd-label>.ramsey.window-week`, now runs the pinned controller at `results/window-week-12lane-sep23-artifacts/window_campaign.py` with `results/window-week-12lane-sep23-config.json`. The live state and new jobs are in `results/window-week-12lane-sep23/`. Read the durable progress handoff for the latest check.

The original seven-day deadline remains **September 26, 2026, 05:58:27 EDT (1790416707)**. Do not extend or reset it. The verified baseline is still graph 3334326 with **25,439 monochromatic K8s**. A candidate halts for an independent primitive-notebook recount; only zero on 282 vertices could establish the proposed new bound. A completed zero-improvement local window excludes only its exact free-edge set. Timeouts, memory limits and interruptions are inconclusive.

## Audited handoff

The four-lane September 20 controller was unloaded cleanly, without a terminal STOP marker, so the original checkpoint remains recoverable if this new launch fails. At cutover its state was `CONTROLLER_INTERRUPTED`, with no active jobs or candidates and next index **4017**. The 3,778 continuation jobs, numbered 239–4016, were contiguous; every launch, guardian and controller-result token matched, every lock was free, and no candidate or cleanup error was present. Cumulative counts were 2,188 completed delta-zero, 1,152 timeouts, 657 per-group memory limits and 20 interruptions. Four previously in-flight windows were interrupted during the handoff; no completed attempt was rerun. The stopped state is preserved byte-for-byte at `results/window-week-12lane-sep23-artifacts/prior-state.json` (SHA256 `bcbadaa9d9bfa5a92ebc1c60be3fb39cdd8540c62292df6882308347b15f1223`). The original September 19 parent remains preserved separately.

The new state retains creation time, deadline, counters, per-slot attempt ordinals for slots 0–3 and next index 4017. New slots 4–11 start at ordinal zero and all twelve lanes use unique global job indices. The new configuration identity is `e9745407ef27d09e844a1a702f1c73ff39f19b5768657ab67d66365fb035f44c`. It pins the unchanged native solver, Z3, seed, old configurations and prior states, plus the new controller and guardian. The old controller source and stopped root were not modified; the prior LaunchAgent plist is preserved in the new artifacts directory.

The previous continuation root used **794,955,674 bytes** at cutover. Added to the original September 19 root's **55,105,872 bytes**, the cumulative retained charge is **850,061,546 bytes**. The new root's cap is **2,371,163,926 bytes**, keeping the original total output allowance exactly 3 GiB. No output/artifact deletion or budget reset was used. The cutover measurements and hashes are retained in the launch audit (local file `results/window-week-12lane-sep23-artifacts/launch-audit.json`).

## Envelope and supervision

- Twelve low-priority (`nice 15`) local M4 solver groups; 48/64/80/96-edge windows repeat by slot. Each window still has a 900-second wall limit.
- Sampled watchdog caps: 1 GiB RSS per group and 12 GiB aggregate. These are not instantaneous kernel limits. A per-group breach skips only that window; an aggregate breach stops the controller for a recoverable launcher retry.
- At least 12 GiB free disk, the cumulative output cap above, AC power required, scoped idle-sleep assertion, and original deadline. Do not relax guards or use cloud compute.
- The same launcher retries recoverable interruptions every ten minutes. The older root has no active launcher; do not start it concurrently. Inspect a terminal error before any recovery action.
- Both production m1 and m4-max fleets remain PAUSED on campaign 10. Do not resume them while these resources are assigned to offline work.

After bootstrap, all twelve slots became active with twelve `nice 15` Z3 processes using about 1,197% CPU combined, about 3.7 GiB Z3 RSS, and the first new completed window at delta zero. There was no candidate or error; host disk had about 41 GiB free, memory-pressure free percentage was 80%, AC was attached, and middleware/MySQL/Redis were UP. This is a launch check, not a measured 3× throughput claim. The full Python suite passed **71 tests**; the targeted twelve-lane test was observed failing against the old eight-lane cap and passing after the bounded change. The unchanged solver target passed **16 Rust tests**. A broader `cargo test --locked` does **not** currently compile: the unrelated `src/bin/hoist_carry_validate.rs` calls `carry_forward` with two arguments although the current worker API requires three and returns a tuple. That failure was not caused or fixed by this handoff, and the active pinned solver is unchanged.

To inspect the live run: `python3 -m json.tool results/window-week-12lane-sep23/state.json` and `launchctl print gui/501/<launchd-label>.ramsey.window-week`. The active launch log is `results/window-week-12lane-sep23-launchd.log`. A quiet log during a solve is normal; check state timestamps and actual solver processes. The separate two-hour Codex heartbeat was updated to this new root and remains quiet while healthy. The numerical job does not depend on model quota.
