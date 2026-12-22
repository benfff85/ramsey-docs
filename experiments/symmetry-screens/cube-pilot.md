# Cube pilot: splitting hard sub-families into cases (2026-11-15)

> **Finished** · 2026-11-15 to 2026-12-17 · [Symmetry screens (October to December 2026)](README.md) · [Home](../../README.md)
>
> **In short:** Splitting timed-out families into 2^6 colour cases: 3 of 5 hour-long timeouts certified by 64 cases, with two controls. No zeros. Splitting saved work on one control and cost 1.2x on the other.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

Question: can the sub-families that time out at 3,600 s in the fifth pass
(`results/cayley-families/sym-sub/timeouts-rerun5/`) be settled by fixing the colours of K parts and solving the
2^K cases separately? **So far: three of five such timeouts are settled and certified by 64 cases each. On two families that complete
unsplit, splitting saved work on one and cost more on the other.**

## How

As of December 17 the M4's `cert/` directory links to `ramsey-scratch.noindex/cube-pilot-cert/`
on the NVMe. Mount the drive before running checks on this pilot.

- `make_cubes.py FAMILY.txt K OUTDIR`: the K largest parts (part 0 skipped), one hint file per colouring of them.
- `run-cubes.sh FAMILY K MAXSEC JOBS`: takes the family line from the fifth-pass batches, adds its symmetries
  (`scripts/perm_families.py --syms`), and runs every case with `perm-sat-up/bin/perm_sat_up-20261112h`
  (md5 0915ac7e…, `PERM_UP_HINT_FIX=K`) at nice 10. Results: `out/<family>_k<K>_<bits>.jsonl`.
- `tally.py`: cases by status, zeros, total and largest seconds.

## Results (k = 6, 64 cases each, M4 beside the fifth pass's 14 jobs)

| family | parts | unsplit | cases complete | total | largest case |
|---|---|---|---|---|---|
| `c300_35_50_m98_s4_m65` | 65 | timeout at 3,600 s | 64 | 3,523 s | 97 s |
| `c288_408_7_m99_s29_m67` (control) | 67 | complete in 2,576 s | 64 | 568 s | 38 s |
| `c288_189_144_m98_s3_m80` (control) | 80 | complete in 2,905 s | 64 | 3,542 s | 135 s |

No zeros. One control took 4.5 times less work split, the other 1.2 times more; single runs of this solver differ
by that much from trajectory alone (`perm-sat-up/README.md`), so two controls show no saving. The first family
finished in about the time its unsplit run was given, so it may have been close to finishing anyway.

**Pilot 2** (`run-pilot2.sh`): four fifth-pass timeouts drawn at random (seed 15 from b0021/b0022's 47), k = 6,
300 s per case, 2 jobs.

| family | parts | cases complete | total | largest case |
|---|---|---|---|---|
| `c300_34_34_m98_s7_m77` | 77 | 64 | 2,400 s | 107 s |
| `c288_211_335_m98_s18_m92` | 92 | 64 | 3,017 s | 240 s |
| `c288_286_43_m99_s13_m83` | 83 | 62 | 5,365 s | 2 timeouts |
| `c300_35_50_m98_s2_m77` | 77 | 63 | 6,969 s | 1 timeout |

So three of five hour-long timeouts are settled by 64 cases, two of them in less work than the hour.

## Certificates

Each case's certificate holds clique clauses only, valid without the fixed colours.
- `scripts/check_perm_cert_cube.py FAMILIES CERT k HINT FIX`: a copy of `check_perm_cert.py` that adds the case's
  fixed colours as unit clauses and prints them (`UNITS part:colour …`, in its own part numbering).
- `scripts/check_cubes.py FAMILIES NAME K CERTROOT HINTDIR [JOBS]`: checks every case, then that the UNITS lines
  are all 2^K colourings of one set of K parts. Verdict `FAMILY CERTIFIED BY CASES`.
- `run-cubes-cert.sh` reruns a family's cases with certificates (`outc/`, `cert/<case>/`); `run-pilot3.sh` did so
  for the five timeouts.
- `merge_cert.py` joins the cases' clauses into one certificate for the unchanged `check_perm_cert.py`. It works
  (control: CERTIFIED, 1,113,952 clauses) but took 2,205 s against 141 s case by case.

Controls on `c288_408_7_m99_s29_m67`: certified by cases; with one case removed, NOT CERTIFIED; three case
certificates checked against another case's colours, all REJECTED (satisfiable). The joined certificate with one
case's clauses left out still passed, so that control shows nothing.

**CERTIFIED BY CASES (2026-11-15):** `c300_34_34_m98_s7_m77` (check 1,575 core-s), `c288_211_335_m98_s18_m92`
(4,212), `c300_35_50_m98_s4_m65` (3,046). The check costs about as much as the solve. Certificates take about
200 MB per family.

## Not done

- Mutation tests of the hint code beyond those in `perm-sat-up/README.md`.
- Other K, and other choices of the parts to split on.
