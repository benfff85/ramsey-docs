# The six field families left open in October, re-solved (2026-12-04/05)

> **Finished** · 2026-12-04 to 2026-12-05 · [Symmetry screens (October to December 2026)](README.md) · [Home](../../README.md)
>
> **In short:** Re-solve of six open field families: the GF(7³) pair is certified zero-free. The Z17² and Z19² families stay open after 4 h runs, sub-families and a cube split.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

**Background:** the Oct 27 field screen (`../sat-fields-frob.jsonl`, old `perm_sat`, 600 s) left 6 of the 54 families
in 283–512 as timeouts. They are Cayley colourings of the additive groups of GF(17²), GF(7³) and GF(19²), invariant
under ±1, the multiplicative subgroup and Frobenius. A zero in any of them would give R(8,8) ≥ 290.

**Re-run:** `perm_sat_up-20261112h` (md5 0915ac7e), 4 h limit, 3 jobs, via
`PERM_SAT_BIN=perm-sat-up/bin/perm_sat_up-20261112h sh results/perm-screen/run-sat.sh results/field-screen/open6/cand.txt 3 results/field-screen/open6/run1 14400`.
Every complete family is certified by lrat-check.

| family | n | parts | status | time | certificate |
|---|---|---|---|---|---|
| f343_e171_F | 343 | 59 | complete, 0 zeros | 2,439 s | **CERTIFIED** (LRAT) |
| f343_e342_F | 343 | 59 | complete, 0 zeros | 1,978 s | **CERTIFIED** (LRAT) |
| f289_e144_F | 289 | 80 | **timeout** at 4 h, 0 zeros found | 14,400 s | no completeness claim |
| f289_e288_F | 289 | 80 | **timeout** at 4 h, 0 zeros found | 14,400 s | no completeness claim |
| f361_e180_F | 361 | 99 | **timeout** at 4 h, 0 zeros found | 14,400 s | no completeness claim |
| f361_e360_F | 361 | 99 | **timeout** at 4 h, 0 zeros found | 14,400 s | no completeness claim |

**Final (2026-12-05):**
- 2 of 6 are closed and certified (the GF(7³) pair). The other 4 remain OPEN after 4 h each on perm_sat_up, 17.2
  core-h in all.
- **Next for them**, three options:
  - **Symmetric sub-families**, started 2026-12-05 12:40Z. `scripts/sym_subfamilies.py` gives the colourings fixed
    by one more prime-order symmetry. That covers only those colourings, not the whole family.
  - **A cube split** that fixes a few parts' colours and covers the whole family. The tool already existed:
    [`results/cube-bulk/`](cube-bulk.md) (run-bulk.sh, verdict.py, check_cubes.py). In Nov it settled 33 of 35 99-part
    timeouts at k = 6.
  - **Runs of days.**

**Sub-family run (subs1):** `open4.txt` (the 4 timeouts) → `open4-subs.txt`, 5 sub-families:
f289_e144_F_s0_m40, f289_e288_F_s0_m40, f361_e180_F_s0_m33, f361_e180_F_s1_m54 and f361_e360_F_s0_m33. They run at
1 h each with 2 jobs; the chunks and certificates are on the external NVMe (`subs1.chunks` is a symlink). If every
sub-family of a family is certified empty, no colouring of that family with a non-trivial symmetry in S is a zero.
**Result:** all 5 are complete and **CERTIFIED** (LRAT) with 0 zeros, in 0.1 core-h. The m54 one took 301 s, the others
seconds. So any zero left in the two open families has no non-trivial symmetry in S.

**Long run (long1), 2026-12-05 12:46Z:** the copy with the larger symmetry list of each distinct family, f289_e144_F
(16 symmetries) and f361_e180_F (18). `open2.txt`, 2 jobs, a 72 h cap (259,200 s), chunks and certificates on the
NVMe (`long1.chunks` is a symlink). Log: `long1.log`.

- **The six names are three distinct families.** Each pair (e171/e342, e144/e288, e180/e360) has the identical edge
  partition. That was checked by the sha256 of the sorted canonical parts (c38f2df5ce74 for 343, 8355b730cbf3 for
  289, 473e7e50a533 for 361). They differ only in a redundant generator and in the symmetry list: 3/3, 16/8 and 18/9.
  So the open work is **two families**: Z17² with 80 parts and Z19² with 99.
- Near-miss checks (`../../repair/dead/nearmiss/`, tabu over the parts, 1 h, seed 1). The best members found:

  | family | n | mono K8 | random colouring | best member file |
  |---|---|---|---|---|
  | f343_e171 | 343 | 7.67M | | |
  | f289_e144_F | 289 | **927,401** (25,672 through vertex 0) | ~8.2M | `f289_e144_F-best.txt` |
  | f361_e180_F | 361 | **11.2M** (248,544 through vertex 0) | ~49M | `f361_e180_F-best.txt` |

  These are only 4-9x better than random, against 24,927 for the best known 282-vertex colouring. So a zero in
  either open family is implausible. The 72 h runs are kept for the formal certified closure, which is cheap at
  2 cores.

**Switched to the cube split, 2026-12-05 15:17Z.**
- The 72 h run long1 was stopped after 2.5 h, with no result (its partial certificates are in `long1.chunks`,
  NVMe).
- Both families now go through `results/cube-bulk/run-fams.sh` (a copy of run-bulk.sh that reads the full family
  lines from `open2.txt`): k = 6 (64 cases each), 1,800 s per case, 2 jobs.
- The certificates go to the NVMe (`cube-bulk/cert` is a symlink). The cube checker's temp files are on the NVMe
  too (`check_perm_cert_cube.py` got the same `scratch_dir()` as check_perm_cert.py).
- The verdicts land in `results/cube-bulk/verdicts.txt`, and the run log is `results/cube-bulk/run-fams-open2.log`.

**Split run stopped; the two families stay OPEN (2026-12-05 16:30Z).**
- The k = 6 split on f289_e144_F: the first two cases (000000, 000001) both timed out at 1,800 s.
- Calibration on subcases of case 000000, at 600 s each (`scratchpad cal289`):
  - k = 8: 0 of 2 complete;
  - k = 10: 1 of 4 complete. The all-blue extreme 0000000000 solved in 244 s and its check (which re-solves the
    case) took 283 s. The 3 mixed cases timed out.
- Splitting parallelises but does not shrink the work. The estimate is thousands of core-hours for f289 alone, and
  f361 (99 parts) is harder.
- The evidence against a zero is strong:
  - every symmetric sub-family is certified empty;
  - the best members found have 927K (n = 289) and 11.2M (n = 361) mono K8.
- So the two families are left OPEN, the run stopped, and its 2 cores returned to g288big (hunt-lanes 6).
- The claim `results/cube-bulk/claims/f289_e144_F` remains. Remove it before rerunning run-fams.sh on that family.
- **To finish them later:** run-fams.sh at k >= 10 across many cores (both machines), or a stronger solver.
