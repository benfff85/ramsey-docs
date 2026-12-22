# Adaptive lex-aware cube trees (plan v5 A3, 2026-12-07)

> **Reference** · 2026-12-07 to 2026-12-14 · [Wave 3: the main search at 282–286](README.md) · [Home](../../README.md)
>
> **In short:** The tool that splits a family into cases, solves each one and certifies each leaf. At 282 vertices a split solve cost 0.37× a whole run, proof checks included. Later sections cover budgets and 5% sampling.

**What.** `scripts/cube_tree.py` splits one family into cubes (cases with some parts fixed) and runs each case with
the lex-leader clauses.
- **Adaptive.** A case that reaches its cap is split again on more parts, so the hard cases get deeper splits.
- **Static.** A large cap gives a plain fixed split: every case runs to its end.
- **The check.** It certifies every leaf's LRAT proof with check_perm_cert_cube.py, which rebuilds the lex clauses.
  It then checks, from the checker's own UNITS lines, that the leaves partition the colourings of their parts.

The tooling it builds on is [`../cubes-lex/README.md`](lex-aware-splitting.md): binary 20261207C/D (`PERM_UP_LEX_CUBE=1`) and the cube checker.

## Use

```
python3 scripts/cube_tree.py run FAMILY OUTDIR --bin perm-sat-up/bin/perm_sat_up-20261207D --k 8 --cap SECS \
    --lanes J --k0 K0 [--split 1] [--order clauses|size] [--prior CERT] [--preload] [--certroot NVME_DIR]
python3 scripts/cube_tree.py check FAMILY OUTDIR --k 8 [--certroot NVME_DIR]
```

