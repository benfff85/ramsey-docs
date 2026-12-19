# gb10q: parked 282 trees on very cheap Vast GB10s (from 2026-12-18)

the owner, 12-18: queue work on GB10s "only when the super cheap ones are free"; limits **≤ $0.03/h all-in per box, 20 GB
disk, $3 total**; "more than one host is ok if multiple cheap ones are available". Checking stays home (the owner, same day:
"home use only for the checking"): boxes only solve; every closure is checked here.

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
- **12-19 03:15Z: kit switched to solver S + the retry rule** (production's switch, `../ptests-20261218/README.md`).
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
