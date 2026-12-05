# Boundary portfolio operations

This is an offline research experiment, not production campaign 10. Actual deployment and observations are recorded in `2026-09-09-durable-boundary-progress.md`; this runbook alone is not evidence that jobs are running.

## Locations and envelope

- Config: `results/boundary-campaign-sep10-config.json`.
- State/checkpoints: `results/boundary-campaign-sep10/`.
- Launcher output: `results/boundary-campaign-sep10-launchd.log`.
- macOS user job: `gui/501/<launchd-label>.ramsey.boundary-campaign`.
- Pinned solver: `results/durable-campaign-development-sep09/boundary_repair.campaign-v2`, SHA256 `9c2f1d74fca30103f4ddc520dc8cfc33b2037c289b458d6e08d01e71a73b53f7`.
- Twelve M4 lanes: six boundary sets, each with an off/sharing control pair. Six-hour solver epochs (extended from 30 minutes after the first five-hour assessment), the original 72-hour campaign window, 2 GiB RSS per solver group and 20 GiB across research groups. Limits are sampled watchdogs.
- Requires AC power and 20 GiB free disk; pauses at 8 GiB of campaign output. Evidence is never automatically deleted. A scoped idle-sleep assertion exists only while the controller runs. Closed-lid sleep, shutdown and logout can interrupt computation.

Both normal fleets stay paused on campaign 10 while offline research uses the M4. M1 has not been enrolled: a reachable, authenticated execution channel is still needed. No cloud resources are authorized.

## Inspect and stop

From `single-flip-check/`:

```sh
python3 scripts/boundary_campaign.py status results/boundary-campaign-sep10-config.json
launchctl print gui/501/<launchd-label>.ramsey.boundary-campaign
curl --noproxy '*' -fsS --max-time 8 http://localhost:36000/actuator/health
```

Create `results/boundary-campaign-sep10/STOP` to stop the portfolio. Leave it present to keep scheduled retries stopped. For example, add that exact file with a short reason through `apply_patch`. Removing only this STOP file later permits restart within the original campaign window. To unload the macOS job entirely:

```sh
launchctl bootout gui/501/<launchd-label>.ramsey.boundary-campaign
```

The guardian cleans each solver group when its controller exits, including abrupt controller death. Lane locks exclude overlapping restarts. Do not kill guessed/recycled PIDs, delete checkpoint directories, or start a second controller to work around an error. Inspect errors and immutable epoch records first. An absent recorded checkpoint is an error, not permission to restart the lane from scratch.

The user LaunchAgent retries every ten minutes when no controller is running. The STOP file, resource limits and original campaign deadline remain in force. The Codex heartbeat `continue-ramsey-r8-8-research` inspects results every two hours when model quota and the host permit; it is separate from the numerical job.

Launcher output reports completed controller runs. A trailing `STOP_REQUESTED` can therefore describe a previous clean restart while current work is healthy; use current state timestamps, LaunchAgent status and owned processes together. During the six-hour epoch experiment, do not reset a healthy solver at each two-hour follow-up just because its model count is unchanged.

## Interpret results correctly

The independently verified baseline is graph 3334326, n=282, k=8, **25,439 monochromatic K8s**. The immutable seed is `results/g3334326-sep09.txt` (SHA256 `6b81f8b0023e9ca876eac675abd258ba7e3344032892068e7316de9caf488cad`). `reported_best` is not automatically an independently verified result.

Inspect each lane's `epoch-*.launch.json`, `.result.json`, `.controller.json`, log, and checkpoint. Launch records retain the exact command, seed, treatment, source checkpoint, input/binary identities and resource envelope. Rust checkpoints retain all harvested sound constraints, not CaDiCaL's internal learned state. Repeated epochs at the same constraint count are not cumulative proof progress; consider longer uninterrupted budgets or another lead if this happens.

Preserve and independently recount any improved candidate with the primitive notebook functions before promotion. A reported zero stops the portfolio for this verification. SAT of a sampled formula is only a proposal; UNKNOWN is neither a witness nor an impossibility proof; UNSAT_SUBSPACE applies only to that fixed-core problem. A verified zero on 282 vertices would establish R(8,8) >= 283. No such witness has been found.
