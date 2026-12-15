# Cleanup permission warning — reproduced zombie-only group failure

## Finding — September 13, 2026

On this Mac (macOS 26.6.2, Darwin 25.6.0), signalling an owned process group containing only an exited, unreaped process returns `PermissionError / EPERM`. The existing `OwnedProcess.stop` fallback counts every `ps` group entry—including defunct processes—and therefore rethrows the error even when no executable process remains.

This is a **reproduced bug in the unmodified cleanup path**, not merely a guessed explanation. It is consistent with the boundary-campaign and window-07 cleanup warnings. Those historical records lack the process states at the exact failure instant, so this does not retroactively prove which signal or process transition caused each warning. Their original CLEANUP_ERROR records remain unchanged.

## Two controlled checks

1. A temporary helper created one child in its own group, let that child exit and deliberately waited before reaping it. The snapshot showed UID 501, state Z, command `<defunct>`. Signal 0, SIGTERM and SIGKILL all returned EPERM for that known, unreaped child group. Its PID could not be recycled while its parent deliberately retained it. The parent then reaped it and exited 0.
2. The existing, unmodified `OwnedProcess` launched a trivial Python child. After a fresh snapshot showed the owned child in state ZN, `group_member_count` returned 1 and `stop()` raised PermissionError at the SIGTERM call. Reaping that direct child with `wait()` and invoking the existing cleanup again succeeded; the group then had zero members.

Both checks used only newly created diagnostic children. No historical or guessed PID was signalled. All diagnostic children were reaped; no numerical research process remains. The source SHA256 stayed `f717200e5316ebcee7df966f1e407c6fc4f0aeff43057208c1efc1da77da3fc7`.

Raw snapshots, errors and the second check's traceback are preserved in evidence.json (local file `results/cleanup-zombie-diagnosis-sep13/evidence.json`).

## Source corroboration

The public [Apple XNU signal implementation](https://github.com/apple-oss-distributions/xnu/blob/main/bsd/kern/kern_sig.c) filters zombie processes out of the process-group signalling iteration and returns EPERM under its POSIX path when no eligible member was found. This is consistent with the observed zombie-only group behavior. The inspected upstream main branch is not claimed to be the exact source of the installed kernel; the local controlled checks establish this host's behavior.

## Original bounded proposal

Keep signalling only explicitly owned groups. On EPERM, inspect a fresh process-table snapshot including process state. Re-raise if any non-zombie member remains or the snapshot cannot be parsed reliably. If the group has vanished or contains only defunct entries, proceed to reap the owned direct child and close its log. Do not blanket-ignore PermissionError, relabel old results, signal recovered PIDs, or change any solver budget.

Before accepting the change, add a failing regression with a real unreaped owned child, retain the live-permission-failure regression, and test normal/timeout cleanup with descendants. This is a small lifecycle correction, not a clique-count or search-strategy change.

The diagnosis initially stopped at the brainstorming approval gate. The user then explicitly approved this bounded lifecycle fix; implementation and verification are recorded below. That approval did not launch or extend a research trial.

## Implemented and verified — September 13, evening EDT

The supervisor now uses a dedicated `live_group_member_count` helper only in its EPERM fallback. A fresh `ps -axo pgid=,stat=` snapshot distinguishes Z/ZN defunct entries from executable processes. Any other state, including an unknown state, remains conservatively live. Malformed rows, command failures and timeouts propagate as cleanup failures. The general `group_member_count` helper, process ownership, signals, guardian lifeline, locks and search budgets are unchanged.

Test-driven verification reproduced the old failure with a real unreaped owned child before changing the source. The expanded suite passes all 28 tests, including live permission failures, vanished/mixed/unknown-state groups, malformed/failed snapshots, normal-exit descendant cleanup, wall/memory limits, controller SIGTERM and SIGKILL, restart exclusion and checkpoint retention. The real zombie regression also passed 50 consecutive runs. A separate read-only code review found no issues.

Source SHA256 after the fix: `94b79d28110faf8ac9c3621d78bfcee32af9824265f25904cc1da25c859952da`. The original source and tests, failing and passing logs, review and provenance are retained under cleanup-zombie-fix-sep13 (local file `results/cleanup-zombie-fix-sep13/verification.json`). This local pilot directory is not a Git repository; nothing was committed or deployed to the production services.

Historical campaign and window-07 records remain unchanged, including their CLEANUP_ERROR labels. This fix does not turn the timed-out window into a completed result, prove that every historical warning had this cause, or alter any clique count. No numerical job was restarted and the mixed core-and-row pilot remains only a proposed next experiment.

## Research and host state

The finished row-window pilot remains seven completed no-improvement windows and one inconclusive timeout; best is 25,439. The original 72-hour campaign remains ended. Both production fleets stay paused on campaign 10; middleware/MySQL/Redis are UP. Host disk free is approximately 50 GiB and memory-pressure free percentage 53%. No candidate recount is pending, no cloud compute was rented, and no usage-reset credit was used.
