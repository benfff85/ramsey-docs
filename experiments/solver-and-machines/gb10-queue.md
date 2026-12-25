# gb10q: parked 282 trees on very cheap Vast GB10s (from 2026-12-18)

> **Live page** · 2026-12-18 to 2026-12-22 · [The solver and the machines](README.md) · [Home](../../README.md)
>
> **In short:** The controller that rents GB10 machines at no more than $0.03 an hour each and $5 in total, for stalled trees and whole-family passes. Every result is checked at home.

The owner, 12-18: queue work on GB10s "only when the super cheap ones are free"; limits **≤ $0.03/h all-in per box, 20 GB
disk, $3 total** ($5 since 12-21); "more than one host is ok if multiple cheap ones are available". Checking stays home (the owner, same day:
"home use only for the checking"): boxes only solve; every closure is checked here.

## 12-22: short solves for boxes that come and go

- **What happened.** Two of three boxes left at 03:15Z. After that, four stays between 07:08Z and 11:56Z lasted 32, 48, 9 and 83 minutes. Several dozen launches were refused, although
  the machine was still listed. With 3,600 s solves, the three stays under an hour brought home almost nothing.
- **Change (12:30Z, the owner):** `zq.json` names run9 (300 s solves), and the M4 keeps the hour-long ones. A lost box now costs at most five minutes per lane.
- **Rule:** match the length of a solve to how long the machine is likely to stay.
- **Why so few boxes (12-22 evening).** Four machines fit the $0.03/h ceiling: m156024 and m156025 (South Korea), m151451 (Cyprus) and one in Ohio (m106582), which failed the
  speed test (0.28 per thread, against about 1.2). The two Korean ones refused 84 launches on 12-22 (7 on 12-21), although they were listed at $0.0013–0.003 and we bid $0.024: probably
  held by a higher bid. Two or more boxes ran for 0.8 h on 12-22 and 13.2 h on 12-21 (ET days).
- **Next price step:** about $0.04/h all-in would add m51319 and m151553 (both deverified, unmeasured). After those, the cheapest is about $0.19/h.
- **Decision (the owner, 12-22):** keep the ceiling, the bids and the $5 cap as they are.

## 12-21 04:28Z: a box on trees joins a pass that opens later

- **Why.** A box took its mode only at its gate. The two boxes rented at 01:23Z and 01:45Z found run5 empty and took
  parked trees; run6 (`zq.json` → run6 at ~03:25Z) then waited for the M4, still on run4. Their trees did little:
  3 parked at budget in 3 h, none closed, every estimate `inf`.
- **Change** (restarted pid 15347 at 04:28:22Z; backup `gb10q.py.bak-20261221-tz`). In phase `run`, if the pass in
  `zq.json` has at least `Z_LOW` (76) unclaimed families, gb10q touches STOP on the box (phase `tz`). It waits until
  vdrive has written DRIVE-DONE and no `vdrive.py` or `zdrive.py` runs (forced after 420 s), pulls, merges each tree
  as `stopped` (B row, first in line for the next box), releases queued trees, then starts `zdrive.py 19` and claims
  152. The 76 floor keeps a few released claims near a pass's end from interrupting trees. The pgrep patterns are
  written `[v]drive.py` so they never match the remote shell that runs them.
- **Tests:** `test_tz.py`, five stubbed cases: the switch, too few unclaimed families, a forced stop after 420 s,
  three failed starts, and the patterns.
- **Live:** 67047555 switched at 04:29:33Z and 67050171 at 04:30:58Z; 6 trees saved, 2 queued trees released, 304
  run6 families claimed.

## 12-20: whole-family passes first, and no trees the 3,600 s pass is about to decide (the owner ~20:30Z: "Yes")

- **Why.** Whole-family `sat` solves ([`../zerohunt-20261220/README.md`](../wave-3/whole-family-passes.md)) close families far more cheaply than trees.
  The 951 open families at 283–286 had no pass at all, while every parked 282 tree in this queue was also waiting
  for its own 3,600 s solve tonight (run4 on the M4, run3-m1 on the M1).
