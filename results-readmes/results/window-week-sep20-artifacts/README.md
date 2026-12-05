# September 20 continuation of the seven-day search

The prior v3 run stopped when a read-only RSS process-table query timed out. All 239 jobs were audited: 119 completed at delta zero, 60 timed out, 44 hit per-group memory limits, and 16 were interrupted. No candidate was saved; all guardian tokens match and cleanup records are clean. The old error state is preserved, not relabeled as successful.

The only controller change classifies unavailable RSS checks as RESOURCE_CHECK_FAILED: stop/clean all work, then permit the existing 10-minute scheduler retry. A preflight read must show positive RSS for the controller group before any solver launches. Solver errors, malformed state, failed cleanup and candidates remain terminal. Native search code and the guardian are unchanged.

The continuation preserves the original creation time and September 26 09:58:27 UTC deadline, carries cumulative counters, next job index 239 and the four per-slot attempt ordinals, and records an explicit parent identity. The new configuration identity reflects the pinned new controller; old files are neither moved nor overwritten. New job files begin at job-000000239. The source checkpoint and prior audit are retained here for reproducibility.

Launched September 20 at 09:13 EDT through the existing LaunchAgent. `launch-audit.json` captures four CPU-active lanes, four new completed delta-zero windows, no candidates and healthy services at 09:15 EDT. `verification.json` records 70 passing tests and pin checks. The active runbook is `../../docs/2026-09-19-week-long-window-campaign.md`; `prior-launch-agent.plist` is historical and must not be loaded over the current continuation.
