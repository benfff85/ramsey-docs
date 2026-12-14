# Unattended run from 2026-12-14 03:40Z (about 5 days, while Claude is unavailable)

the owner, 12-14: "set us up so we can run completely deterministically on the m1 and m4 for the next 5 days or so".

Both machines run on their own. Nothing here needs a person, and no step publishes, deletes or spends money.

## M4 (`results/cube-tree/a3/`)

**`supervise.py`** runs detached from the Claude session, as its own session with parent process 1. It survives
the session ending, but **not a reboot**: after one, start it again from Terminal (below).

It is deliberately **not** a launchd job. Processes launchd starts have no macOS privacy (TCC) permission to use
the external NVMe, and the certificates live there.
- On 12-14 a launchd version's trees all hung in `open()` for 75 minutes, with 0% CPU.
- The agent is kept as `~/Library/LaunchAgents/<launchd-label>.ramsey.a3-supervisor.plist.disabled`.
- To use it, grant python3 access to removable volumes (or Full Disk Access) first.

Every 2 minutes it does the following:
- **Runners.** It keeps the four lower-bound runners alive: `ytrees6.py --auto-resume --fallback-parked 12`, lanes
  4/4/4/6, `--nth 0..3`, logging to `ytrees6b{,1,2,3}.out`.
  - They work through the 282 queue (300 families at the start), cheapest first.
  - Each tree has a 12 CPU-h budget, with R1 early parking, one extension when nearly done, and R4.
  - A restarted runner resumes its tree (`runner-TAG.current`).
  - If the queue empties, each parked tree gets one deep pass of 12 CPU-h more.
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

**The inventory:** `/Volumes/crucial-p3-nvme/ramsey-scratch.noindex/inventory/ramsey-families.sqlite`, built by
`scripts/build_inventory.py` (first build 12-14: 4.0 GB, 4,580,674 families).
- **Tables:** `families`, `runs`, `checks`, `trees`, `ledger_*`, `meta`.
- **Views:** `status_by_class`, `open_at`.
- **Example:** `sqlite3 FILE "SELECT * FROM status_by_class"`.

## M1 (`~/ramsey-sat/lexkit/`)

- **The g282_s2_6_1_m94 tree.** It was 77% done on 12-13 at 23Z, with about 2.5 days left.
- **Then `after-g282.sh` (nohup).** It gzips g282's certificates and starts `w3/m1trees.py` on a239 plus 39 assigned
  wave-3 families at 282 (24 CPU-h budget, 5 lanes). m1trees starts no family below 15 GB free.
- **The repair ladder** (3 `repair-m1` processes, Track L).
- **`diskguard.sh` (nohup).** Under 4 GB free it stops every cube tree cleanly. It logs a heartbeat every 6 h to
  `diskguard.log`.

## Checking in

- `tail results/cube-tree/a3/supervisor.log`: a heartbeat every 30 min, with runners, solvers and free space.
- `python3 results/cube-tree/a3/report_since.py`: everything since the start, with dates. It covers closures, parks,
  zeros, failures, supervisor events, the M1's events and the tally.
- `ssh macbook-m1 tail ~/ramsey-sat/lexkit/diskguard.log`.

## After a reboot

Run this in Terminal:

    cd ~/IdeaProjects/ramsey/single-flip-check/results/cube-tree/a3 && nohup python3 -u supervise.py >> supervisor.out 2>&1 &

The runners resume their trees by themselves. On the M1, restart `after-g282.sh` or `m1trees.py`, and `diskguard.sh`,
with nohup.

## Stopping

- `pkill -f supervise.py` stops the supervision. The runners keep going.
- To stop a tree, send `kill -TERM` to its `cube_tree.py` process. Its state is saved, and a runner resumes it.

## On return (Claude)

1. Run `python3 report_since.py`.
2. Run `sh results/cube-tree/a3/bookkeep.sh` (it publishes) from single-flip-check, and rebuild the inventory if it is
   more than a day old.
3. Write up the period: plan log, journal, note and the cube-tree README table.
4. Audit two items the inventory flagged on 12-14:
   - 999 families completed with no CERTIFIED line found;
   - 4 families were REJECTED and never certified.