- **Trees:** `candidates()` skips a tree whose family is still waiting in run4 or run3-m1 (`zh_pending()`: in the
  list, no result yet). At 20:34Z that left 25 of 109 parked trees eligible and held back 162 families. Restarted
  pid 93456 (backup `gb10q.py.bak-20261220-zh`).
- **Whole-family mode** (restarted pid 93905 at 20:44:57Z; backup `gb10q.py.bak-20261220-zh2`, kit with
  `kit/zdrive.py`, backup `kit.tgz.bak-20261220-zh`): while `../zerohunt-20261220/zq.json` names a pass with
  families nobody has claimed or solved (now `run5`, 300 CPU-s), a box that passes the gate runs `zdrive.py 19`, not
  `vdrive.py`. gb10q claims families in `run5/claims/` (shared with the M4's `hunt5.py`), 152 at a time, topped up
  below 76 unfinished, and sends them as `zqueue/*.json`. Each pull (5 min) brings home `zres/` (one record per
  solve) and `zdone/` (certificates of UNSAT results, deleted on the box once home). Records go to
  `run5/results.jsonl` (flock; host "gb10 IID mMACHINE"), certificates to the NVMe `zerohunt-20261220/run5/`, and
  the checker thread runs `certify.py run5` (locked per directory). A zero → alarm (`run5/ZEROS.txt`, Desktop line,
  notification) + ALERT + halt; the box stops. A lost or stopped box's unfinished families are released. When the
  pass has nothing left for a box, it starts `vdrive.py` and takes trees for the rest of its life. `status.txt` gains
  a `zq` line and per-box hunt counts.
- **Tested** against a fake box on the Mac (`ZDRIVE_ROOT`; ssh and rsync redirected): claim, feed, solve (Paley
  zero, an UNSAT family, a timeout), pull, record, NVMe copy, certify (CERTIFIED), release, status, STOP →
  ZDRIVE-DONE.
- **Result on real GB10s (12-20 20:53Z – 12-21 ~00:00Z).** Box 67011804 (machine 156025, gate 20:53Z) and box
  67019983 (156024, 21:52Z) solved **949 of run5's 951 families** at 19 lanes: **13 refuted, all 13 CERTIFIED at
  home** (by 22:19Z), 0 zeros, 78.5 GB10 CPU-h. Each box switched itself to trees when the pass had nothing left
  (23:33Z, 23:39Z). The other 2 (y465_155-93-31_f4_a371 and _a61) were never claimed by a box, for a
  reason not yet looked into; `hunt5.py` on the M4 runs every unclaimed, unsolved family after run4.
- **Later boxes:** 67019983 outbid 00:31Z and 67011804 at 01:09Z (both crash-merged, then destroyed). 67047555
  (156024, gate 01:27Z) and 67050171 (156025, 01:49Z) run parked trees. Spend at 02:02Z: $1.272 (credit drop
  $1.245), committed $2.68 of $3.00.

## How it works

`gb10q.py` runs detached on the M4 (`nohup`, not launchd: TCC blocks the NVMe). Each 30 s tick:

- **Market (every 5 min).** `vastai search offers 'gpu_name=GB10 rentable=true cpu_arch=arm64' --type bid`. All-in =
  bid + 20 GB × storage $/GB-month ÷ 730 + 0.8 GB/h × upload $/GB + 0.05 GB/h × download $/GB. The bid is the most the
  $0.03 ceiling allows after disk and transfer (to hold the box longest), and must be ≥ 1.25 × `min_bid`. Needs ≥ 18
  effective cores, ≥ 60 GB RAM, reliability ≥ 0.90, one whole GB10. Up to 4 boxes.
- **Spend.** spent = max(Σ box life × its rate, fall in account credit since start). A box is rented only if spent +
  every live box's cost to its TTL + the new box's 24 h ≤ $3, so the cap holds even if the M4 dies (each box destroys
  itself at its TTL). At spent ≥ $2.90 every box stops cleanly and nothing new is rented.
- **Safety nets.** Label `claude-gb10q-m<machine>-ttl<epoch>` (vast-guard destroys stopped/outbid boxes and anything
  past its TTL), self-destruct in `--onstart-cmd`, `--cancel-unavail`.
- **Per box.** boot → upload `kit.tgz` → `setup.sh` (native build of perm_sat_up-20261217A's pinned source) → 60-s
  speed gate (`sat_probe`: bad 0, per_thread ≥ 0.55) → `vdrive.py` (3 trees × 6 lanes, the M4 runner's arguments: cap
  30, k0 10, split 2, max-depth 40, max-nodes 65536, empty prior) → pull every 5 min → merge home → 5% sample check.
- **Pull.** rsync of everything but certificates to the NVMe staging dir; then the certificates of newly closed leaves
  (`--files-from`, `--remove-source-files`: closed means the solver finished writing it); then split cases'
  certificates are deleted on the box (read once there to choose the split; the home check reads leaves only).
- **Trees.** Parked (`B`) `a3/ytree10x*-*` trees, finite estimates first, then fewest pending (the M4 deep-pass
  order); one GB10 pass each (+16 CPU-h), except trees stopped by us or lost with a box, which go first to the next
  box. Each is locked with the M4 runners' own `TREE.deeplock` (content `gb10q IID`) while out.
- **Outcomes** (rows in ytrees.tsv carry `[gb10q]`):
  - closed → `V` row, then a 5% sample check here (seed 20261218, 2 jobs, `TREE.sample05.log`; temp files on the
    NVMe); the lock is released after the check;
  - TREE OPEN → code 2 row (the reopener takes it);
  - budget spent → `B` row; stopped by us or box lost → `B` row from the last pull's staged state (closed cases whose
    certificate had not come home are set back to pending);
  - ZERO → `ALERT`, not merged, no new rentals; a failed sample check → `ALERT`.

Files here: `gb10q.py`, `make_kit.py` (builds `kit.tgz` + `kit-manifest.txt`; asserts the solver source md5),
`kit/setup.sh`, `kit/vdrive.py`, `test_merge.sh` (+ `.out`), `state.json`, `gb10q.log`, `status.txt`, `probes.tsv`,
`ALERT`. **Stop everything cleanly: `touch STOP`** (trees save state, final pull, merges, destroy, exit).
Staging: `$RAMSEY_SCRATCH/gb10q-20261218/<instance>/rt`.

## Tests before the first rental (12-19 00:0xZ, `test_merge.sh`, scratch tree on the NVMe)

- y105 probe family: 20 s "at home" (69 leaves), parked; resumed in a fake staging dir to the end (1,036 leaves);
  `merge(..., "closed")`; **full home check: FAMILY CERTIFIED BY TREE, 1,036 leaves** (certificates from both roots).
- One staged certificate removed: a `closed` merge is refused; a `crashed` merge sets that case back to pending.
- Lock taken, refused a second time, released.
- The three "999" lines at the top of `gb10q.log` are this test.

## First box (instance 66698140, machine 156024, South Korea), from 12-19 00:11Z

- Rented 00:11:06Z at bid $0.0241/h (min_bid $0.0013), all-in $0.0299/h, TTL 12-20 00:11Z; running 00:12:40Z.
- Setup 00:14:30Z: aarch64, binary md5 1d6c54b9…, quota 19.2 cores.
- **Gate 00:15:37Z: per_thread 1.223, 23.2 M4-eq on 19 lanes, bad 0, same_clauses 1.0** (identical search to the M4
  reference). Faster than 12-17's 15.6 because the production solver A is faster than the probe's reference build.
- Trees: y660_220-60_f2_a109, y1680_140-80-60_f2_a209, y336_168-112_f2_a125, y660_220-60_f2_a89 (queued).
- First certificate pull with removal 00:22Z: 301 certificates home (104 MB), box certs 235 → 94 MB.

## Log of events

- 12-19 01:12Z box 66698140 outbid after 58 min (guard log: actual exited, bid); 3 trees crash-merged from the 01:07
  pull, 0 cases reset; the queued 4th never started.
- 01:19Z box 66707172 on machine 156025 (the second Korea GB10; two earlier creates got 410 "no longer available");
  gate 23.3 M4-eq; outbid 01:32Z after ~10 min. Its 01:29 pull failed: rsync exit 24 ("file has vanished":
  nodes.json.tmp) was treated as an error, so the crash merge used the 01:24 state. **Fixed 02:02Z:** the pull skips
  `*.tmp` and accepts exit 24 (controller restarted between ticks, pid 45350).
- 01:35Z box 66708762 back on machine 156024 (gate 23.5 M4-eq).
- **First closure: y1680_140-80-60_f2_a209**, parked on the M4 at 10.6 CPU-h ("7.8 h left"); closed on the GB10 at
  16.1 CPU-h in all, merged 01:45Z; **5% sample check passed 02:01Z (218 of 4,345 leaves)**.
- Spend at 02:01Z: $0.051 for ~2 box-hours.
- Closures 2–4, all 5% sample checks passed at home: **y660_220-60_f2_a109** (merged 02:15Z, check 02:33Z, 334 of
  6,661 leaves), **y336_168-112_f2_a125** (02:16Z / 02:51Z, 319 of 6,364), **y224_224-28-28_f2_a97** (03:07Z /
  03:17Z, 168 of 3,358). Machine 156025 kept answering 410 "no longer available" at $0.0013 min_bid (00:16, 00:47,
  02:28Z); the 30-min cooldown retries it at no cost.
- Spend at 03:17Z: $0.089 (credit drop $0.085), committed $0.76 of $3.00. About 2 cents per closure.
- **12-19 03:15Z: kit switched to solver S + the retry rule** (production's switch, [`../ptests-20261218/README.md`](../wave-3/parked-tree-tests.md)).
  `make_kit.py` now pins `../ptests-20261218/p3/solver/` (main.rs f7fad1c2…, Cargo.lock ed7a3269…) and asserts the Mac
  build equals `bin/perm_sat_up-20261218S`; `kit/vdrive.py` passes `--split-at-cpu 30 --retry-seeds 1`. Backups:
  `make_kit.py.bak-20261219-A`, `kit/vdrive.py.bak-20261219-A`, `kit.tgz.bak-20261219-A`. New boxes build S.
- **12-19 03:24–03:27Z: the running box (66708762) switched in place, invisible to the controller.**
  - Built S on the box beside A (`/root/rt/s-build`, nice 10, 2 min 01 s; aarch64 md5 f9634f61e1f9679de3245a6e04db84e7).
  - Smoke test on the 4 cheapest reference cubes: S unseeded = A = the M4 reference exactly (clauses and checks, e.g.
    4,982 / 33,769); S with PERM_UP_SEED=1 complete on all 4 by a different path (e.g. 7,652 clauses).
  - `s-build/switch.sh`: symlink `perm_sat_up` → `perm-sat-up-S` (A kept as `perm_sat_up.A`, old drive as
    `vdrive.py.A`), new `vdrive.py`, SIGKILL the old drive, SIGTERM the 3 trees (state saved in 4 s), move their jobs
    from `queue/started/` back to `queue/`, start the new drive. Same budgets; the trees resumed at 19.7, 16.7 and
    11.1 CPU-h with `--split-at-cpu 30 --retry-seeds 1`, 9 retries in the first 90 s.
  - Rollback on the box: point the symlink back at `perm-sat-up`, restore `vdrive.py.A`, repeat the same steps.
- **Closure 5: y660_220-60_f2_a529**, ended 03:31Z (4 min after the in-place switch; it was nearly done at 16.7
  CPU-h, so this says nothing about the retry rule), merged 03:36Z, **5% sample check passed 03:46Z** (269 of 5,365).
- 03:36–10:12Z: boxes 66708762 (stopped 07:16Z), 66751219 (07:54–08:24Z) and 66764930 (09:56–10:12Z) on the two
  Korea GB10s; closures 6–13 merged (y800_a399, y600_a251, y600_a451, y224_224-56_a127, y420_a181, y240_a191,
  y1680_a41, y480_a49). Since 10:12Z both machines answer 410 "no longer available"; the controller retries.
- **12-19 06:17Z and 08:50Z: two 5% sample checks FAILED** (y224_224-56_f2_a127 leaf 3386 "a clause must name 8
  distinct vertices", y480_160-120_f2_a49 leaf 3680 "no end line"). See "Stale certificates" below.
- Spend at 11:40Z: $0.231 (credit drop $0.226) for 13 closures and 2 parked advances.

## Stale certificates (found and fixed 12-19 11:40–11:56Z)

- **Cause.** When the M4 parks a tree (SIGTERM), each case it was solving leaves a half-written certificate on the
  NVMe. `pull()` and `merge()` treated any home certificate as "closed before, home has it", so when the box re-solved
  such a case, its complete certificate was never fetched (and the box's copy died with the box). The home tree then
  had a closed leaf with a truncated certificate.
- **Size.** Audit of every closed leaf of the 18 merged trees: 59 of 89,328, 1–7 per tree, every one dated to that
  tree's M4 park. 11 of the 13 closed trees had passed their 5% sample only because the sample missed them. No wrong
  answer: each such leaf was solved (complete-within-hint) on the box; only its certificate was lost.
- **Fix (controller restarted 11:51Z, pid 86592; backup `gb10q.py.bak-20261219-certfix`).** `home_cert_ok()` counts a
  home certificate only if its last line is `end complete` (plain or .gz, cached by path/mtime/size); both the pull's
  "want" list and the merge's "missing" list use it. Tested against all 89,328 closed leaves: it flags exactly the 59.
- **Repair.** `repair_stale_certs.py` (run once 11:52Z, gb10q stopped, no tree running) moved the 59 aside as
  `*.stale-20261219`, set them back to pending (`lost_cert_cpu` keeps the box's CPU, not counted), backed up each
  `nodes.json` as `.bak-20261219-certrepair`, and noted it in each tree log. `repair_run.py` (from 11:53Z, 2 lanes, C3
  at 4 jobs meanwhile, back to 6 at the end) re-solves the 13 closed trees' leaves with the production solver and rule,
  lets each tree end with its normal 5% check (gunzipping that sample first where certificates are compressed), writes
  a `[12-19 cert repair]` row, and finally checks every re-solved leaf on its own (`repair_check.log`). Progress:
  `repair_run.log`. The 5 parked trees (y660_a89, y372_a61, y168_a55, y248_a185, y840_a419) re-solve theirs when next
  resumed, at home or on a box.
- **Outcome (15:37Z): repaired, nothing wrong.** All 13 closed trees re-solved their stale leaves at home (3.4 h of
  tree runs, 2 lanes) and each re-passed its 5% sample check; then all 41 re-solved leaves (with the closed
  descendants of those that split) were checked one by one: **41 of 41 CERTIFIED WITHIN UNITS**. Two hiccups, both the
  6-hourly bookkeep's `compress_sampled.py` gzipping a tree's certificates once no process named it: y420_a181's check
  ran on half-compressed files (rc 1; rerun by `repair_followup.py`, passed 15:36Z), and 6 of a127's leaves read as
  'no output' in the one-by-one check (rechecked from decompressed copies by `repair_recheck.py`: 6 of 6). Of the 5
  parked trees, y168_a55 and y248_a185 have since closed on the GB10s with every certificate complete; y660_a89,
  y372_a61 and y840_a419 re-solve theirs when resumed.
- **Why the 12-11 trial was not affected:** its `merge_tree.sh` copied the whole staged certificate set, and its twelve
  closures all went on to FAMILY CERTIFIED.
- **12-19 ~14:00Z, the owner: keep gb10q as it is** ($0.03/h all-in per box, GB10 only, $3 total) and wait for the
  very cheap GB10s to come back. Considered and declined for now: the Cyprus (m151553) and Texas (m51319) GB10s at
  ~$0.07/h all-in (their upload is $0.039/GB), x86 boxes (best measured: a 9900X at $0.0072 per M4-eq-hour, ~5x the
  Korea GB10s), and probes of an EPYC 7B13 and a Ryzen 5 5600X.
- **12-19 ~15:20Z, cost and value read (the owner: "roughly one full M4 Max is what I expected").** Invoices: $0.024/h
  compute + $0.006/h disk + $0 upload = $0.030/h all-in, as planned; $0.32 over 11.1 box-hours and 7 rentals, ~2¢ per
  closure. Use: ~175 of ~213 possible lane-hours (~80%); the loss is short early rentals paying ~5 min of setup each.
  **Read the gate's "23 M4-eq" with care:** it is against the 12-08 reference times (solver 20261207D), so it credits
  the box with the newer solver's own speed-up. Like for like, the 12-16/17 benchmarks measured 15.6–16.2, so a box is
  worth about **one M4 Max** (~$0.002 per M4-eq-hour, 3–4x cheaper than the best x86 offer).

- **Cap $3 → $5 (the owner 12-21 ~12:15Z: "Raise the cap $2, use both GB10s for the 3600 pass only if you can get them
  cheap").**
  - The ceiling is unchanged at $0.03/h all-in per box.
  - `zq.json` now names run7 (3,600 CPU-s at 283–286).
  - `CAP = 5.00` is in gb10q.py (backup `gb10q.py.bak-20261221-cap5`). The running controller (pid 15347) keeps $3
    until `restart-20261221-cap5.sh` restarts it.
  - That script waits for the run6 certify.py child (pid 29530) and any other check child to finish first, so no
    proof check loses its output pipe. It logs to `restart-20261221-cap5.log`.

## 12-21 20:46Z: renting for run7 more eagerly, same limits

The owner: "Let's let run7 finish, if any GB10 become available within our .03 budget throw them at it as well." The $0.03/h
all-in ceiling, the $5 cap and home-only checks are unchanged. Controller pid 67695; backups
`gb10q.py.bak-20261221-retry` and `gb10q.py.bak-20261221-passprice`.

- **Retry after a refused create: 30 min → 4 min,** so every 5-min market check tries again. A listed machine is often
  still held by a higher bid (410), and a refused create costs nothing.
- **Upload is priced by the work.** The estimate was 0.8 GB/h for everything, which is right for tree certificates. A
  whole-family pass uploads 0.002–0.013 GB/h (run5–run7), so passes are now priced at 0.05.
  - The usual machines are priced as before (trees first). A machine that fits only at the pass price is **pass-only**:
    it stops when the pass runs out and never moves to trees.
  - In 111 half-hourly market snapshots, m151451 and m151362 (min bid $0.0133) fit this way in 8, against 4 for m156025
    under the old rule.
- **Tests:** `test_price.py` (7) and `test_tz.py` (5).

## 12-25: smaller families (the owner: "Switch them as long as it doesn't lose more than 5 min of work or so if they go away")
- **Work:** boxes now take trees from `results/orbit-restriction-20261223` first (`treedrive.py --list`), and parked 282 trees only when none is free. They are named `t-NAME`.
- **One owner per tree:** `trees/t-NAME.deeplock`, taken by the M4's driver ("m4") or by this controller ("gb10q INSTANCE").
- **Loss if a box goes:** state and certificates come home every 180 s (was 300). With the save every 30 s and an 18-20 s copy, the worst case is about 5 minutes.
- **Trust:** a finished tree is merged, then `treedrive.py --finish NAME 3` runs the same end-of-run check as a tree solved here, and only that writes `trees.tsv`. A bad proof holds the
  queue. A reported colouring is recounted here (`--witness`). A tree that ends open or in error is set aside in `claims.tsv`.
- **Old boxes:** a box with an older `vdrive.py` (`b['vd'] != VD`) stops its trees cleanly and is swapped in place (phase `swap`, under 2 minutes).
- **Cap:** $9.00 in total (the owner, 12-25), price ceiling unchanged.
- **Tests:** `test_orbit.py` (5). Backups: `gb10q.py.bak-20261225-cap9`, `.bak-20261225-orbit`.
