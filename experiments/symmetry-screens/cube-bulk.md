# Cube bulk: fifth-pass timeouts settled by cases (2026-11-15)

> **Finished** · 2026-11-15 to 2026-12-05 · [Symmetry screens (October to December 2026)](README.md) · [Home](../../README.md)
>
> **In short:** Fifth-pass coset timeouts split into 2^6 colour cases and certified by cases. By 2026-11-19, 124 of 530 were settled with zero zeros. Two field families stopped 12-05 as too hard.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

Method and pilots: [`results/cube-pilot/README.md`](cube-pilot.md). Here the same thing as a pipeline.

- `run-bulk.sh LIST K MAXSEC JOBS` (LIST as an absolute path): per family, split on the K largest parts, solve each
  case with a certificate, check it at once with `scripts/check_perm_cert_cube.py`, delete the certificate.
  Kept: `out/<case>.jsonl`, `chk/<case>.check`, one line per family in `verdicts.txt`.
- `verdict.py FAMILY K`: `CERTIFIED-BY-CASES` needs all 2^K checks passed and their UNITS lines to be every
  colouring of one set of K parts; else `OPEN`, or `ZERO` if a case reports a colouring.
- Smoke test (`list0.txt`, the pilot's control `c288_408_7_m99_s29_m67`): CERTIFIED-BY-CASES, solve 553 s.
- `list1.txt`: the 75 timeouts of fifth-pass batches b0020–b0022 not used in the pilot. Started 2026-11-15 08:00Z,
  k = 6, 1,800 s per case, 2 jobs on the M4 (`run-list1.log`).

## Progress

- 2026-11-17 23:20Z: 35 of list1's 75 done: **33 CERTIFIED-BY-CASES, 2 OPEN** (`c288_34_198_m99_s1_m89`: 38 cases
  time out at 1,800 s; `c288_5_119_m99_s4_m89`: 7 do). 0 zeros. Certified families: median 3,104 s of solving
  (mean 4,120, max 16,978), the check about the same again.
- `list2.txt`: list1 first, then every other fifth-pass timeout so far (M4 b0006–b0019, M1 b0000–b0003 from
  `m1-timeouts-b0000-b0003.txt`): 461 families. `launch-after-m4.sh` starts 6 more instances on it (2 jobs each)
  when the M4's fifth pass finishes; the shared `claims/` keeps each family to one instance.
- **Second split** for OPEN families: `refine.sh FAMILY K1 K2 MAXSEC JOBS [DIR]` replaces each k=K1 case without a
  passing check by its 2^(K2−K1) k=K2 cases (same part order at every K), solves and checks them as above;
  `verdict_tree.py FAMILY [DIR]` certifies when the checker's UNITS lines cover every colouring of the union of their
  parts. Tested on the control with 3 cases removed and refined to k = 8 (12 cases): CERTIFIED-BY-CASES; one k = 8
  check removed, or replaced by another case's check, leaves 1 of 256 uncovered (OPEN). `refine-after-m4.sh` runs
  `c288_5_119_m99_s4_m89` (7 open, k 6 → 10, 112 cases) once the M4's fifth pass ends.
- 2026-11-18 00:24Z: the M4's fifth pass finished; the 6 list2 instances and the refine of `c288_5_119_m99_s4_m89`
  started (k 6 → 10 on parts [27, 28, 58, 76, 1, 8 | 10, 11, 12, 13]). `list3.txt`: b0005's 27 timeouts,
  run by `chain-list3.sh` when the first instance runs out of families, then `list4.txt` (the M1's b0004) if it exists.
- 2026-11-18 02:15Z: **`c288_5_119_m99_s4_m89` CERTIFIED-BY-CASES after the second split**: its 7 open cases gave
  112 cases at k = 10, 8,973 s of solving in all; the checked cases cover all 1,024 colourings of the 10 parts.
  `refine.sh c288_34_198_m99_s1_m89 6 10 1800 2` (38 open, 608 cases) started 02:20Z. `verdicts.txt` keeps both
  lines of a refined family; `tally_verdicts.py` counts the latest per family.
- 2026-11-18 09:30Z: the fifth pass finished on both machines (530 timeouts in all). The M1's b0004 left 37
  (`m1-list4.txt`). **The M1's share** (`m1-list.txt`, 97): those 37 and the last 60 unclaimed families of
  list2, all pre-claimed in `claims/` here so no M4 instance takes them. The M1 runs `run-bulk2.sh` (`UP` and
  `UP_MD5` from the environment) with `perm-sat-up/bin/perm_sat_up-m1-20261112h` (md5 75d82487…; built from the
  same source as the M4's, 11 tests pass there and the fresh build matches the pinned one) in
  `~/ramsey-sat/results/cube-bulk/`. `chain-list3.sh` finds no `list4.txt` and runs list3 only.
- 2026-11-19 03:25Z: M4 121 families with a verdict: **115 CERTIFIED-BY-CASES** (114 timeouts and the control), 6
  OPEN; M1 6: 5 CERTIFIED-BY-CASES, 1 OPEN (`c288_64_2_m89_s0_m81`). With the pilot's 5, **124 of the 530 settled**,
  0 zeros. `c294_21_66_m97_s2_m81` is the first family where all 64 k = 6 cases time out (32 core-h). The refine of
  `c288_34_198` is at 215 of 608 k = 10 cases: 212 pass, 3 time out.
- `refine-queue.sh` (started 03:30Z) waits for that refine's verdict, then second-splits (k 6 → 10, 2 jobs) every
  family whose latest verdict is a k = 6 OPEN, fewest open cases first, re-reading `verdicts.txt` each time
  (`claims-refine/`). k 10 → 14 needs a different script: `refine.sh` would also re-split prefixes settled at k = 6.
- `results/coset-families/fill-lanes.sh` starts a coset lane (2 jobs) whenever fewer than 8 lanes run here, so
  lanes this run frees go to the coset timeouts at 900 s ([`results/coset-families/README.md`](coset-families.md)).

## 2026-12-05: the two open field families

- `run-fams.sh FAMS K MAXSEC JOBS` is run-bulk.sh for families given as full lines (with symmetries) in FAMS,
  instead of being looked up in the fifth-pass batches.
- Running on `results/field-screen/open6/open2.txt` (f289_e144_F, 80 parts; f361_e180_F, 99 parts): k = 6,
  1,800 s, 2 jobs. Log: `run-fams-open2.log`.
- `cert/` is now a symlink to the external NVMe (`ramsey-scratch.noindex/cube-bulk-cert`).
- Stopped 16:30Z after calibration: the cases are far harder than the Nov families (k = 6 cases > 1,800 s; k = 10
  cases mostly > 600 s). See [`results/field-screen/open6/README.md`](field-families.md).
