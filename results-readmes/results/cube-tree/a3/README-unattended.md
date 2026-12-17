# Unattended search on the M4 and M1

This runbook describes the five-day run that began on 2026-12-14 at 03:40 UTC. The machines handle search and
bookkeeping locally. Publication is separate. See the [ledger snapshot](../../../../STATUS.md) for counts.

## M4 (`results/cube-tree/a3/`)

**`supervise.py`** runs detached from the Claude session, as its own session with parent process 1. It survives
the session ending, but **not a reboot**: after one, start it again from Terminal (below).

The supervisor runs from Terminal. The earlier launchd test stalled while accessing certificates on the external NVMe.
Both macOS permissions and drive responsiveness need checking after a restart.
- On 12-14 a launchd version's trees all hung in `open()` for 75 minutes, with 0% CPU.
- The agent is kept as `~/Library/LaunchAgents/<launchd-label>.ramsey.a3-supervisor.plist.disabled`.
- To use it, grant python3 access to removable volumes (or Full Disk Access) first.

Every 2 minutes it does the following:
- **Runners.** It keeps the four lower-bound runners alive: `ytrees6.py --auto-resume --fallback-parked 12`, lanes
  normally 4/4/4/6, `--nth 0..3`, logging to `ytrees6b{,1,2,3}.out`.
  - The [December 17 worker trial](../../cpu-solver-20261217/load/README.md) uses 3/3/4/4.
    With `M4-20-TRIAL` present, the runner caps its width when it launches each tree.
    The supervisor still identifies runners by their original arguments. Check the
    `cube_tree.py run` processes or the start lines in `run.log` for effective widths.
  - They work through the 282 queue by estimated cost. The 12 priced families above the old 15-hour cutoff are included.
  - A runner rechecks ownership before claiming a family. When fresh work runs out it tries eligible parked trees.
  - Each tree has a 12 CPU-h budget, with R1 early parking, one extension when nearly done, and R4.
  - A restarted runner resumes its tree (`runner-TAG.current`).
  - Each eligible parked tree gets one additional pass of up to 12 CPU-hours.
- **Reopener.** It keeps `reopener2.sh 4 900` alive (TREE OPEN trees).
- **Disk guard.** It trips when the internal disk has under 15 GB free, or the NVMe is missing or has under 100 GB.
  It then writes `STOP-DISK` and stops every tree cleanly (state saved). Runners restart once the internal disk has
  25 GB free and the NVMe 150 GB.
- **Bookkeeping.** Every 6 h it runs `bookkeep.sh --no-push`: ledgers, compression, tally, docs. It does **not**
  publish.
- **Inventory.** Every 24 h it rebuilds the SQLite inventory (below).
- **Zero watch.** It watches `run.log` and the M1's synced `m1/run.log` for ZERO lines. On one it appends to
  `~/Desktop/RAMSEY-ZERO-FOUND.txt` and posts a macOS notification. A runner that finds a zero stops by itself.
- **Awake.** It keeps `caffeinate -s` running, so there is no system sleep on AC power.
- **Logging.** A heartbeat goes to `supervisor.log` every 30 min, and a `=== DATE (UTC) ===` line goes to `run.log`
  at each UTC midnight.

**The inventory:** `$RAMSEY_SCRATCH/inventory/ramsey-families.sqlite`, built by
`scripts/build_inventory.py` (first build 12-14: 4.0 GB, 4,580,674 families).
- **Tables:** `families`, `runs`, `checks`, `trees`, `ledger_*`, `meta`.
- **Views:** `status_by_class`, `open_at`.
- **Example:** `sqlite3 FILE "SELECT * FROM status_by_class"`.

## M1 (`~/ramsey-sat/lexkit/`)

- **Coset search.** The solver finished `g282_s2_6_1_m94` on December 15 at 15:49 UTC with 16,585 closed
  leaves and 67 internal splits. The checker initially failed to load the Python module `heapq`. A separate
  check started at 16:35 UTC using the saved proofs, three workers and the original sample of 830 leaves
  (seed 3451831405). On December 16 at 05:30 UTC the partition and all 830 sampled proofs passed.
  The [archive check](../../long282/README.md) distinguishes the 16,585 leaf files from 67 split files.
  The verdict is in `cubes/tree14-g282_s2_6_1_m94.recheck/verdict.log`.
  The compressed certificates moved to the M4 NVMe on December 17. The tree's
  `nvme-certificates.tsv` lists their locations relative to the private `m1-archive/` directory.
