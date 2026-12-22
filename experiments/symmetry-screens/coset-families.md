# Coset actions: transitive groups with a point stabiliser of order 2–7 (2026-11-11, plan Track 3b)

> **Finished** · 2026-11-11 to 2026-12-06 · [Symmetry screens (October to December 2026)](README.md) · [Home](../../README.md)
>
> **In short:** Coset-action families at degrees 282-300 run through exact SAT: 2,841 of 4,304 small families certified, zero zeros. Later degree-288 and sub-family runs certify hundreds of thousands more, all zero zeros.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

**Result: no zeros.** Of the 4,304 families with at most 100 parts, 2,841 are complete and CERTIFIED: 1,920 of the 1,962 with at most 60 parts and 921 of the 2,342 with 61–100. The other 1,463 timed out.

## Families

`scripts/gap_coset_families.g`: for each degree n = 282…300 except 288, each s = 2…7 with n·s ≤ 2000, each group G
of order n·s (SmallGroups) and each class of core-free subgroups H of order s, the action of G on the n cosets of
H. The symmetry section holds generators of the stabiliser of H in Aut(G).

- 4,984 families in all (`v1-nosyms/`, the first export, any part count, no symmetries).
- 4,304 have at most 100 parts: `gN_sS.txt` with symmetries, `gN_sS.txt.info` listing every class. `export.sh`.
- At degree 282 every family has at least 71 parts; with s = 2 at least 79 at every degree.
- Order 288 is not exported: 225,178 groups of order 576 to 1,728.

## Runs

| file | families | solver, limit | complete and CERTIFIED | timeouts | zeros |
|---|---|---|---|---|---|
| `cand-m2-60.jsonl` | 1,962 (at most 60 parts) | `perm_sat_multi` K = 4, 60 s | 1,688 | 274 | 0 |
| `up-m2-60-timeouts.jsonl` | those 274 | `perm_sat_up`, 300 s | 232 | 42 | 0 |
| `up-m61-100-interrupted-20261112.jsonl` | 580 of the 2,342 with 61–100 parts | `perm_sat_up`, 60 s | (timeouts only) | 580 | 0 |
| `up-m61-100-resume.jsonl` | the other 1,762 (`cand-m61-100-resume.txt`) | `perm_sat_up`, 60 s | 921 | 841 | 0 |

- The 42 that remain have 47–60 parts, on 283–300 points.
- The 61–100 run was cut off by the M4's restart on 2026-11-11 22:33Z. Its 580 recorded timeouts are kept as they
  were; its 313 completes had no certificate yet, so they were rerun in the resume (`run-up2.sh`, finished
  2026-11-12 10:57Z). Together: 921 CERTIFIED, 1,421 timeouts, 0 zeros.
- Runners: `run-m2-60.sh`, then `run-up.sh` (both passes with `perm_sat_up`); watcher
  `.tmp/watchers/wait-coset-up.sh`.

## Rerun at 900 s (queued 2026-11-19)

- `rerun900/bNNNN.txt`: all 1,463 timeouts above (42 at 300 s, 1,421 at 60 s), 59 batches of 25, by part count
  (47 to 100). `run-batches.sh` claims a batch and runs it through `run-sat.sh` with `perm_sat_up-20261112h`
  (md5 0915ac7e…) at 900 s, 2 jobs; certificates checked as before, timeout certificates reaped.
- `fill-lanes.sh` starts one such lane, with its reaper, whenever fewer than 8 two-job lanes are running on the M4
  (cube-bulk instances, the refine queue, coset lanes), so it takes over cores as the Cayley case-split run frees
  them. Logs `run-rerun900-laneN.log`. Smoke test (one family, 20 s, scratch dir): runs, timeout, as at 300 s.

## Symmetric sub-families of the timeouts (2026-11-20)

- `symsub/subs.txt`: `scripts/sym_subfamilies.py` on the 1,463 timeouts (`symsub/parents.txt`): **9,405
  sub-families** from 1,458 parents (5 skipped, group above 50,000), parts 1–90, mostly 20–70. A sub-family's
  colourings are the parent's colourings fixed by one extra symmetry of prime order. This is how the Cayley
  sub-family pass found Paley inside a 70-part parent that four passes had timed out on.
- 95 batches of 100 by part count, 120 s. The M4 takes b0000–b0059 (`fill-lanes2.sh`, then `fill-lanes3.sh`), the
  M1 b0060–b0094 (`~/ramsey-sat/results/coset-families/symsub-m1/`, `fill-m1.sh`; reserved here by claims).
- The M1's first lane failed in every batch: its `scripts/perm_families.py` was older and could not parse coset
  names (`g…`). Replaced by the M4's (12 tests pass there; old copy kept as `.bak-20261120`); batches reset, the
  failed logs kept in `failed-20261120/` there. Nothing had run.
