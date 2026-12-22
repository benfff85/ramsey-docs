# C3 main batch: full certification of the 81 remaining sampled 282 bases (started 2026-12-18 17:43Z)

> **Finished** · 2026-12-18 to 2026-12-20 · [Wave 3: the main search at 282–286](README.md) · [Home](../../README.md)
>
> **In short:** Full tree certification of the 81 remaining sampled 282 bases, all done 2026-12-20 02:51Z: 81 of 81 certified, 0 failures, checked on home machines only (M4 and M1), not Vast.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

**Decision (the owner, 12-18 ~17:40Z):** "do all 81". This follows the 10-base pilot (`../c3-pilot-20261218/`), which
passed all 10. There, checking cost 0.42× the solve CPU (range 0.23–0.63).
- **Home only (the owner, ~18:10Z):** "Skip vast in that case, we can do the checks ourselves"; "Home use only for the
  checking". The check is the trust step, and its multi-GB LRAT proofs cannot be re-verified cheaply, so a Vast verdict
  would rest on a stranger's machine.
- **Disks (the owner):** the M1's SSD is expendable; protect the M4's internal SSD. M4 decompression and proofs go to the NVMe.
- **The M1 takes the easy ones first**, then helps from the far end of the M4's queue.

## Split

| Queue | Bases | Solve CPU-h | Est. check CPU-h (0.42×) | Where |
|---|---:|---:|---:|---|
| `queue-m1.tsv` | 40 (cheapest) | 101.7 | 43 | M1, 6 jobs, nice 10, from 17:46Z |
| `queue-m4.tsv` | 41 | 732.2 | 309 | M4, cheapest first; 2 jobs at first, more as the P-tests end (`m4_lanes.py`) |
| `queue-m1b.tsv` | = queue-m4 reversed | | | M1, after its 40 (`chain_m1b.sh`), dearest first |

The two machines meet in the middle of `queue-m4.tsv`. A base is checked once: whoever starts it first takes an
exclusive claim in `claims/` (the M4's runner skips claimed bases; `feed_m1.py` claims on the M1's behalf).

## Files

- **`make_queues.py`:** builds the queues from the pilot's `bases.tsv`.
  - Seven Vast-era bases were sample-checked in a separate `X.sample05.log`. For these, the tree directory, the
    certificates and the main log are at `X`.
  - The verdict goes to `X.log`, which `ledger_cubes.py` reads for a full verdict.
- **`run_c3main.py`:** the pilot's runner, generalised; the docstring has the details.
  - On a pass it appends the verdict to the tree's main log and deletes the decompressed copy.
  - On a failure it stops and keeps the copy.
- **`sync_m1.sh`:** copies the M1 queue's gzipped certificates to `~/ramsey-sat/c3-20261218/certs/` in queue order.
  - It marks each copied tree with `TREE.done`.
  - Fixed 17:47Z: `ssh` was swallowing the loop's stdin, so only the first tree was copied (now `ssh -n`, `< /dev/null`).
- **`collect_m1.py --loop 600`:** runs on the M4.
  - It pulls the M1's results and full outputs into `m1/`, and confirms each output's last line is the verdict.
  - It then appends the verdict to the tree's main log on the M4, once.
- **`feed_m1.py` (loop, on the M4):** keeps the M1 one base ahead on `queue-m1b.tsv`. It claims the next unclaimed
  base, copies its family file, `nodes.json`, `hint/`, sample log and gzipped certificates to the M1, and marks it
  `TREE.done` there. A base the M4 already has is marked `TREE.skip` on the M1.
- **`chain_m1b.sh` (on the M1):** waits for the queue-m1 runner to exit; if its log ends "queue finished" it runs
  `queue-m1b.tsv`, otherwise it does not start (a failed check stops the chain).
- **`m4_lanes.py`:** restarted the M4 runner once on the claims-aware code (17:43Z start), then sets `jobs-HOST`
  to 2, +2 when the retry tree test exits, +2 when P2 exits (the M4 total stays at 20). The runner reads it per base.
- **Results:** `results-<m4-host>.tsv` (M4) and `m1/results-<m1-host>.tsv`.
- **Logs:** `runner-m4.log`, `m1/runner-m1.log`, `sync_m1.log`, `collect_m1.log`, `feed_m1.log`, `m4_lanes.log`.

## The M1's kit (`~/ramsey-sat/c3-20261218/`)

It holds:
- the M4's own copies of `cube_tree.py` and `perm_families.py`, which differ from the M1's live lexkit;
- `check_perm_cert_cube.py`, `lexleader.py` and `tools/drat-trim/lrat-check`, all identical by md5;
- CaDiCaL 3.1.1 on both machines;
- for the 40 bases: the family files, each tree's `nodes.json` and `hint/`, and the sample logs.