- **Output:** `OUTDIR/nodes.json` (the tree, resumable), `run.log`, `hint/`, `out/` (each case's JSON and `time -l`).
  Certificates go to `--certroot`; use the NVMe for anything at 282.
- **Exit codes:**
  - 0: CERTIFIED BY TREE;
  - 1: the check failed;
  - 2: a case is OPEN at the depth or node limit;
  - 3: a ZERO (`OUTDIR/ZERO-<id>.txt`; decode and recount it at once, plan §11);
  - 4: an error;
  - 5: stopped by a signal (rerun to resume).
- **Split parts:** never part 0, which the solver fixes red.
  - `--order clauses` (the default) takes the parts that occur in the most K-clauses of the timed-out case's own
    certificate; the first split uses `--prior CERT` (an earlier run's certificate) if given.
  - `--order size` takes the largest parts.

## Soundness

- The solver fixes part 0 red, and the lex clauses come first in part order, so every zero's orbit (with colour swap)
  has a member that is lex-least with part 0 red.
- That member satisfies every lex clause and lies in exactly one leaf.
- So all leaves UNSAT means no zero.
- **What the check enforces:**
  - every leaf's certificate is CERTIFIED WITHIN UNITS (LRAT, with the lex clauses rebuilt);
  - the checker's units equal the tree's;
  - `covers()` holds: the leaves partition the colourings of the parts they fix.
- `covers()` first requires the leaves' measures 2^−depth to sum to 1. It then splits the set on the part that most
  leaves fix (a leaf without that part goes into both halves), and requires each half to end in exactly one empty
  cube.

## Tests (`scripts/test_cube_tree.py`; add `--slow` for the solver runs)

**The suite:** 13 tests (11 fast, 2 slow), all pass (about 13 s with `--slow`).
- **covers():**
  - full trees and flat splits cover; a missing leaf, overlapping leaves with full measure, a duplicated leaf and the
    empty set do not;
  - **a brute-force oracle:** 4,000 random cube sets over 4 parts, half of them random splitting trees, are each
    compared with "every colouring lies in exactly one cube". Both answers occur more than 300 times.
- **Part choice:** part 0 and fixed parts are never chosen; the most frequent part comes first; clause counts are read
  from R/B lines.
- **Slow, a family with no zero:** `tfam/t102_h101` at k = 6 with a 0.3 s cap. Cases time out and are re-split, and
  the tree ends CERTIFIED BY TREE. One leaf certificate cut to 3 clause lines then makes `check` fail.
- **Slow, a family with a zero:** `tfam/t17_h16` (Paley(17), k = 4) and `tfam/t41_h40` (k = 5). The tree stops with
  exit 3, and its zero equals the whole lex run's only zero.

**Mutations, each caught** (in a sandbox copy):
- no measure check, and an empty cube always covers: 2 failures;
- either half suffices: 2 failures;
- the checker's verdict ignored: the corrupted certificate's test fails;
- part 0 may be split: 2 failures.

The unmutated copy at first also failed 2 tests. That was a stale `.pyc`: mutant d has the same size as the original
and was written in the same second, so Python reused its bytecode. Clearing `__pycache__` made it pass. When
mutation-testing Python, run with `-B` or clear the cache between mutants.

**Test families** (`tfam/`, made in this directory): circulants on Z_n with multiplier group {±1} (one part per
distance), and every unit mod n as a lex symmetry. `time_fams.sh K FAM...` times whole lex runs.

| family | k | parts | whole run (wall, at M4 load) | CPU | result |
|---|---|---|---|---|---|
| t17_h16 | 4 | 8 | 0.0 s | | 1 zero (Paley(17)) |
| t41_h40 | 5 | 20 | 0.01 s | | 1 zero |
| t102_h101 | 6 | 51 | 2.7 s | 1.3 s | no zero |
| t103_h102 | 6 | 51 | 80.7, 81.6 s | 37.5, 37.4 s | no zero |
| t104_h103 | 6 | 52 | 7.5 s | 3.6 s | no zero |
| t105_h104 | 6 | 52 | 40.2, 42.2 s | 18.9, 19.1 s | no zero |
| t106_h105 | 6 | 53 | 12.1 s | 5.7 s | no zero |

## Small calibration (k = 6, 2 lanes, every tree CERTIFIED BY TREE)

The total CPU counts every case, timed-out ones included. The whole run's CPU is 37.4 s for t103 and 19.1 s for t105.

| family | split | total CPU | × whole | leaves' CPU |
|---|---|---|---|---|
| t103 | adaptive, cap 5 s, clauses order | 57.1 | 1.53 | 19.2 |
| t103 | adaptive, cap 5 s, size order | 58.4 | 1.56 | 19.2 |
| t103 | adaptive, cap 2 s | 47.0 | 1.26 | 17.9 |
| t103 | adaptive, cap 1 s | 45.6 | 1.22 | 18.5 |
| t103 | **fixed, 4 parts (16 cases)** | 34.6 | 0.93 | 34.6 |
| t103 | **fixed, 6 parts (64 cases)** | **24.2** | **0.65** | 24.2 |
| t103 | **fixed, 8 parts (256 cases)** | 27.4 | 0.73 | 27.4 |
| t105 | adaptive, cap 5 s | 28.9 | 1.51 | 10.4 |
| t105 | adaptive, cap 2.5 s | 24.1 | 1.26 | 8.9 |
| t105 | adaptive, cap 1 s | 22.1 | 1.16 | 8.2 |
| t105 | **fixed, 4 parts** | 13.8 | 0.72 | 13.8 |
| t105 | **fixed, 6 parts** | **10.7** | **0.56** | 10.7 |
| t105 | **fixed, 8 parts** | 12.3 | 0.64 | 12.3 |

**What it says:**
- **Splitting cuts the solving work.** The leaves of a deep split cost about half a whole run.
- **Adaptive splitting loses that saving.** Every case that runs to its cap is thrown away, and there are as many of
  them as leaves. That waste is 1.2–1.5× the whole run's cost.
- **A fixed split at depth 6 wins:** 0.56–0.65× of the whole run's CPU, and every case can run in parallel.
- **Depth 8 is a little worse:** each case has a fixed cost, from starting the process and building the lex group.
- **Unlike [`../cubes-lex/`](lex-aware-splitting.md)'s 2-part split of c284_4_3_m71,** where one case carried all the difficulty, the difficulty
  here spreads over both children of a split.

**Still open:** whether this holds at 282 vertices. That is the calibration below.

## The 282 calibration (`cal.sh`, from 12-07 13:27Z)

c282_1_135_m71 (71 parts) closed whole in 1,709 s in the long282 first pass and was CERTIFIED. Three arms run at the
same time, each wrapped in `/usr/bin/time -l`, so its CPU includes its certificate checks:
- **A:** one whole run, then `check_perm_cert.py`;
- **B:** a fixed split on 6 parts by size (64 cases), cap 3,600 s;
- **C:** the same, with the parts chosen from the first pass's certificate (`--prior`).

**Result (12-07 13:27–14:45Z): cubes cost 0.37–0.38× the CPU of the whole run, certification included. Every arm
was CERTIFIED.**

| arm | solving CPU | solving + certifying CPU | wall | lanes | verdict |
|---|---|---|---|---|---|
| A, whole | 886 s | 2,073 s (check 1,187 s) | 4,687 s | 1 | CERTIFIED (187,028 clauses, lex over 23) |
| B, 6 parts by size | 382 s (**0.43×**) | 779 s (**0.38×**) | 996 s | 2 | FAMILY CERTIFIED BY TREE, 64 leaves |
| C, 6 parts by prior clauses | 393 s (**0.44×**) | 769 s (**0.37×**) | 984 s | 2 | FAMILY CERTIFIED BY TREE, 64 leaves |

- **The whole run reproduced the first pass exactly:** 182,450 clauses, complete, 0 zeros.
- **The largest case** took 37 CPU-s in B and 24 in C. Choosing the parts from the prior clauses balances the cases
  better, at the same total.
- **The checks are cheaper too:** 64 small LRAT proofs cost about a third of one large proof.
- **Noise.** The three arms ran at the same time on the same machine, so they shared its load. The solver is
  deterministic, and machine noise between identical runs is about 1%. A 2.3× effect is far outside it.
- **Caveat:** this is one family. The small calibration (t103, t105) agrees, at 0.56–0.65×, so splitting helped in
  all three families tried.

**Decision (12-07 18:15Z).** New depth work at 282 goes to cube trees, not to longer whole runs. The running 24 h runs
continue to their caps. The first trees (`a3/`) are the doubled families d141 (plain) and semi47x3 (lex). Each:
- splits first on 8 parts (256 cases), chosen by clause frequency in its longest certificate;
- re-splits a case past 3,600 s on 2 more parts.

## Ties and plain mode (12-07)

- **`--ties FILE`** is for the doubled families. Each case runs with `PERM_UP_TIES`, and `check` passes the file to
  `check_perm_cert_cube.py`, which now takes ties as an optional sixth argument (backup `.bak-20261207-preties`). The
  checker adds the tie clauses, requires every lex symmetry to keep the ties, and reports "within ties".
- **Split parts skip whole tie classes.** A part whose tie class is already fixed (by a split, or as part 0's class)
  would give one empty child and one copy of its parent. The first ties test found this: it ran to the depth limit.
- **`--plain`** gives cubes without lex, for the families that run faster plain. It is kept in `nodes.json`.
- **Tests:** 17 pass (`--slow`). They include ds13x3 (Z13 on 3 orbits, doubled, k = 6), which must close within
  ties and must fail its check once the ties are removed, and ds15x2, whose tree zero must be a whole-run zero.
- **Mutations, each caught:**
  - tie classes ignored (after the test was strengthened to ask for every part);
  - part 0's class not blocked (likewise);
  - the checker's tie clauses dropped, which turns the leaf check SATISFIABLE.

## A3, first hour (12-07 18:15–19:33Z): every non-trivial depth-8 case hit its 1 h cap

The trees came from `a3/run.sh`: an 8-part first split chosen by prior clause frequency, a 1 h cap and a 2-part
re-split.

| family | closed | split at 1 h | each split case |
|---|---|---|---|
| d141 (plain) | 4 (all 0 s: a red K8 among the short distances) | 4 | about 1,240 CPU-s and 271k clauses at the cap |
| semi47x3 (lex) | 0 | 3 | 1,239 CPU-s, 317k clauses |
| semi35x4i (lex, M1) | 28 (about 0.9 s each) | 3 | |

So these families are far harder than the calibration family. The trees were stopped at 19:33Z (exit 5, resumable
with the same `run.sh` line) so that each family's whole cost could be estimated before committing cores.

## Estimating a family's cost by sampling (`--sample`, `--reopen`; `a3/sample.sh`, M1 `cubes/sample-cube.sh`)

**The method.**
- Run S uniformly random cubes of the top D split parts, with no re-splitting.
- The whole D-part split costs about 2^D times the mean case CPU (an unbiased estimate).
- Cases at their cap count at their CPU so far, which makes the estimate a lower bound.

**Checked on t103 (depth 6).** Two 16-case samples estimated 25.6 and 32 CPU-s against the true 24.2. The expected
spread is about ±14: the case costs are heavy-tailed (median 0, maximum 3–5 s).

**Lex changes the picture.** Under lex, most random cubes are refuted before any K-clause, because the fixed parts
contradict the lex-leader order. At depth 14:
- semi35x4i: 24 of 24 sampled cubes closed in about 0.8 s with 0 clauses;
- semi47x3: 16 of 18 closed in about 0.5 s with 0–25 clauses, and 2 were real.

A small uniform sample then badly underestimates the cost, because the rare real cubes carry all of it. So lex
families get a **two-phase** estimate:
1. Screen hundreds of random cubes with a short cap. That measures the real fraction, and the pruned ones cost only
   process start-up.
2. `--reopen` the open ones with a long cap.

The estimate line reports how many cubes were "pruned before any K-clause".

Plain d141 has no such pruning: every depth-14 cube does real work (10 so far: 3–65 CPU-s, 23k–72k clauses).

**An editing slip (12-07 19:4xZ), caught in time.**
- I edited `a3/sample.sh` in place (same inode) while two runs of it were blocked inside it, on their `python3` line.
  When that line ended, sh would have resumed reading at a byte offset that pointed into shifted text. The
  misread tail could have run as a command with `> $O.log`, truncating a sample log.
- The original bytes were restored in place within about two minutes, before either run resumed (both were still in
  Python), and the lex variant went into a copy, `a3/sample2.sh`.
- **Rule, now structural:** new runner scripts wrap their body in `{ ... }`. The shell parses the whole group before
  running any of it, so later edits cannot reach a running instance. Note also that `sed -i ''` writes a new inode
  (safe for running readers), but Python's `open(p, 'w')` rewrites the same inode (unsafe).

**d141, plain, depth 14: about 236 CPU-h** (`a3/sample-d141-d14-s1`, 12-07 19:33–19:49Z; 24 cases, 30 min cap).
- All 24 closed: mean 51.8 CPU-s, median 33.2, maximum 288.5, with 23k–134k clauses. One case was a red K8 at once.
- Whole split: 16,384 × 51.8 ≈ 849,000 CPU-s ≈ **236 CPU-h**. The standard error is about ±27% from the sample alone,
  and a heavier tail than seen would raise it.
- That is feasible (about 2.5 days on every free core of both machines) but heavy. A lex tree is the alternative if
  its screen shows enough pruning.

**Two-phase screens at depth 14 (60 s cap; open cases then get 30 min).**

| family | mode | screened | pruned before any K-clause | open at 60 s | lower bound so far |
|---|---|---|---|---|---|
| d141 | lex | 600 | 402 (67%) | 16 (2.7%) | 9.2 CPU-h |
| semi35x4i (M1) | lex | 600 | 506 (84%) | 18 (3.0%) | 11.7 CPU-h |
| semi47x3 | lex | 18 (30 min cap) | most | 2 of 18, at about 760 CPU-s each | 386 CPU-h |

- **In cubes, lex is the lever.** It slows whole runs of doubled cyclic families (d140i, about 3×, which is why A2 ran
  them plain), yet in cubes it refutes about 97% of the cases almost at once. A family's whole-run setting does not
  carry over to its cubes.
- **For d141 that is the difference between about 236 CPU-h plain and, if its open lex cases are modest, a few tens
  of CPU-h.**
- **semi47x3 has 210 free bits, so a depth-14 case still leaves 196 free,** and its hard cases are each above
  760 CPU-s. It looks far beyond d141. Its 600-case screen (seed 2) runs to firm up the lower bound.

**12-07 20:07–20:19Z: the full d141 lex tree started, crashed when stopped, and resumed on 11 lanes.**
- **What happened.** Stopping its driver (to add lanes and pick up the batched check) raised PermissionError in the
  SIGTERM handler. macOS `killpg` returns EPERM for a group whose leader has exited unreaped. The handler caught only
  ProcessLookupError, so it aborted: two cases ran on, orphaned, and `nodes.json` was not saved on exit.
- **The fix.** The orphans were killed by their certificate path. `stop_processes()` now carries on past any OSError
  and waits for every case. A unit test fakes EPERM and ESRCH, and the old handler fails it.
- **Nothing was lost.** `nodes.json` had been saved within 30 s, and the cases it shows as running simply run again.
- **Resumed at 20:19Z** with 16,178 cases pending (`a3/run2.sh d141lex 11`).

**Other screens (12-07 20:15Z).**
- **semi47x3:** 181 cases screened, 151 closed (89 pruned before any K-clause) and 30 open at 60 s, so 16.6% are
  hard.
  - The strict lower bound is about 15 CPU-h, counting each open case at its 60 s.
  - If its hard cases are like the two measured at depth 14 (both above 760 CPU-s), the whole split is about
    570 CPU-h.
  - **Deferred:** out of reach at this depth with the cores available.
- **z282_h4_p95:** about 45% of cases open at 60 s, and none pruned. Lex prunes far less here than in the doubled
  families.
  - The screen was stopped after 31 cases. A uniform random sample's first cases are themselves a uniform random
    sample.
  - Its 17 unfinished cases rerun with a 30 min cap to price the hard ones.

**z282_h4_p95, lex, depth 14: about 446 CPU-h** (phase 2 ended 21:03Z).
- All 31 cases of the prefix closed. The 17 hard ones took 25–517 CPU-s (50k–145k clauses).
- Mean 98.1 CPU-s per case, so the whole split is about 1.6M CPU-s ≈ **446 ± 114 CPU-h**.
- Lex prunes nothing here: Z282's multipliers modulo the Klein four-group give only about 23 symmetries.
- It is affordable (about 1.2 days of both machines' spare capacity) but 40× d141. It waits until the other open 282
  families are priced (each screen costs under 1 CPU-h).

**Where lex puts d141's work (from the 600-case sample, by the colours of the first 4 split parts, 1 = red):**

| prefix | mean CPU-s | share of all CPU |
|---|---|---|
| 1111 | 13.9 | 29% |
| 1110 | 15.2 | 38% |
| 1101 | 7.6 | 16% |
| 1100 | 5.1 | 14% |
| any 10xx | 0.00 | 0% |
| any 0xxx | ≤ 0.3 | 1.6% in all |

The lex-leader clauses push the leading parts to red. A cube that fixes them otherwise contradicts the lex order and
dies at once.
- **This explains the tree's early rate.** It walks cases in product order, starting at 1111, so its first 1,128
  cases averaged 10.5 CPU-s against the sample's 2.5.
- **By prefix, the sample predicts 12 CPU-h,** consistent with the 11.5 estimated before. About 28% was done at
  21:04Z.
- **A design note for later trees:** a split that runs the 1x/0x halves separately, or tests the leading parts for
  pruning first, would find the small live region at once. Here that is unnecessary, because a pruned case costs
  only its process start-up (about 0.5 CPU-s).

**M1 screens of the two 94-part 282 classes** (40 cases, 60 s, then 30 min for the open ones; M1 CPU-s):

| family | pruned | open at 60 s | open cases at 30 min | whole split |
|---|---|---|---|---|
| c282_1_5_m94 | 0 | 5 | 79–218 CPU-s | about **95 CPU-h** |
| g282_s2_6_1_m94 | 23 | 3 | 129, 132 and 1,551 CPU-s | about **211 CPU-h**, very uncertain: the 1,551 s case is 84% of the sample |

- **c282_1_5_m94's full tree runs on the M1 from 21:53Z** (2 lanes, `cubes/treef.sh`; its prior is the stopped 24 h
  certificate).
- **Costs so far, at depth 14 with lex:**
  - cay140-5: 1.6 CPU-h;
  - d141: 11.5;
  - c282_1_5_m94: about 95;
  - g282_s2_6_1_m94: about 211;
  - z282_h4_p95: about 446;
  - semi47x3: probably about 570.
- **The medium 282 families together come to about 750 CPU-h,** roughly two days of both machines' spare cores.
  That is within reach well before Gate 5 (12-27).

**semi35x4i (M1), phase 2 (19:59–22:59Z): all 18 hard cases still open at 30 min** (about 1,740 M1 CPU-s each,
260k–479k clauses). That gives a lower bound of **242 CPU-h**, and the real cost is likely far higher.
- **The pattern:** doubled families with about 72 free bits are cheap at depth 14 (semi142 and semi142i closed at
  0.35 and 0.47 CPU-h), while those with 210–390 free bits (semi47x3, semi35x4i, and by extension semi28x5i and the
  five-orbit families) are out of reach there.
- **Deferred.** Deeper splits would multiply the cases; the cost to close does not obviously fall.

## Closures, 12-07 22:34Z – 12-08 08:13Z (all FAMILY CERTIFIED BY TREE; table in `../ledger/cube-tree-closures.tsv`)

| family | vertices | leaves | solve CPU | whole runs that had left it open |
|---|---|---|---|---|
| d141 (Z141 doubled) | 282 | 16,384 | 9.74 h | 2 h, 12 h lex, 24 h plain |
| cay140-5 (group 5 of order 140 + ∞) | 282 | 16,384 | 2.77 h | 4 h lex, 12 h plain |
| d141i (Z141 + ∞) | 284 | 16,384 | 3.53 h | 12 h lex, 24 h plain |
| semi142 (Z142) | 284 | 16,384 | 0.35 h | 4 h lex, 24 h plain |
| semi142i (Z142 + ∞) | 286 | 16,384 | 0.47 h | 4 h lex, 24 h plain |
| semi143 (Z143) | 286 | 16,384 | 8.1 h | 4 h lex, 24 h plain |
| y720_180-80-20_f2_a19 (wave 3) | 282 | 1,024 | 100 s | 30 s, then 300 s |
| y124_124-124-31_f3_a5 (wave 3) | 282 | 1,024 | 72 s | 30 s, then 300 s |
| y720_180-80-20_f2_a91 (wave 3) | 282 | 1,063 (depth 10–14) | 5.7 h | 30 s, then 300 s |
| y560_140-112-28_f2_a251 (wave 3) | 282 | 1,024 | 0.78 h | 30 s, then 300 s |
| y168_168-84-28_f2_a13 (wave 3) | 282 | 1,027 (depth 10–12) | 0.97 h | 30 s, then 300 s |
| y105_105-105-35-35_f2_a16 (wave 3) | 282 | 1,024 | 449 s | 30 s, then 300 s |
| y160_160-80-40_f2_a111 (wave 3) | 282 | 1,024 | 0.29 h | 30 s, then 300 s |

## The wave-3 families at 282: triage and cheap trees (from 12-07 21:5xZ)

**Triage** (`a3/triage.sh`, results in `a3/triage.tsv`). Each of the 553 families open after 300 s gets 10 random
depth-14 lex cubes, a 30 s cap each, and parts by size; the 300 s pass kept no certificates.
- **At 12-08 05:18Z, 387 were priced:**
  - 86 closed all 10 sampled cases, 79 of them estimated under 15 CPU-h;
  - 301 had at least one case open at 30 s, so only a lower bound.
- **At 08:31Z, 543 were priced:** 138 closed all 10 sampled cases (126 estimated under 15 CPU-h, the ytrees queue);
  405 are lower bounds.
- **Estimate against actual solve CPU, for the 7 trees closed by 08:13Z:** 0.27 against 0.03 CPU-h, 0.28 against
  0.02, 0.60 against 5.7 (a91), 0.98 against 0.78, 1.06 against 0.97, 0.33 against 0.12, and 0.62 against 0.29. The
  estimate is 2^14 × the mean sampled case, start-up included, so cheap families come in under it unless a hard
  corner hides from the sample.

**Cheap trees** (`a3/ytrees.py LANES DEPTH MAXEST`, verdicts in `a3/ytrees.tsv`, 6 lanes).
- Each round takes the cheapest unclaimed family whose sampled cases all closed, and runs a **depth-10** lex tree.
- **Why depth 10:** at depth 14 the start-up of 16,384 solver processes (about 0.5 CPU-s each, 2–4 CPU-h) would
  dwarf the real work.
- **The first two families closed in about 2 minutes each.**

**A lesson: triage misses hard corners.**
- y720_180-80-20_f2_a91 was priced at 0.6 CPU-h, because all 10 sampled cases were trivial.
- In its tree, 12 depth-10 cases hit the 1 h cap (about 1,480 CPU-s each, 311k–315k clauses). They were re-split to
  depth 12 and 14, where they close in seconds. The safety net worked, at about 5 extra CPU-h.
- **So triage gives a ranking, not a budget.** Lex concentrates the work in a corner that a 10-case sample usually
  misses, so a cheap estimate is a lower guide.

## Containment among the wave-3 282 families: no free closures (12-08 08:5xZ)

A wave-3 family `y{N}_{sizes}[_f{f}]_a{a}` is the set of colourings invariant under G = <translation, x → a·x>. If
<b> ⊆ <a> in Z_N^*, then G_b ≤ G_a, so Fam(a) ⊆ Fam(b) on the same labelling. So a closed family on the same
base would close every open one whose multiplier subgroup contains its own. `a3/ycontain.py` checks this:
- It reads the 175,621 certified y-names in every `*.check` under `results/` (`a3/y-certified-20261208.txt.gz`).
- 3,243 of them are plain families at 282, on 162 bases.
- **No open family lies inside a closed one.** A superset has more parts, and these were not the ones that closed.
- **Among the open ones, 3 contain others:**
  - y336_168-112_f2_a169 contains 6;
  - y1680_140-80-60_f2_a841 contains 6;
  - y400_200-80_f2_a201 contains 4.

  Closing one of the 3 would close its set of 5–7. But they are the bases' largest families (175–197 parts, 10 of 10
  sampled cases open, at least 55–64 CPU-h), so it does not change the order.

## Base families of wave 3 (12-08 08:4x–09:2xZ): the top base is too dear; the members win

- **What a base is.** A wave-3 family `y{N}_{sizes}_f{f}_a{a}` is one slice of its pure Z_N base `..._a1`. The base
  contains every slice, and by restriction their fixed-point siblings.
  - `a3/basefam.py` built the 72 bases at 282. It checked all 546 open members from their files (the first
    generator is the base's translation, and every member part is a union of base parts); wrong bases fail.
  - Together the bases cover 1,473 open families at 282–284.
- **30 s triage** (`a3/triage-base.sh`, `a3/triage-base.tsv`). Most bases had 0 of 10 cases closed at 30 s wall, about
  13 CPU-s under this load. The two y240 bases were the exceptions, at 5 of 10.
- **Reopen at 1,800 s** (`a3/reopen-base.sh`). The top base, y1680_140-80-60_f2_a1 (207 parts, 107 open families),
  had its first 4 reopened cases all hit the cap at about 770 CPU-s, still open with 213k–436k clauses.
  - So it costs at least 16,384 × 770 s ≈ 3,500 CPU-h, against at least 1,196 CPU-h of triage prices for its
    37 members at 282.
  - It was stopped at 09:22Z, and the y840_140-120-20_f2_a1 reopen with it.
- **Why the members win.** A base has 2^8 or more times the colourings of its largest member. Lex over Z_N^* does
  not win that back here.
  - Closing the 282 members also closes the 283 and 284 siblings by restriction. The 546 open 282 members carry
    927 open siblings, so the 119 queued member trees are worth about 311 closures.
- **The most promising base,** y240_240-40_f2_a1 (185 parts, 45 open families, 5 of 10 cases closed at 30 s), has a
  depth-14 tree on 6 lanes from 09:01Z.
  - Its 262 lex-trivial cubes closed in 30 s. The first 6 hard ones had run 21 min each (about 8 CPU-min) by 09:22Z.
  - Verdict when they resolve.

## The re-split cap: 120 s, not 3,600 s, for wave-3 member trees (12-08 09:2x–09:5xZ, `a3/capab/`)

**The finding.** In the 8 finished depth-10 member trees, 73% of the solve CPU (6.37 of 8.67 CPU-h) went to 15 cases
that hit the 3,600 s wall cap. Under this load that is about 1,500 CPU-s each. Their 54 re-split children then took
108 CPU-s in all, about 2 s each. The cap was buying nothing: past a minute or so, a case is better split than ground.

**The A/B** (`capab/run.sh`): y720_180-80-20_f2_a91 rerun with everything the same (depth 10, 2-part splits, parts
by size, the same binary, every leaf certified) except the cap.

| cap | solve CPU | leaves | splits | CPU in capped cases | verdict |
|---|---|---|---|---|---|
| 3,600 s | 5.693 h | 1,063 | 13 | 5.472 h | FAMILY CERTIFIED BY TREE |
| **120 s** | **0.292 h** | 1,066 | 14 | 0.151 h | FAMILY CERTIFIED BY TREE (the check took about 2 min) |

That is **19.5× less solve CPU**, and smaller leaves also make the check cheaper.

**Applied at 09:51Z:**
- `a3/ytrees2.py` (ytrees.py and ytreesr.py with a cap argument and `--max-nodes 65536`) runs both member queues
  at cap 120.
- The two member trees in flight were stopped, their pending cases' caps rewritten to 120, and resumed
  (`a3/yresume2.sh`). The cap only decides when a case is split, never what is certified.

**Not for every family.** The z282_h4_p95 test (`capab/z282sub.sh`: 10 sampled cubes the tree has not reached, whose
CPU is known) behaves differently at cap 30.
- Its cubes are uniformly moderate (50–500 CPU-s of real work, not a heavy tail). Splitting fragments them: after
  15 min there were 326 nodes at depth up to 20, 1,059 CPU-s spent, and no root finished, against 2,066 s for the 10
  in the sample.
- z282 keeps the 3,600 s cap. **The rule:** a low cap pays where the case costs are heavy-tailed (wave-3 members),
  not where every case is genuinely hard.

**A latent limit, also fixed.** `cube_tree.py`'s `--max-nodes` defaults to 4,096, below a depth-14 tree's 16,384
starting cases. So `treef.sh` trees could never re-split, and a capped case would end OPEN.
- Pass `"--max-nodes 65536"` as treef.sh's 6th argument; the y240 base tree now does.
- z282_h4_p95 has had no capped case yet (its largest is 1,420 CPU-s), but it must get the same flag when next
  resumed.

## Leaf-check chunks sized to the lanes (12-08 11:5xZ; `scripts/cube_tree.py` md5 c440d8dc…, M1 the same)

- **The problem.** A member tree's ~1,030 leaves went to `check_perm_cert_cube.py --batch` in chunks of 200, so
  6 chunks for 6 jobs. The tail was one process checking its last 200 leaves for about 20 minutes, while the
  runner's other lanes idled (y168_168-84-28_f2_a125: solved 11:06–11:22Z, then 20 min or more of single-process
  checking). The CPU went to other jobs, but the cheapest closures moved half as fast.
- **The change.** `check_chunk_size(n_leaves, jobs, chunk)`: an explicit chunk is kept, and auto (the default now)
  aims at about 4 chunks per job, between 25 and 200 leaves. So it is never coarser than the old 200: 1,027 leaves
  on 6 jobs give chunks of 43, and 16,384 leaves keep 200.
- **The tests** (`scripts/test_cube_tree.py`, 30 with `--slow`):
  - 4 unit tests of the size;
  - a solver test that a finished tree's verdict is identical with one leaf per chunk, auto chunks and a single
    chunk, and that a truncated leaf certificate is rejected under all three.

  A mutant that drops the last partial chunk fails that test. The change was staged in `scripts-staging-20261208/`
  and the full suite passed there before an atomic swap; backups are `*.bak-20261208-prechunk`.
- **Measured:**
  - y168_168-84-28_f2_a125 (old chunks) solved in 16 min, then checked for **38 min**;
  - y168_168-84-28_f2_a97 (new code, 24 chunks) solved in 8 min, then checked for **4 min**.

  The forward runner now turns a family around in about a quarter of the time.

## Base families, final for now (12-08 12:28Z): they fragment at both caps; stopped, resumable

- **Long cap, no re-split:** y1680_140-80-60_f2_a1's 4 reopened cases ran 770 CPU-s each at 1,800 s wall and stayed
  open (213k–436k clauses).
- **Short cap, with re-splits:** y240_240-40_f2_a1 at cap 120 (`tree14-y240_240-40_f2_a1`, 6 lanes, 09:52–12:28Z).
  After its 262 lex-trivial roots it split about 93% of the non-trivial ones (401 of about 430), at about 44 CPU-s
  each.
- **The children, run early** (`capab/y240base-kids40`: the 40 pending children of its first 10 split roots):
  - half closed at once (lex), and half split again;
  - by 20 minutes, 128 nodes down to depth 20 had taken 879 CPU-s, with no sign of closing.
  - That is z282's fragmenting regime, not a91's, where the children closed in 2 s.
- **So a base costs hundreds of CPU-h or more,** against its members, which also close the 283/284 siblings by
  restriction. The base tree was stopped at 12:28Z with its state saved (5.2 CPU-h spent), resumable if the members
  turn out dearer.
- **Open question:** do the lower-bound members fragment too? An A/B on y336_168-112_f2_a85 (`capab/a85ab.sh`) runs
  the 32 children of 8 split roots at cap 120 (A) against the same 8 roots whole at cap 3,600 (B).

## The lower-bound members are genuinely hard: a85 (12-08 12:3x–13:2xZ, `capab/a85*`)

- **y336_168-112_f2_a85** has the lowest triage bound of the 412 lower-bound families (9 of 10 sampled cases closed
  at 30 s; bound 6.4 CPU-h). Its depth-10 tree at cap 120 splits **about 54% of its roots, evenly across the ids**
  (45–60% in every block of 128). So it is hard everywhere, not just in a red corner.
- **The A/B on 8 of its split roots:**

| variant | what | CPU |
|---|---|---|
| A | the 32 children at cap 120, re-split to depth 20 | 3,986 s, plus the 8 parents' 362 s capped = **about 540 per root**; 224 leaves, 64 splits |
| B | the same 8 roots whole at cap 3,600 | none of the first 4 closed in 49 min (more than 1,030 CPU-s each); stopped |

- **So the low cap is still right,** but a85 projects to about **80 CPU-h**: 1,024 × 0.54 split roots × 540 s, plus
  cheap roots. That is 12× its triage bound.
- **Why the bound misled.** About 10% of its depth-14 cubes are hard, each about 270 CPU-s with its fragments. Triage
  counted them at 30 s. Families with more open cases in triage will be dearer still.
- **The budget consequence.**
  - At the old cap the 412 lower-bound families looked like 14k CPU-h of bounds. Measured, the easiest of them is
    about 80 CPU-h, so the queue is likely well over 20k CPU-h, beyond this plan's budget.
  - Each one closed still closes its 283/284 siblings, at about 27 CPU-h per family closed, which is better than
    z282's roughly 350.
- **One more lever under test:** 72% of A's CPU went to capped attempts (64 splits × about 45 s). A reruns at cap 30
  (`capab/a85-kids32-cap30`).

## Extended lex symmetries plus cap 30: 3× on the hard members (12-08 13:2x–14:2xZ, `capab/a85*`)

**The missing symmetries.**
- Shifting one copy against the others normalises the translation group. For many multipliers it also maps a
  member's parts to parts, so it is a genuine symmetry of the K8 problem on the family. Any vertex permutation that
  maps parts to parts preserves both the family and K8-freeness.
- The wave-3 lex group used only the uniform multipliers Z_N^* and the fixed-point swaps.
- **For y336_168-112_f2_a85, one extra generator (copy 2 shifted by 2) grows the lex group from 48 to 1,344.**
- `perm_families.mixed_syms(..., relative=True)` adds, per copy after the first, the smallest part-preserving shift.
  The valid shifts form a subgroup of Z_q, so it generates them all.
- Opt-in, so existing family files and their certificates are untouched.

**The A/B** (the same 32 hard children of 8 a85 roots, same cubes and labelling):

| variant | cap | lex symmetries used | solve CPU |
|---|---|---|---|
| A (the ytrees2 configuration) | 120 | 48 | 3,986 s |
| A30 | 30 | 48 | 1,855 s, 1 cube OPEN at depth 24 |
| Ax | 120 | 256 of 1,344 | 2,545 s |
| **Ax30** | **30** | **256 of 1,344** | **1,327 s (3.0× less), depth 22, nothing open** |
| Ax30L | 30 | all 1,344 | stopped at 2,085 s with 139 cases left; more lex clauses cost more than they prune |

**Soundness and tests.**
- `scripts/test_perm_families.py` has 18 tests, 6 of them new:
  - the default is unchanged;
  - a base family gets the unit shift;
  - every relative symmetry preserves the edge orbits;
  - the listed shift is the smallest valid one, and divides every valid one;
  - a85's group goes 48 → 1,344;
  - **end to end:** `perm_sat_up` with lex over the extended symmetries returns only good colourings, and exactly
    one in every orbit of the good colourings (symmetries plus the colour swap), against brute force on 5 small
    families. A lex limit of 1 makes that test fail.
- `test_lexleader.py` passes. The certificate checker rebuilds the lex group and rejects any element that splits a
  part.

**Applied 14:19Z.**
- `a3/famx.py` wrote `famx/NAME.txt` for the 534 open members: the same names and generators (checked against
  `mixed_family`), with extended symmetries. 520 of them gained some.
- `a3/ytrees3.py` (ytrees2.py on famx/, cap 30, `--max-depth 30`, trees `ytree10x*-NAME`) runs forward (6 lanes),
  reverse (4) and the lower-bound queue (4).
- a85 is rerun fresh on famx (`a3/yfresh.sh`). Its cap-120 tree, at about 5.5 CPU-h and two thirds of its roots, was
  stopped and kept.
- Trees started on fam/ finish on fam/, because a certificate names its lex count.

**The base trees** (stopped at 12:28Z) could be retried with relative symmetries. For a pure Z_N base every shift is
valid, so the lex group grows by up to the copy size. Not yet tested.

**Base families with the extended symmetries (14:24–14:50Z):** the same 40 children of the y240 base
(`capab/y240basex-kids40`), now with relative-translation lex symmetries at cap 30, still fragmented: 732 nodes, 32
closed, 173 split, 527 pending, at depth 22 after 0.45 CPU-h. Stopped. **The base families stay out of reach**, and
the members are the route.

**Cap 30 on an easy family** (`capab/y840_140-120-20_f2_a379-x-cap120`, 15:0x–15:33Z), with extended symmetries in
both runs:

| a379 | solve CPU | leaves | splits |
|---|---|---|---|
| cap 30 (ytrees3) | 2,749 s | 1,303 | 93 |
| cap 120 | 2,859 s | 1,078 | 18 |

A tie: cap 30 does not hurt an easy family. It adds about 20% more (cheap) leaves to certify and was 2× better on the
hard ones, so **all three runners stay at cap 30**.

**The first results of the new configuration:**
- y560_140-80-40-20_f2_a29, a lower-bound family priced at 7.96+ CPU-h, was CERTIFIED BY TREE in **0.75 CPU-h**;
- y600_120-100-60_f2_a401 (priced at 14.55) finished solving at about 1.2 CPU-h.

So "lower bound" families are not all as hard as a85.

## TREE OPEN at cap 30 under load, and the reopener (12-08 15:59–16:2xZ)

- **What happened.** y600_120-100-60_f2_a401 (reverse runner) ended **exit 2, TREE OPEN, 8 cubes open at depth 30**.
  Each open cube was the end of a chain of 10 splits (depth 10 → 30). Every attempt got only about 9–11 CPU-s, which
  is what a 30 s wall cap buys at load 160. They needed a longer solve, not more splitting.
- **The fix, `a3/yreopen.sh TREEDIR NAME LANES CAP`:** reruns a tree's OPEN cubes at cap CAP with `--max-depth 40`.
  At cap 900 the stuck cubes close in 15–57 CPU-s.
- **`a3/reopener.sh LANES CAP`** (running, 4 lanes, cap 900):
  - every 5 min it reopens one tree whose last `ytrees.tsv` result is exit 2;
  - after 2 reopens it logs "reopener gave up … needs a person";
  - it stops on a zero.
- **A watcher gap.** The run.log monitor did not deliver the 15:59Z exit-2 line, although its filter matches it.
  `a3/tally.py` now prints NEEDS ATTENTION for every family whose last recorded result is not exit 0, so the
  bookkeeping pass catches what a watcher misses.
- **Also 15:59–16:20Z:**
  - CERTIFIED BY TREE: y168_168-56-56_f2_a13 and y336_168-112_f2_a29 (the last fam/ cap-120 tree, finished on its own);
  - a379 rerun at cap 120 with extended symmetries: also FAMILY CERTIFIED BY TREE, an independent second closure that
    agrees.

## Split rates by depth (12-08 20:2xZ): the case for cap growth

| tree | depth 10 | depth 12 | depth 14 |
|---|---|---|---|
| y210_210-35-35_f2_a139 (reverse, priced at 14.3) | 0.50 (513 closed, 511 split) | 0.92 (75, 810) | 3,240 pending |
| y336_168-112_f2_a85 (lower bound) | 0.49 | 0.42 | 0.37 (1,078 pending), then 3,404 pending at depth 16 |

- **y210 is not exploding.** Triage priced its depth-14 cubes at 3.1 s on average. A depth-12 cube needs about
  12 CPU-s, and cap 30 gives about 10 at load 160, so nearly all split once more. The cost is about 2 CPU-h of capped
  attempts, and the depth-14 level should mostly close.
- **a85 converges slowly.** The split rate falls about 0.05 per level.
- **The next A/B: `--cap-growth 2`** (the cap doubles at each re-split level: 30, 60, 120 s …).
  - Children that are only somewhat easier than their parent would then close instead of splitting again.
  - Heavy-tailed families lose nothing, because their children close in seconds.
  - Untested, so the running trees keep growth 1.

**The cap-growth A/B (20:2x–20:50Z), on the same 32 a85 children:** extended symmetries and cap 30 throughout, with
growth 2 against Ax30's growth 1.
- Growth 2 had used **1,992 CPU-s with 9 cases still pending**, against **1,327 in all** for growth 1. It split less
  (42 against 75), but the longer caps at deeper levels went on cubes that one more split would have made trivial.
- Stopped. **Growth stays 1**, and the runners are unchanged. Splitting is cheap and deep cubes get easy fast, so the
  wasted capped attempts in y210 cost less than giving every deeper attempt more time.

## OPEN trees, continued (12-08 22:5xZ)

- **Four of about 15 cap-30 trees have ended OPEN at depth 30:** a401 (8 cubes), a139 (6), a41 (48) and a161 (14).
  The reopener closes them, one at a time.
- **a41's profile.** It splits about 25% of its cases at every depth from 12 to 28. At cap 900, the reopened depth-30
  cubes then mostly closed directly (split rate 0.04; max depth 34; 7.6 CPU-h in all).
- **The hidden cost.** After a reopen, the check re-certifies every leaf, not just the new ones: a41's 3,199 leaves
  are certified twice. With about a quarter of trees reopened, that is roughly 6% overhead.
- **Next restart of the runners: `--max-depth 40`.** With a split rate near 0.25 per level, 5 more levels leave about
  0.1% of chains open, so few trees need a reopen. (Not done mid-run: the runners hard-code 30, and restarting them
  orphans their current trees.)
- **A possible later optimisation:** cache per-leaf verdicts (keyed by the certificate's checksum), so a reopen
  certifies only new leaves. Not done: it touches the trust anchor and needs its own tests.
- **y210_210-35-35_f2_a139 converges.** Its depth-14 level splits about 30% (67 closed, 29 split so far), against 92%
  at depth 12.

## Round-robin leaf-check chunks (12-09 01:0xZ; `scripts/cube_tree.py` md5 8d731bb1…, M1 the same)

- **The problem.** After a41's reopen, its check ran for over two hours, the last hour as one process. Chunks were
  contiguous id ranges, and the expensive leaves (the reopened cases, the deepest splits) all have the highest ids, so
  they landed together in the final chunk, at about 20 s per leaf.
- **The change.** `chunk_leaves(leaves, size)` deals the leaves round-robin into ceil(n/size) chunks of at most `size`.
  Every leaf is still in exactly one chunk, and each leaf's verdict is still required.
- **The tests** (32 with `--slow`):
  - interleaving;
  - partitioning across sizes 0–3,199 and chunk sizes 1–200;
  - the existing verdict-invariance test across chunkings.

  A mutant that drops a chunk fails. Staged in `scripts-staging-20261209/` and swapped atomically; backups are
  `*.bak-20261209-prestride`.

**Fragmentation A/B on y210 (12-09 03:25–03:30Z, `capab/y210-d16-c30` and `-c300`):** 16 random pending depth-16
cases of y210_210-35-35_f2_a139.
- At cap 300 all 16 closed directly in **115 CPU-s** (about 7 s each). At cap 30 three split, for **142 CPU-s**.
- So y210's deep cases are cheap and the tree converges. Its 92% split rate at depth 12 was cap 30 falling just short
  of about 12 CPU-s cases.
- A longer cap saves about 20% at this depth. a85's A/B went 2× the other way at depth 12, so the best cap depends on
  the family and the depth.
- The runners keep cap 30 (no churn for 20%). **A depth-aware cap is a candidate for the next runner version:** cap 30
  at depth 10–12 and about 120–300 below, to be A/B'd on both families first.

**a85 is paused by agreement (12-09 04:1xZ).** y336_168-112_f2_a85 (state saved in
`a3/ytree10xb-y336_168-112_f2_a85/`, 10.2 CPU-h; it projects to 40–60) resumes when the cheaper lower-bound families
thin out. Finished lower-bound families so far cost 0.75–6 CPU-h each.

**To resume, it must stay on its famx file.** `yresume2.sh` reads `fam/`, which has different lex symmetries; its new
leaves would then mismatch and be rejected at the check. The command, from single-flip-check/:

```
python3 -u scripts/cube_tree.py run results/cube-tree/a3/famx/y336_168-112_f2_a85.txt \
  results/cube-tree/a3/ytree10xb-y336_168-112_f2_a85 --bin perm-sat-up/bin/perm_sat_up-20261207D --k 8 --cap 30 \
  --lanes 4 --k0 10 --split 2 --max-nodes 65536 --max-depth 40 --prior results/cube-tree/a3/empty.cert \
  --certroot $RAMSEY_SCRATCH/cube-tree/a3/ytree10xb-y336_168-112_f2_a85 \
  >> results/cube-tree/a3/ytree10xb-y336_168-112_f2_a85.log 2>&1
```

Then append its end line to `a3/ytrees.tsv`, as `yfresh.sh` does.

## Split 3 vs split 2, and a per-family budget (12-09 05:56–06:38Z)

**The split A/B** (16 random pending depth-14 cases of y440_220-40-20_f2_a351, cap 30; `capab/a351ab.sh`):

| split | solve CPU | splits | leaves |
|---|---|---|---|
| 2 | 2,730 s | 108 | 340 |
| 3 | 2,391 s (−12%) | 62 | 450 (+32%) |

The extra leaves cost roughly the saved CPU again at certification, so **splitting stays at 2**.

**What the A/B also showed:** a351's pending cases cost about 160 CPU-s each with their subtrees, and it had about
8,000 pending, so it projects past 100 CPU-h. Together with a85, that makes the cost per family heavy-tailed too.

**`a3/ytrees5.py LANES DEPTH MAXEST CAP --budget CPU_H [--reverse M | --lb] [--nth K]`** (production from 06:37Z,
budget 12 CPU-h, `--max-depth 40`):
- every 60 s it sums the tree's solve CPU from its atomically saved nodes.json;
- past the budget it pauses the tree (SIGTERM, state saved) and records exit field `B` ("deferred at budget") in
  `ytrees.tsv`, then moves on;
- tested in a scratch copy (`results/cube-tree/a3test/`): with a 36 s budget it paused at 127 CPU-s, the overshoot
  being one 60 s poll, recorded `B`, and moved on.
- `tally.py` lists `DEFERRED` separately from NEEDS ATTENTION.

**Deferred at the switch** (states saved; for a later deferred pass, each resumed on its own famx file):

| family | solve CPU so far |
|---|---|
| y660_220-60_f2_a131 | 11.5 CPU-h |
| y210_210-35-35_f2_a139 | 19.0 |
| y360_180-60-40_f2_a199 | 6.0 |
| y440_220-40-20_f2_a351 | 12.4 |
| y336_168-112_f2_a85 | 10.2 |

The total is 59 CPU-h of saved work.

**An incident in the switch.** A zsh loop (`set -- $pair` does not word-split in zsh) appended 5 malformed lines to
`ytrees.tsv`. They were replaced from Python (backup `ytrees.tsv.bak-20261209-0637`) before any runner read the file.

## Certification policy (12-12): a 5% sample by default
- `scripts/cert-policy.txt` (here and on the M1, in `~/ramsey-sat/lexkit/scripts/`) holds `sample 0.05`.
- `cube_tree.py check`, including the check at the end of every run, follows it unless given `--sample-frac` or
  `--full`. The sample is seeded by the family name.
- **Verdicts:**
  - a passed sample check ends the tree log with `SAMPLE CHECK: ...`, meaning solved and 5% sample-certified, not
    certified;
  - only `--full` gives `FAMILY CERTIFIED BY TREE`.
- **Ledgers:** sample-only trees are in [`results/ledger/cube-tree-sampled.tsv`](../../ledgers/cube-tree-sampled.tsv); certified ones in
  `cube-tree-closures.tsv`.
- **To certify fully later:** `python3 scripts/cube_tree.py check FAMILY TREE_DIR --k 8 --jobs J --certroot DIR --full`
  (append the output to the tree's log).
- **Compression (12-12):** after a passed sample check, `results/ledger/compress_sampled.py` (in bookkeep.sh) gzips
  all the tree's certificates and deletes nothing. Before a later `check --full`, run
  `find CERTROOT -name '*.cert.gz' -exec gunzip {} +`; the check refuses compressed certificates and prints that
  command.

## An evidence-based budget: ytrees6 (12-13 20:42Z)

**Why.** The four lower-bound runners (`ytrees5.py --lb`) had started 76 trees by 20:30Z: 51 closed (median 3.8 CPU-h;
36 under 6 h, 7 at 6–9 h, 8 at 9–12 h), 21 parked at the 12 CPU-h budget, 4 running. Two things were wasted:
- **Trees that could not finish still ran to 12 CPU-h.** At 20:30Z, three of the four running trees had more pending
  pieces than the rest of their budget could process even if nothing split again.
- **Nearly-done parked trees waited behind the whole queue** (297 families, triage lower bounds 17.5–59 CPU-h), and
  the deferred pass was set to wait until that queue thinned out.

**Pending share is the wrong guide; the frontier split rate is the right one.** A branching-process estimate of the
CPU left (`a3/tree_est.py DIR...`): each pending piece at depth k costs `cost / (1 − b·p)`, with p the split rate and
cost the mean piece CPU over the deepest processed levels at or above k (pooled to 60 pieces), and b = 4 children per
split. It is infinite when b·p ≥ 0.95, meaning the frontier still splits about as fast as it closes.

| parked tree | pending share | split rate at its frontier | estimate left |
|---|---|---|---|
| y186_186-93_f3_a125 | 9% | 18–27% | infinite |
| y210_210-70_f2_a41 | 15% | 20% | 6.7 CPU-h |
| y186_186-62-31_f3_a61 | 18% | 9% | 2.4 CPU-h |

Over all 34 parked trees on the M4 at 20:35Z, 8 had a finite estimate of 1.2–15.1 CPU-h (6.7 CPU-h per closure on
average). 24 were infinite. Fresh lower-bound trees have cost about 11 CPU-h per closure (570 CPU-h for 51).

**The early-park rule, backtested** (`a3/park_backtest.py`). It replays all 182 lex trees (`ytree10x*`) in node-id
order (about the processing order) and asks at every 0.25 CPU-h whether a rule would park.

| rule (from 3 CPU-h used) | within-budget closures it would defer (of 132) | CPU-h saved on the 37 parked trees |
|---|---|---|
| **R1:** used + floor > budget, floor = 0.8 × mean closed-piece CPU per pending piece (no splits) | **0** | **136** (fires at a median of 7.3 CPU-h) |
| R2: as R1, counting one generation of splits | 4 (26 CPU-h left in them) | 292 |
| R3: model estimate > 2 budgets | 18 | 314 |

All three also flag the 13 closures that needed more than 12 CPU-h, which today's budget parks anyway. **R1 is the
one in production:** it loses nothing the 12 CPU-h budget would have closed. A deferred closure is not lost work
either, since a parked tree keeps its state.

**`a3/ytrees6.py LANES DEPTH MAXEST CAP --budget CPU_H [--lb] [--nth K] [--resume D1,D2,...] [--dry]`**
(9bc305d9…): `ytrees5.py` with four changes. Folder names, `ytrees.tsv` rows and log lines are as before, with the
prefix `ytree6`.
- **R1 early park:** every 60 s, from 3 CPU-h used. The `B` row says why ("N pending pieces need >= X CPU-h, Y left
  …; parking early").
- **One extension:** a tree that reaches the budget (or trips R1) with an estimate of at most 3 CPU-h left gets one
  extension, to used + max(1, 2 × estimate).
- **`--resume`:** tree directories resumed before any fresh family. An interrupted tree keeps the normal budget. A
  parked one resumes only with a finite estimate, with budget used + min(budget, max(4, 2 × estimate)).
- **R4 (added 20:55Z):** a tree resumed from parking, or extended, on a finite estimate is parked again when its
  estimate stays infinite for 5 checks after at least 1 CPU-h of its extra budget.
  - A parked tree whose estimate is infinite at resume is skipped, and gets a `B` row.
  - Control flow tested with a fake tree process (resumed, extended, R1, normal closes): all 5 cases pass.
- `--dry` prints the plan and runs nothing.

**The switch (20:41–20:42Z).** The four `ytrees5.py` runners' trees were stopped by SIGTERM (state saved), and four
`ytrees6.py` runners started with the same lanes and `--nth`.
- **R1 parked three trees** (recorded `B` by hand, with the reason):
  - y240_240-20-20_f2_a31: 3,565 pending need ≥ 7.4 CPU-h, 4.7 left;
  - y588_196-84_f2_a97: 3,943 need ≥ 6.0, 4.1 left;
  - y248_248-31_f3_a185: 743 need ≥ 1.5, 0.6 left.
- **y200_200-40-20-20_f2_a99** (4.8 CPU-h, R1 not tripped) resumed under xb2 with its normal budget.
- **The eight finite-estimate parked trees resume first:**

| runner (lanes) | resumes, in order (estimate left → budget) |
|---|---|
| xb3 (6) | y336_168-112_f2_a113 (1.2 → 16.1), y440_220-40-20_f2_a241 (3.1 → 18.2), y440_220-40-20_f2_a89 (6.8 → 24.1), y210_210-70_f2_a29 (15.1 → 24.0) |
| xb (4) | y186_186-62-31_f3_a61 (2.4 → 16.9), y224_224-28-28_f2_a15 (6.5 → 24.0) |
| xb1 (4) | y210_210-70_f2_a41 (6.7 → 24.0), y360_180-60-40_f2_a289 (11.9 → 24.0) |

**To check:** compare each resumed tree's actual CPU with its estimate. That is the first prospective test of the
model; the backtest only tested R1.

**First prospective result, and R4 (20:52–20:56Z).**
- **y210_210-70_f2_a41 was resumed on a 6.7 CPU-h estimate,** taken from its depth-16 split rate (20%, 732
  pieces).
  - Its first 128 depth-18 pieces split 37% of the time, so the estimate went infinite.
  - R1 alone would have let it run about 8.7 CPU-h more.
  - The runners were restarted on the R4 code at 20:56Z (trees stopped cleanly and resumed). a41 was skipped at
    resume and recorded `B` (R4).
- **a113 and a61 held:** 1.2 → 0.7 and 2.4 → 2.7 CPU-h left after about 0.6 CPU-h each.
- **`tally.py`:** a family claimed again after its last result (a resume) now counts as running, not as
  NEEDS ATTENTION or DEFERRED.

**Resume and early-park results, as they land** (estimate when resumed or parked vs what happened):

| tree | event | estimate | actual |
|---|---|---|---|
| y336_168-112_f2_a113 | resumed at 12.07 CPU-h, closed 21:10Z (5% check, 4,636 leaves) | 1.2 CPU-h left | 1.43 CPU-h (+19%) |
| y210_210-70_f2_a41 | resumed at 12.0, re-parked at 12.6 by R4 | 6.7 left | infinite after 128 depth-18 pieces |
| y200_200-40-20-20_f2_a99 | parked by R1 at 21:22Z, about 6.5 CPU-h (first automatic R1) | — | 2,393 pending need ≥ 5.5 CPU-h, 5.5 left |
| y360_180-60-40_f2_a289 | resumed at 12.0, closed 21:45Z (3,949 leaves) | 11.9 left | 1.96 CPU-h (6× under) |
| y440_220-40-20_f2_a241 | resumed at 12.0, closed 21:49Z (5,929 leaves) | 3.1 left | 2.33 CPU-h (−25%) |
| y186_186-62-31_f3_a61 | resumed at 12.0, closed 21:54Z (4,783 leaves) | 2.4 left | 2.89 CPU-h (+20%) |
| y440_220-40-20_f2_a89 | resumed at 12.07, closed 12-14 00:02Z (5,836 leaves) | 6.8 left | 8.72 CPU-h (+28%; the estimate rose to 12.4 midway, then fell) |
| y224_224-28-28_f2_a15 | resumed at 12.0, closed 12-14 00:11Z (6,865 leaves) | 6.5 left | 5.91 CPU-h (−9%) |
| y210_210-70_f2_a29 | resumed at 12.0, re-parked by R4 at 12-14 00:58Z | 15.1 left | infinite after 3.6 CPU-h (949 pending) |

- **`compress_sampled.py` fix (21:2xZ):** its busy check matched any process naming the tree, including a
  runner's `--resume` list. Such a tree stayed uncompressed for the runner's lifetime.
  - It now matches the tree's PATH (`/{tree}` followed by `/`, a space or the end).
  - A running tree still counts as busy (9 processes on a61).
  - a113's 5,840 certificates were then gzipped (3.8 → 1.1 GB).

**After the first 5 resumes (21:54Z):**
- **4 closures for 9.2 CPU-h** (including a41's 0.6 before R4), about 2.3 CPU-h each against about 11 for a fresh
  lower-bound tree.
- **The estimate is good to about ±25% when it is small** (a113, a241, a61).
- **It can be pessimistic by 6×** (a289). The model assumes the frontier split rate persists at deeper levels, but
  it usually falls with depth (a61: 39 → 27 → 15 → 9%). a41's rose (20 → 37%).
- **So some of the 24 parked trees rated infinite may be cheaper than they look.** A depth-trend estimate is worth
  testing once more resumes are in.
- **12-14 00:11Z:** 6 closures for 23.8 CPU-h, about 4.0 each. y210_210-70_f2_a29 (15.1 left) is the last of the
  eight still running.

**The first deferred pass is done (12-14 00:58Z).**
- 8 resumes gave 6 closures and 2 R4 re-parks: 27.4 CPU-h in all, about 4.6 per closure against about 11 for a fresh
  tree.
- Re-ranking the 31 parked trees leaves 2 with finite estimates, at 96 and 201 CPU-h, so none is worth resuming now.
- R1 has parked 6 trees, saving about 22 CPU-h:
  - 3 at the switch (a31, a97, a185: 9.4 CPU-h);
  - 3 automatically (a99 at 21:22Z, a181 at 00:30Z, a351 at 00:55Z: 5.5 + 4.6 + 2.4).

**Is a depth-trend estimate better? No** (`a3/est_backtest.py`, 12-14).
- **Method.** Every closed lex tree is replayed in node order to a cut and its remainder estimated from the prefix.
  Two estimates are compared:
  - **frontier:** `tree_est.py`;
  - **trend:** logit of the split rate fitted linearly against depth, weighted by pieces per level, then expanded down
    to depth 40.

| cut | frontier | trend |
|---|---|---|
| 12 CPU-h (19 trees that closed later: the resume decision) | 2 infinite; 13 of 17 finite within 2×, median error 1.22× | 0 infinite; 11 of 19 within 2×, median 1.88×, with blow-ups (8,605 and 634,694 CPU-h for trees that needed 12.1 and 8.8) |
| 50% of the total (85 trees) | 34 infinite; 30 of 51 within 2×, median 1.64× | 27 of 85 within 2×, median 20× |

- **Verdict: keep the frontier estimate.**
  - The linear trend explodes whenever the fitted slope is positive.
  - "Infinite" under the frontier estimate means expensive rather than impossible: the 2 such trees at the 12 CPU-h
    cut closed after 13.0 and 26.3 CPU-h more.
- **Still open:** a trend clamped to non-increasing split rates. It would help only trees like a289, whose rates fall
  with depth.