- Smoke test: 5 sub-families from across the range (up to 66 parts), all complete and CERTIFIED in seconds.

## Degree 288 (export started 2026-11-20)

- `g288/export.sh`: stabiliser orders 2, 3 and 5 (groups of order 576, 864, 1,440; 19,364 groups), 2 ≤ m ≤ 100.
  Done 03:59Z: **23,096 families** (s = 2: 15,576 with m 80–100; s = 3: 7,409 with m 51–88; s = 5: 111 with
  m 32–79). s = 4 (157,877 groups) and s = 6 (47,937) not started.
- Queue (`results/hunt-queue.txt`, lanes from `fill-lanes4.sh`): `parents-small/` (s = 5 and s = 3 with
  m ≤ 75, 2,290 families, 120 s), then `symsub/` (the sub-families of all 23,096, 60 s), then, after the
  900 s coset reruns, `parents-rest/` (20,806 with m 76–100, 60 s; most will time out).
- `fill-lanes4.sh` replaces `fill-lanes3.sh`: it reads `results/hunt-queue.txt` before each lane start, so
  the order can change while it runs.
- Results by 12:50Z, all 0 zeros: `parents-small/` done (2,290 families; 297 timeouts at 120 s); the 301–400
  Cayley run (`cayley-301-400/run1`, 50,529 families, m ≤ 40) done with no timeouts; `symsub/` (coset
  timeouts' sub-families) 6,000 of 9,405 on the M4 with 16 timeouts.
- `g288/symsub/` built 12:4xZ: **1,374,593 sub-families** (s = 2: 901,487; s = 3: 471,767; s = 5: 1,339;
  31 parents skipped for groups above 50,000), 6,873 batches of 200, sorted by m (10–99, mostly 50–79).
- 13:00Z: `fill-lanes5.sh` replaces `fill-lanes4.sh`. Queue lines gain a fourth column, MAXLANES, and a lane
  starts only on an entry below its cap. `rerun900` is capped at 2 lanes so the degree-288 sub-families get
  the other cores. Four rerun lanes had started before `g288/symsub/` existed, so its 53 unclaimed batches
  were held (`rerun900/held-20261120b.txt`); `release-rerun900.sh` frees them once two lanes have drained.

## More than 100 parts (2026-11-20)

- Track 3b's export kept 2 ≤ m ≤ 100. The `.info` files list **202 core-free classes with m > 100** (degree 282–300
  except 288; 25 (n, s) pairs, mostly s = 2 and 4 at degrees 292–296). `big/export.sh` exported them with their
  symmetries (MLO 101, MHI 2000; m 101–167, 13 min of GAP in all) and ran `scripts/sym_subfamilies.py`: **987
  sub-families** (m 2–130; 3 parents skipped for groups above 50,000).
- Why the sub-families matter: a sub-family's group is the parent's G extended by a symmetry σ of prime order, a
  transitive group of order n·s·p. When n·s·p > 2000 it is outside SmallGroups, so no export reaches it directly.
- Queue: `big/symsub/` (10 batches of 100, 120 s, at most 2 lanes) ahead of the reruns; `big/parents/` (9 batches of
  25, 300 s, 1 lane) after them.
- 16:30Z: `big/parents/` held after 50 of 50 timeouts at 300 s (2 batches). Its 6 unclaimed batches are claimed
  (`big/parents/held-20261120.txt`; release with rmdir). Its sub-families (`big/symsub/`) carry the hunt: 7 batches
  done, 0 zeros.

## Results of the coset timeouts' sub-families (done 2026-11-20 ~16:00Z)

- `symsub/` (M4, b0000–b0059): 6,000 sub-families, 5,984 complete and CERTIFIED, 16 timeouts at 120 s.
- `~/ramsey-sat/results/coset-families/symsub-m1/` (M1, b0060–b0094, the high part counts): 3,405, 2,772 complete
  and CERTIFIED, 633 timeouts.
- **All 9,405: 8,756 CERTIFIED, 649 timeouts, 0 zeros.**

## Degree 288: copies removed, and 101–200 parts (2026-11-20 16:00Z–)

- Two core-free classes H1, H2 of G give the same family up to relabelling exactly when an automorphism of G maps
  H1 to H2. `scripts/gap_coset_families.g` writes every conjugacy class, so outer automorphisms make copies.
  `scripts/gap_coset_dedup.g` is the same loop, plus an Aut(G)-orbit test against earlier classes with the same m.
  Copies go to OUT.dups as "id j dupof j0 m{m}"; representatives with WLO ≤ m ≤ MHI are written as before.
- Class numbers are reproducible: re-exporting s = 2, ids 1–600 gave 559 byte-identical lines. The dedup run's m
  lists equal `g288_s2.txt.info` and `g288_s3.txt.info` for all 13,406 groups.
