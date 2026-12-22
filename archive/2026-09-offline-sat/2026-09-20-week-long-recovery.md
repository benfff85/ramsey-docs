# September 20: week-search recovery

> **Superseded** by [The week-long window search: twelve lanes](2026-09-23-twelve-lanes.md) · 2026-09-19 to 2026-09-20 · [September 2026: offline SAT around the 25,439 record](README.md) · [Home](../../README.md)
>
> **In short:** Restarted the four-lane offline M4 window search at job 239 after a controller timeout stopped it. Audit: 119 completed delta-zero windows, no candidate; baseline stays 25,439 K8s.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

## Outcome

The four-lane M4 search is **running again**, starting at job 239 and preserving the original **September 26, 2026, 05:58:27 EDT** deadline. At the 09:15 EDT audit, four resumed windows had completed with no improvement and four were actively solving. No candidate has been saved; the independently verified baseline remains **25,439 monochromatic K8s**, not a new Ramsey bound. Production m1 and m4-max fleets remain paused on campaign 10.

## Why it stopped

The September 19 v3 controller treated a three-second timeout of its read-only `ps` RSS query as terminal `CONTROLLER_ERROR`. Ten-minute launcher retries could not resume that terminal state. The Mac had rebooted about eleven minutes before the recorded failure, but the exact cause of the query slowdown was not captured.

The full parent audit found 239 consecutive job records, matching guardian/launch/result tokens, no cleanup errors, free locks and no candidate files:

| Free edges | Completed, delta 0 | Timeout | Memory limit | Interrupted |
|---|---:|---:|---:|---:|
| 48 | 62 | 7 | 42 | 4 |
| 64 | 19 | 18 | 2 | 4 |
| 80 | 20 | 18 | 0 | 4 |
| 96 | 18 | 17 | 0 | 4 |
| Total | 119 | 60 | 44 | 16 |

Timeouts, memory limits and interruptions are inconclusive. Completed delta-zero results exclude improvement only in those particular free-edge sets. No claim about all larger moves follows.

## Bounded fix and verification

Unavailable RSS reads now lead to nonterminal `RESOURCE_CHECK_FAILED`. The controller stops and cleans all owned jobs; launchd may retry after ten minutes under the same caps and deadline. A successful preflight must actually include positive RSS for the controller group. Missing or empty evidence cannot authorize launch. Solver failures, unexpected results, failed cleanup and candidates retain their terminal handling. No native search or guardian change was made.

The original failure and empty-preflight case were reproduced in regressions before the fix. All 25 controller, 29 guardian and 16 solver-status tests pass. Review checked failure precedence and state migration; its empty-preflight concern was fixed with a regression. The pinned native anchor previously matched brute force at 136 on September 19 and the native artifacts are unchanged.

The continuation preserves the original creation time, next index 239, per-slot attempts `[115,43,42,39]` and counters, with a new configuration identity and a byte-identical parent checkpoint. The old failed state is not rewritten. Its 55,105,872 output bytes are charged against the original 3 GiB allowance, leaving 3,166,119,600 bytes for new run output.

## Operational handoff

- Active config: `results/window-week-sep20-config.json`.
- State and new evidence: `results/window-week-sep20/`; counters are cumulative across parent and continuation, while new job files start at 239.
- Pinned controller and unchanged guardian: `results/window-week-sep20-artifacts/`.
- Native solver, Z3 and verified seed: immutable `results/window-week-sep19-artifacts/`.
- Parent evidence: `results/window-week-sep19-v3/`, now with a STOP marker; do not restart it.
- Launcher: `gui/501/<launchd-label>.ramsey.window-week`; current log is `results/window-week-sep20-launchd.log`.

Configuration identity: `66794c935c163c7d0aea61aca7fc71595dd177465ce010ec5a963e900abfe486`. Controller SHA256: `4ffab25ed4b63f0e584cc2836a9ee8599585012f743a30cf72a90018d03a74a4`. Guardian SHA256: `2be9b611954b41089b8c6baf81dce6ec29b8655d3924c00f102bc24c76295e73`. All eight configured pins were verified before and after launch.

At the live check the host had about 43 GiB free, AC attached, middleware/database/Redis UP, and four CPU-active Z3 processes at nice 15. The same sampled 1 GiB/group and 4 GiB aggregate guards, 12 GiB free-disk floor and 900-second windows apply. Keep the Mac plugged in, logged in and lid open. Numeric execution is local and independent of model quota; the separate research heartbeat was not changed.

Any candidate halts for independent primitive-notebook recount before promotion. No cloud spend, credit reset, production mutation, automatic extension or user-data deletion was performed. See the [runbook](2026-09-19-week-long-windows.md), launch audit (local file `results/window-week-sep20-artifacts/launch-audit.json`), and parent audit (local file `results/window-week-sep20-artifacts/prior-run-audit.json`).