- **Wave 3.** The five-lane `w3/m1trees.py` queue continued during verification. It saved
  `y336_168-112_f2_a239` and `y400_200-80_f2_a199` at their 24 CPU-hour budgets, then started
  `y480_160-120_f2_a401` on December 16 at 01:37 UTC. That tree and `y588_196-84_f2_a391`
  also reached their budgets and saved checkpoints. At 13:11 UTC the M1 started `y336_168-112_f2_a209`.
  At 17:03 UTC about 16 GiB remained free. Below 15 GiB the runner waits before starting a family.
  Preserve the active tree and saved checkpoints. Verify the archive copy of any completed work
  before reclaiming space.
- **Early parking, December 17.** On the M1, the depth-10 queue applies the M4 early parking
  rule after three CPU-hours. It preserves the 24 CPU-hour limit and exempts trees estimated
  within three CPU-hours of finishing from early parking. A B row marks a saved tree for
  later work. Use `--no-early-park` on restart for the original budget-only policy.
  The private rollout notes are in `results/cpu-solver-20261217/m1/early/REPORT.md`.
- **Parked trees, December 17.** Each offloaded tree keeps `nvme-splits.tsv` beside
  `nodes.json`. The M4's private `ramsey-scratch.noindex/m1-archive/` directory holds
  the compressed internal split records under `w3-splits-20261217/certs/`. Ordinary
  resume uses the child assignments in the checkpoint. Closed leaves stay readable on
  the M1. Restore and decompress the relevant parent files before experimenting with
  `--preload`. The M1 compressor recognizes receipts when a tree parks again.
- **The repair ladder** (3 `repair-m1` processes, Track L).
- **`diskguard.sh` (nohup).** Under 4 GiB free it stops every cube tree cleanly. It logs a heartbeat every 6 h to
  `diskguard.log`.

## Checking in

- `tail results/cube-tree/a3/supervisor.log`: a heartbeat every 30 min, with runners, solvers and free space.
- `python3 results/cube-tree/a3/report_since.py`: everything since the start, with dates. It covers closures, parks,
  zeros, failures, supervisor events, the M1's events and the tally.
- `ssh macbook-m1 tail ~/ramsey-sat/lexkit/diskguard.log`.

## After a reboot

Run this in Terminal:

    cd ~/IdeaProjects/ramsey/single-flip-check/results/cube-tree/a3 && nohup python3 -u supervise.py >> supervisor.out 2>&1 &

The M4 runners resume their trees automatically. On the M1 check the saved state and running processes first.
Resume the wave 3 runner and disk guard separately if needed. For the coset tree, inspect the recheck log and
certificate archive before restarting verification. A finished solve needs only its outstanding checks.

## Stopping

- `pkill -f supervise.py` stops the supervision. The runners keep going.
- To stop a tree, send `kill -TERM` to its `cube_tree.py` process. Its state is saved, and a runner resumes it.

## Review after the run

1. Run `python3 report_since.py`.
2. Run `sh results/cube-tree/a3/bookkeep.sh` (it publishes) from single-flip-check, and rebuild the inventory if it is
   more than a day old.
3. Write up the period: plan log, journal, note and the cube-tree README table.
4. Review the four rejected-only names separately. The [audit of the 999 completed names](../../inventory-audit-20261214/README.md)
   found 966 direct LRAT checks and 33 matches to certified inputs. The daily inventory counts by name.

## The NVMe hang (12-14 11:35Z) and the watchdog

**What happened.** At 11:35Z the external NVMe stopped answering reads and writes, though statfs still worked, so
free-space checks looked normal.
- Every tree blocked in `open()`, and the M4 sat idle for about 12.5 h. No progress was lost: tree state lives on the
  internal disk.
- A forced `diskutil unmount` timed out. The incident interrupted access to proof files.
- The 03:38Z freeze, which was blamed on launchd, may have been a first, shorter episode of the same hang.

**Since 12-15 00:10Z, `supervise.py` tests the NVMe every 2 minutes** with a real write and read (`.io-probe`, 20 s
limit).
- While the drive is hung, the `NVME-HUNG` flag pauses the runners and bookkeeping, and the heartbeat says "NVMe HUNG".
- When the drive answers again at the same path, the flag clears and the runners restart and resume their trees.

**To recover:**
1. Replug the NVMe, or power-cycle its enclosure. If the volume comes back at the same path, nothing else is needed.
2. If it remounts elsewhere, or the old mount stays stuck, reboot. Then run the
   restart line under "After a reboot".