- Independent check (`dupcheck.py`, an invariant from the exported lines alone: per part, its degree, its triangles
  at vertex 0, and how many edges of each part lie in its neighbourhood of 0). Copies agree in 252 of 252 sampled
  pairs (80 from the ids 1–600 test, plus a 2% random sample of 172). Kept same-m pairs differ in 66 of 900
  (7%), so the invariant can tell some classes apart.
- `g288/dedup/run.sh` (three GAPs, about 30 min).
  - Copies with m ≤ 100: **9,053 of the 23,096 exported parents (39%)**; s = 2: 6,383 of 15,576, s = 3: 2,670 of
    7,409.
  - Copies with m 101–200: 10,874.
  - Representatives with m 101–200, never exported before (export.sh had MHI = 100): **11,950** (`d_s*.txt`).
- `g288/dedup/prune.py` takes the copies and their sub-families out of unclaimed batches, rewriting each batch
  atomically and logging the names to `pruned-dups.txt`:
  - `g288/symsub/`: 457,337 removed from 5,503 batches;
  - `g288/parents-rest/`: 8,245 removed from 204 batches;
  - the M1's `g288sub-m1/`: 87,504 removed from 972 batches (checksums of `prune.py` and the list matched).

  That is about 12 M4-hours saved. Batches that had already run kept their copies.
- `g288/big/build.sh`: sub-families of the 11,950 m 101–200 representatives (groups of order 1,152, 1,728, 2,880 and
  more, so they reach s = 4 and s = 6 without a SmallGroups pass over 205,814 groups). A timing sample of that pass
  (`g288/s4-sample/`): 25 ids at the top of order 1,152 took 1,308 s and wrote 5,058 classes, most of them copies.
- Build done 2026-11-21 ~15:01Z (about 27 h, nice 15): **816,067 sub-families** of the 11,950 parents, 4,081 batches
  of 200 in `g288/big/symsub/`, m 25 to 139; 174 parents skipped (symmetry group above 50,000,
  `subs.txt.skipped`). `subs.txt` (8.8 GB, the same lines unbatched) gzipped. Sample (`g288/big/sample/`, 12
  sub-families, one from the middle of each of 12 batches spread across the m range, m 39–137, 60 s):
  **12 of 12 complete and CERTIFIED**, 0 zeros, in seconds. Queue entry `g288big` (60 s, no lane cap) after `g288r`.
- **g288big done 2026-12-06 19:30Z: all 816,067 sub-families run. 802,581 complete and CERTIFIED, 13,486 timeouts
  at 60 s, 0 zeros.** The two counts add up to the build's total. All 4,081 batch logs were audited at the end: none
  has REJECTED, UNCERTIFIED, FAILED, INCOMPLETE, MISSING or a Traceback, and every one reports 0 zeros. The
  timeouts went to the lex rerun below.
- **M1 share of g288/symsub done** 2026-11-21 19:12Z (b5873–b6872, 90 s, perm_sat_up-m1-20261112h): 111,099
  CERTIFIED, 531 timeouts (0 zeros), **0 zeros**. Merged into `g288/symsub/` at ~19:28Z after checking every batch:
  28 identical to the M4's copy, 972 equal to it minus exactly 87,504 lines, every one a sub-family of a listed
  copy (`dedup/dups-le100.txt`). The M4's unpruned copies of those 1,000 batches are in `g288/symsub-m1-unpruned/`
  (gzipped). g288/symsub then: 5,576 of 6,873 batches done, 677,964 CERTIFIED, 684 timeouts, 0 zeros.
- **Certificate-check outage, 2026-11-21 20:10Z.** A Homebrew upgrade replaced `cadical` (now 3.1.0) and the binary
  was off the PATH while it relinked. `check_perm_cert.py` failed to start it and marked 4 certificates of
  `g288/symsub/b4751` REJECTED (FileNotFoundError, no proof was checked). Only that batch was hit (every `.check`
  written since 19:50Z searched). The 4 families (all complete, 0 zeros) were re-run and **certified** in
  `g288/recheck-20261121/` (20:34Z), and b4751's log and check now say 48 of 48 certified; the originals are kept
  there as `*.orig`. The 23 batches checked after the upgrade gave 2,858 CERTIFIED, so 3.1.0 works with the
  checker. The lane log `run-g288sub-lane312.log` (still being written) keeps its 3 alert lines; they are listed in
  `acknowledged-alerts.txt`, which the watcher (watch14) skips by exact line.

**Disk-full certificate rejections, 2026-11-29 00:27–00:33Z.**
- The M4 fell to 6 GB free, below watch15's 10 GB floor. The watcher had already exited on the first alert.
- lrat-check then failed on 2 proofs:
  - `g288/big/symsub/b1089`, family `g288_s3_2818_1_m105_s15_m69`;
  - `perm-screen/wave3-symsub/symsub/b1226`, family `y192_192-96_f4_a95_s2_m135`.
