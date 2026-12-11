# Vast trial, 2026-12-11: cube trees on rented CPUs over SSH

the owner's request: "run a trial for $1 or so … most bang for the $1, target $1 but max out at $2", SSH only.
**Total spend: $1.00. Seven parked wave-3 trees closed, each 5% sample-certified at home.**

## What ran
- Trees parked at the M4's 12 CPU-h budget (`B` in `a3/ytrees.tsv`) were resumed from their home `nodes.json`.
- **Solver:** each box built `perm-sat-up` natively from the same source (`bundle-scripts/setup.sh`).
- **Orchestrator:** a Linux copy of `cube_tree.py` (`bundle-scripts/cube_tree.py`): GNU `time` instead of BSD
  `time -l`, and `CUBE_TREE_NO_CHECK=1`, which skips the end-of-run certification.
- **Queue:** `drive.sh` resumed trees with the home runner's arguments (cap 30, k0 10, split 2, max-depth 40).
- **Coming home:**
  - `pull.sh` (rsync every 5 min) brought everything to `/Volumes/crucial-p3-nvme/ramsey-scratch.noindex/vast-trial-20261211/`.
  - `merge_tree.sh` merged a finished tree (`--partial` for a stopped one): `nodes.json`, `out/`, `hint/`, certs and
    the log, plus a `V` or `B` line in `ytrees.tsv`.
  - `finish_tree.sh` = wait for a post-end pull, merge, check every leaf's hint and cert, then run the 5% sample check.
- **Trust:** only home checks count. The ledger counts a family only after the full `cube_tree.py check`.

## Boxes

| box | CPU | $/h (bid) | time | per-lane CPU vs M4 | outcome |
|---|---|---|---|---|---|
| 65213918 | Threadripper PRO 9995WX, 96C | 0.32 | 25 min | 0.96x | closed a43; outbid (RTX 3090 host) |
| 65218033 | 2x EPYC 7B12, 128C | 0.27 | 42 min | **6.15x** | progress only; stopped by us |
| 65223714 | Threadripper PRO 9985WX | 0.64 | ~1 min | — | outbid at once (RTX 5090 host) |
| 65224239 | Ryzen 9 9900X, 12C (GTX 1650 host) | 0.095 | 5.1 h | 1.17x | closed 6 trees |

## Trees closed (all 5% sample-certified at home, seed 20261211)
- y336_168-112_f2_a43
- y248_248-31_f3_a61
- y1680_140-80-60_f2_a139
- y210_210-35-35_f2_a41
- y224_224-56_f2_a209
- y660_220-60_f2_a131
- y224_224-28-28_f2_a209

Advanced and merged home as partial: y360_180-60-40_f2_a199, y210_210-70_f2_a169, y336_168-112_f2_a281.

## Lessons
- **Per-lane speed decides value, and Cinebench does not predict it.** Benchmark the reference tree
  (`ytree10-y105_105-105-35-35_f2_a16`, compared by `compare_val.py`) on a few lanes before committing.
  - Single-socket Zen 4/5 is about 1x the M4.
  - A loaded dual-socket Zen 2 box was 6x slower, and its wall-capped cubes over-split.
- **Correctness:** reference verdicts were identical on every box.
  - 1,022/1,024 clause counts match the M4; the two Zen 5 boxes match each other exactly.
- **Bandwidth is billed** (box 4: $0.0156/GB up). Pulling certs was about 30% of that box's cost.
- **Home finding: the M4's 30 s cap is wall time.**
  - Oversubscribed M4 lanes give a timed-out cube only about 12 s of CPU (median); a Vast lane gives 30 s.
  - That is why these trees ballooned into budget deferrals.
  - Proposed: a CPU-time cap in perm_sat_up.
- **Ops:**
  - Container `--ssh` mode forces tmux: create `/root/.no_auto_tmux` at boot.
  - Some hosts lack SFTP: upload with `ssh … 'cat > f' < f`.
  - Use the `ssh_host`/`ssh_port` proxy when the direct port is firewalled.
  - Pull every 5 min.

`vssh`/`vscp`/`pull.sh` read the host and port from the session scratchpad's `hostport` file; update the paths to
reuse them.