The M1's tree runner (`m1trees.py`, costly 282 block) was stopped at 17:44Z.
- The current tree, y336_168-112_f2_a169, saved its state (exit 5, "rerun to resume").
- Its `m1trees.tsv` row still reads `started`, so a restart resumes it.
- That runner had parked 16 of 16 trees since 12-10 without closing one.

## Measured so far

- **M1 speed:** its first base (y560_140-80-40-20_f2_a519, 1,150 leaves) took 2,470 M1 CPU-s in 470 s wall. That is
  5.3 cores busy, or about 3.7 M4-pilot CPU-s per second: roughly 3× the M4's two C3 lanes (1.16).
- **M1 SSD writes:** about 20 MB/s (72 GB/h) while checking, against 11 MB/s of reads (ioreg, 12-18 18:00Z).
  - The cause is CaDiCaL's text LRAT proofs in the system temp directory.
  - The 40 bases should write about 0.8–0.9 TB to the M1's 256 GB internal SSD.
- **Vast:** not used (the owner: home only, above).
- **Progress at 12-19 03:16Z:** 47 of 81 FAMILY CERTIFIED BY TREE (M1 38, M4 9), 0 failures.
  - M1: 93.5 solve-h checked in 9.3 h, **10.05 solve-s per wall-s** (5.5 cores busy checking), check/solve 0.55. 2 queue-m1 bases left, then
    queue-m1b (chain armed).
  - M4: 49.2 solve-h in 9.4 h, 5.23 solve-s per wall-s on 4 jobs, check/solve 0.39. 32 bases left, 683 solve-h:
    the dear end of the batch (the cheapest 49 bases held only ~150 of the 834 solve-h).
  - Estimate (12-19 ~03:00Z): all 81 around 12-20 19:00Z ± 6 h, with P2 ending and the M1 joining the M4's queue.
- **Check/solve differs by machine** (M1 0.55, M4 0.39): the M1's checks run on a slower core, while the solve CPU in
  the ratio is the M4's.

## M1: suggestd reaper (12-18 23:10Z, the owner's idea)

macOS `suggestd` spins 60–100% of one M1 core. Killed at 22:59:46Z, launchd respawned it about 4 min later and it
spun again at once. `~/ramsey-sat/c3-20261218/suggestd_reaper.sh` (on the M1) kills it every 15 s, so it lives at most
~15 s per ~4 min cycle (about 6% of a core instead of ~100%). Log `suggestd_reaper.log`, pid `suggestd_reaper.pid`;
stop with `kill $(cat …/suggestd_reaper.pid)`. Detached `nohup`, so it does not survive a reboot.
- **Effect, measured 12-19 03:20Z: small, about +2%.** Check CPU delivered per wall-s (cores busy checking) was 5.51
  over the 24 bases before 23:10Z and 5.61 over the 14 after. Solve-s per wall-s rose more (8.88 → 11.58), but that is
  base mix: the later bases cost less to check per solve-s (check/solve 0.62 → 0.48). With 6 jobs on 8 cores, suggestd
  mostly ate idle capacity. (An earlier status called it ~14% faster; that was the mix, not the reaper.)

## Progress and the M1's disk stop (12-19 ~12:00Z)