- Both families were complete with 0 zeros. Re-run through `run-sat.sh` with the same binary, both were **CERTIFIED** (in `g288/big/recheck-20261129/` and `perm-screen/wave3-symsub/recheck-20261129/`).
- Their batch logs and checks now read 200/200 and 62/62 certified. The originals are kept as `*.orig`.
- The lane-log alert lines (4) are added to `acknowledged-alerts.txt`; a backup is in `.bak-20261129`.
- **Space freed:** gzipped ~26 GB of unused text (`g288/subs_s2.txt`, `subs_s3.txt`, `cayley-301-400/*/c320.txt`, `wave3-symsub/subs.txt`, the two-vertex-extension CNFs), taking free space from 6 to 53 GB. No lane reads them; the batches were cut on 11-20.

## Lex rerun of the g288big timeouts (2026-12-06, plan v4 C1)

**Why.** The g288big families carry the stabiliser of H in Aut(G) as their symmetry section, 32 to over 4,096
elements each. Until 12-06 perm_sat_up used those only to copy clauses, so it searched every member of every
symmetry orbit. `PERM_UP_LEX=1` keeps one member per orbit (`../../perm-sat-up/README.md`).

**Sample:** 24 random 60 s timeouts from batches b3900–b3939, rerun at the same 60 s cap.
- With full lex, 15 complete.
- With `PERM_UP_LEX_MAX=256`, 18 complete (`max256` is the fastest cap on the families with 1,152–4,096 symmetries:
  4–22 s). The six left have 32–192 symmetries and need more time.
- All have 0 zeros.

**End-to-end:** `run-sat.sh` with `PERM_SAT_BIN=perm-sat-up/bin/perm_sat_up-20261206N PERM_UP_LEX=1
PERM_UP_LEX_MAX=256` gives "4 of 4 families: complete 4; 4 complete and CERTIFIED". Each verdict reads "CERTIFIED: …
(lex over 128–256 symmetries)": `scripts/check_perm_cert.py` rebuilds the lex clauses itself.

**The rerun:**
- **Batches:** `g288/big/lexrerun/build.py` collects every timeout of the finished g288big batches. At 12-06 07:5xZ
  that was 9,801 families from 3,951 batches, in 99 batches of 100. `included.txt` prevents duplicates.
  - **Final build, 12-06 19:30Z (after g288big ended):** 3,685 more timeouts in b0099–b0135, so **13,486 families in
    136 batches**. All 136 chunk directories are NVMe links; no batch had been claimed yet.
- **Chunks:** the chunk directories are links onto the NVMe (`ramsey-scratch.noindex/lexrerun/`).
- **Lanes:** `fill-lanes8.sh` (log `fill-lanes8.log`) starts lanes from `results/hunt-queue-lex.txt`, at a 120 s cap,
  with lex. All hunt lanes together are capped by `results/hunt-lanes-lex.txt` (2, raised to 7 at 12-06 15:18Z), so
  these lanes start as g288big's lanes finish. The first lex lanes started on [`rerun900-lex/`](coset-lex-rerun.md) from 18:48Z (lanes 601–605).

## Lex reruns of the timeouts (2026-12-06)

- [`rerun900-lex/`](coset-lex-rerun.md): the 1,249 families still OPEN in `rerun900/` (its 42 unrun batches, held at 0 lanes, plus 211
  timeouts at 900 s), in 13 batches. They are the first entry of `results/hunt-queue-lex.txt` (`fill-lanes8.sh`: lex,
  256 elements, 120 s). **Keep `rerun900` at 0 lanes in `results/hunt-queue.txt`**, or the same families run twice.
  **Done 12-06 23:01Z (lanes 601–606): 288 CERTIFIED, 961 timeouts, 0 zeros.** Its 60 timeouts at 282–286 went to
  [`../long282/`](../wave-3/long-runs.md) (36 new families after duplicates) ([`rerun900-lex/README.md`](coset-lex-rerun.md)).
- `g288/big/lexrerun/`: the g288big timeouts (13,486 in 136 batches, complete since 19:30Z), second in the lex
  queue.
- [`../cayley-families/lexrerun/`](cayley-lex-rerun.md): the 29,074 Cayley 300 s timeouts at 281–300, third (30 s first pass; lane 590 at
  120 s).
- [`../perm-screen/wave3-lex/`](../wave-3/lex-rerun-plan.md): wave 3's 11,104 timeouts, fourth (30 s).
- Why: lex found Paley(281) in a 70-part circulant family in 190 s, where plain found nothing in 3,600 s
  ([`../circ-exact/README.md`](circulants-near-282.md)).