- **57 of 81 FAMILY CERTIFIED** (M4 17, M1 40), 0 failures. 24 left, ~545 solve CPU-h; the 9 largest are 25–76
  CPU-h each (all at the M1's end of the queue).
- **The M1 sat idle 04:58–11:56Z (about 7 h).** chain_m1b started queue-m1b at 03:56Z on its first base,
  y440_220-40-20_f2_a199 (14,734 leaves, 76 solve CPU-h, the largest of the 81). At 04:58Z the runner's guard found
  under 15 GB free (the 9.7 GB decompressed copy plus six checkers' temporary files) and terminated the check, as
  designed; nothing alerted on the stop. **Restarted 11:56Z** by hand on the M1, same queue and options except
  `--jobs 4 --min-free-gb 8` (27 GB free at start; four checkers' temporaries should peak near 9 GB). The dead
  runner's claim was taken over cleanly. Raise `jobs-<m1-host>` on the M1 (read per base) if the disk holds.
- The M4 runs C3 at 4 jobs while `../gb10q-20261218/repair_run.py` uses 2 lanes (from 11:53Z, several hours); it sets
  `jobs-<m4-host>` back to 6 when done.
- **12-19 12:59Z: the M1 stopped again on the same base**, now at the 8 GB floor with 4 jobs. Not a leak (swap 0.5 GB,
  no snapshots, temp dir empty afterwards): the base's checkers briefly needed ~45 GB of temporary proofs. The cause is
  leaf weight: the 7 largest remaining bases (34–76 solve CPU-h: y420_a41, y240_240-20-20_a151, y434_a125,
  y220_a89, y840_a769, y240_240-40_a49, y440_a199) each have 335–745 leaves that took 25–32 s to solve, whose LRAT
  proofs run to many GB; the other 15 have at most 4 such leaves (max leaf 19–28 s), like the 40 the M1 already did.
- **13:50Z, new split.** The M1 takes only the 15 light bases, largest first: `queue-m1c.tsv` (made from queue-m4 minus
  everything done, cpu_h ≤ 21, descending), runner `--jobs 6 --min-free-gb 8`; `feed_m1.py` now takes the queue as an
  argument (`feed_m1.py queue-m1c.tsv`; backup `feed_m1.py.bak-20261219-m1c`). The M4 keeps going up queue-m4 from the
  cheap end, meets the M1 in the middle, then does the 7 heavy bases with its temporaries on the NVMe. The M1's claim
  on y440_a199 was released (`m1/released.txt`; the old `m1/fed.txt` kept as `.bak-20261219-m1c`) and its copies of
  that base deleted on the M1 (the originals are on the NVMe). Expected: the light set in ~9 h on both machines, then
  ~400 solve-h of heavy bases on the M4 alone (~30–35 h). Later option: the M1 on heavy bases at 2 jobs.
- **12-19 15:40Z, feeder look-ahead fixed.** `feed_m1.py` fed the next base only once the previous one was reported
  done (`>= 1` counted the running base), so the M1 idled ~11 min between bases (collect latency + 5-min feeder sleep
  + ~2 min copy; seen 15:24–15:35Z after y440_a89). Now `>= 2`: the running base plus one queued, so the runner finds
  the next `.done` waiting. Backup `feed_m1.py.bak-20261219-ahead`. y440_a89 FAMILY CERTIFIED on the M1 15:24Z.
- **12-19 19:30Z, the owner: production paused so C3 gets the whole M4** ("focus on this and knock it out"; step 12 → 14 → 16).
  `results/cube-tree/a3/PAUSE-PRODUCTION` stops `supervise.py` restarting the four ytrees6 runners and the reopener
  (supervise.py edited and restarted; backup `.bak-20261219-pause`); the five running trees got SIGTERM and saved
  their state (auto-resume picks them up). **To resume production: `rm results/cube-tree/a3/PAUSE-PRODUCTION`**
  (within 2 min). A second M4 runner (same command, claims keep them apart) took y1680_a419 at 19:31Z, so the M4 runs
  two bases at 6 jobs each = 12; `jobs-<m4-host>` 7 from 19:37Z (14 from each runner's next base), 8 next if memory
  stays fine (at 12: 88% free, swap 0, checkers 0.6 GB RSS, cadical ~1,050% CPU). `runner-<m4-host>.pid` now names
  only the second runner; `health_check.py` counts runners by command line instead. Expected: all 81 around
  12-20 10:00–12:00Z, against ~12-22 with production running (C3 had ~3.7 of the M4's 16 cores).
- **12-19 22:40Z: 76 of 81 FAMILY CERTIFIED** (M4 30, M1 46), 0 failures. Jobs 8 per runner (16) since ~20:25Z;
  heavy bases on the M4 at 8 jobs check at ~0.20 x solve CPU (y240_240-20-20_a151, 45 solve-h: 79 min). The M1's
  light queue finished 22:25Z (y336_a113 last); it is idle, because the 3 remaining heavy bases would take it ~11 h at a
  disk-safe 3 jobs against ~5 h on the M4. Running: y434_a125 (M4, from 22:00Z) and y220_a89 (from 22:26Z). Left:
  y840_a769, y240_240-40_a49, y440_a199. Tail plan: when only y440_a199 is unclaimed (expected ~00:20Z), set
  `jobs-<m4-host>` to 16 so the last base runs 16 jobs. Otherwise the M4 idles at 8 jobs for its last ~1 h. Estimate: all 81
  by ~03:00–03:30Z 12-20.
- **12-20 02:51Z: DONE. 81 of 81 FAMILY CERTIFIED BY TREE, 0 failures.** M4 35 bases (160,988 leaves, 637 solve CPU-h,
  162 check CPU-h, 0.25 × solve), M1 46 (90,634 leaves, 197 solve CPU-h, 105 check CPU-h, 0.53 ×). Last: y440_a199 at
  16 jobs (`tail_jobs.py` raised the jobs file once it was the only base left; 77 min) and y240_240-40_a49 at 8 jobs.
  `resume_after_c3.py` waited for the runners to exit, counted 81 certified and 0 failed rows, then renamed
  `cube-tree/a3/PAUSE-PRODUCTION` to `.done-20261220`; production resumed 02:52Z. `jobs-<m4-host>` left at 16 (no
  runner reads it now). Both runner logs end "queue finished".
