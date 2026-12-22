# Completion uniqueness for Paley(281) − 0

> **Finished** · 2026-10-10 to 2026-10-11 · [Paley(281) and its neighbourhood](README.md) · [Home](../../README.md)
>
> **In short:** All 1,182 symmetry-reduced cases are UNSAT (260 core-hours): the quadratic-residue row is the only K8-free completion of Paley(281) minus a vertex, so Paley(281) has no one-vertex extension. The symmetric cases have checked proofs; the unrestricted case does not yet.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

Follows the "Reframing" section of [`2026-10-08-two-vertex-extension-sat.md`](2026-10-08-two-vertex-extensions.md).

**The question.** Let C = Paley(281) − 0, the 280-vertex core. A row A ⊆ C is a **completion**
when C + x, with x red to exactly A, has no monochromatic K8. Equivalently, no red K7 of C lies
inside A and no blue K7 of C lies inside B = C ∖ A. QR, vertex 0's own row, is one. **Is it the only
one?**

**Why it matters.** If QR is the unique completion:
- **Paley(281) has no one-vertex mono-K8-free extension.** For an extension y, C + y must be
  K8-free, so A_y ∩ C is a completion. It would have to be QR, which makes y a twin of vertex 0,
  and the 0–y edge then closes a K8 in either colour: QR contains red K6s and NQR blue K6s.
- **"Paley(281) − v + two vertices" is impossible**, with no symmetry assumed: both new rows would
  be QR, and the same twin argument applies.

If QR is not unique, the other completion is a new 281-vertex mono-K8-free colouring, C + x with
x ≠ vertex 0.

## Tooling

- **`k7free compl p r h out`** writes the CNF "a completion other than QR":
  - one variable per orbit of the order-h residue subgroup (h = 1: every row), plus an unused
    dummy, so that `symmetry_break.py` applies unchanged;
  - clauses: red K_r of C inside A gives (¬a…), and blue K_r inside B gives (a…);
  - plus the one clause A ≠ QR. Each orbit lies inside QR or inside NQR, since H ≤ QR.
- **`k7free complverify p r h model`** rebuilds C + x and searches it directly for a mono K_(r+1).
  It also rejects the row QR itself.
- **`scripts/test_completion_uniqueness.py`:**
  - turns every orbit assignment, for P5, P13, P17, P29, P37 and P41 (all small enough to
    enumerate), r ∈ {ω, ω+1}, into the actual graph, searches it with an independent clique search,
    and requires agreement with the CNF;
  - checks the solver verdicts and `complverify`;
  - **Ramsey ground truth:** R(3,3) = 6 and R(4,4) = 18 make Paley(5) and Paley(17) the unique
    critical colourings, so their completions must be unique, and they are;
  - **mutation-tested:** dropping the blue clauses, dropping A ≠ QR, and letting `complverify`
    accept QR are each caught.
- **Symmetry.** Every t ∈ GF(p)* maps completions to completions and fixes QR: residues are
  automorphisms of C, and non-residues map C to its complement, compensated by swapping every
  colour. So A ≠ QR is invariant, and lex-leader symmetry breaking applies as in the swap work.
  `symmetry_break.py checkbig` confirms the action on the full 5,830,721-clause P281 CNF.
- **`symmetry_break.py cubes OUT P H K noe`.** The cube design without e: lex order [S, rest, dummy].
  K may contain non-residues, which act on S as complemented rotations, and the cube decides those
  comparisons too.
  - `test_symmetry_break.py` gained 11 completion cases, with K in the residues, mixed, or the
    whole group, and requires more than 5 of them satisfiable.
  - A mutant that ignores the complement is caught.

## The ladder: is the completion of Paley(p) − 0 unique?

`scripts/completion_ladder.py`, r = ω(Paley(p)), h = 1, natural-order symmetry breaking, one
CaDiCaL each (`results/completion-uniqueness/ladder.jsonl`):

| p | ω | completion | solve |
|---|---|---|---|
| 5, 13, 17, 29, 37 | 2–4 | **unique** | 0.0 s |
| 41 | 5 | another exists (verified) | 0.0 s |
| 53 | 5 | **unique** | 0.03 s |
| 61 | 5 | another exists (verified) | 0.02 s |
| 73, 89, 101 | 5 | **unique** | ≤ 0.06 s |
| 97 | 6 | **unique** | 268 s |
| 109 | 6 | **unique** | 790 s |
| 113 | 7 | another exists (Paley(113) does extend) | 0.0 s |
| 137 | 7 | _open_: UNKNOWN at 30 min | |

**Reading the ladder:**
- Uniqueness is common but not universal: 41, 61 and 113 have other completions.
- Each unique case also proves that Paley(p) has no one-vertex extension. That includes P109,
  which the 2026-10-03 pilot never ran.
- Difficulty grows steeply with ω: 268 s at P97, 790 s at P109, and over 30 min at P137.

## P281, symmetric completions: none exist, all certified

Rows invariant under the order-h residue subgroup, every h ≥ 2:

| h | 140 | 70 | 35 | 28 | 20 | 14 | 10 | 7 | 5 | 4 | 2 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| vars | 3 | 5 | 9 | 11 | 15 | 21 | 29 | 41 | 57 | 71 | 141 |
| verdict | UNSAT | UNSAT | UNSAT | UNSAT | UNSAT | UNSAT | UNSAT | UNSAT | UNSAT | UNSAT | **UNSAT** |

- **Every one is DRAT-certified on the plain CNF, without symmetry breaking**
  (`scripts/certify_completion.py`, `certify.jsonl`). h = 2: 557 s solve, 29.7 MB proof,
  `s VERIFIED` in 190 s.
- With symmetry breaking, h = 2 solves in 63 s.

**Result: any completion of Paley(281) − 0 other than QR has no nontrivial residue-multiplier
symmetry, in particular not z ↦ −z.** That is stronger than the 2026-10-08 "no symmetric one-vertex
extension": it drops every constraint through vertex 0.

## P281, h = 1: the full question

- **CNF:** 281 variables (280 plus the dummy), 5,830,721 clauses, 171 MB. That is half the swap
  CNF's clauses, with peak memory to be measured.
- **Symmetry breaking:** `compl-p281-r7-h1.sbk14.cnf`. The lex prefix is S = the order-14 residue
  subgroup, with 1,182 canonical cubes (`cnc-p281-k14/cubes.icnf`).
- **Sample** (CaDiCaL, 30-min cap, 10 at once), one cube per difficulty class (L, the longest
  cyclic zero run of the S-part):

| cube | 1150 | 950 | 650 | 350 | 200 | 100 | 45 | 20 | 6 | 0 |
|---|---|---|---|---|---|---|---|---|---|---|
| L | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 10 | 14 |
| CPU s | 9.8 | 213 | > 1,800 | 973 | 808 | 449 | > 1,800 | 1,281 | > 1,800 | > 1,800 |

**P137, as a calibration, turned out harder per cube.** 7,712 cubes from the order-17 subgroup,
proven exhaustive; at a 5-min cap, 8 of 12 were UNKNOWN and 4 solved in 69–111 s.
- Its CNF is tiny (53k clauses), but it is far less constrained per variable than P281's:
  Paley(137) has 26,520 red K7 against Paley(281)'s 2.9M.
- So P137 is not a stepping stone here, and the attack goes straight at P281.

**Projection and launch (2026-10-10 18:41Z).**
- **Cost.** The sample matches the swap run's profile, so the full run is ~400–600 core-hours,
  about 2–3 days.
- **M4:** 11 CaDiCaL workers on all 1,182 cubes in ascending order, hardest first, at a 6 h cap.
- **M1:** 2 Kissat workers (1.42 GB each on this CNF) on the same list descending. Its worker
  containers are stopped again for memory.
- **Sync:** `cnc_sync.py` merges decided rows every 3 min, and each runner skips cubes the other
  has decided.
- **What an answer would mean:**
  - all cubes UNSAT, plus the exhaustiveness check, means **QR is the unique completion**, so
    Paley(281) has no one-vertex extension at all;
  - any SAT cube is a new 281-vertex mono-K8-free colouring, checked by `complverify`.
- **The cubes are exhaustive:** SB CNF ∧ ¬(all 1,182 cubes) is UNSAT (CaDiCaL, 58 s).
- Logs: `results/completion-uniqueness/cnc-p281-k14/` (M4 `conquer.jsonl`, M1 rows synced in).

**Progress log (P281 h=1)**

| time (UTC) | UNSAT | SAT | CPU spent | notes |
|---|---|---|---|---|
| 10-10 22:43 | 278 | 0 | 51.2 core-h | every L ≥ 7 cube done; the M1 cleared all L ≤ 1 from the top (182 cubes) while the M4 took the hard end. `cnc_projection.py --noe` (new flag: these cubes have no e literal, and the first version had measured L on 13 of the 14 bits): ~197 core-h left, about 16 h, ETA around 10-11 15:00Z. L = 3 (338 cubes) has no data yet, and its one sampled cube was over 1,800 s, so it is more likely ~250 core-h and an ETA around 10-11 20:00Z |
| 10-11 02:44 | 490 | 0 | 104.5 core-h | every L ≥ 5 cube done (L = 6: 64/64 at a mean 1,085 s; L = 5: 122/123 at 1,003 s). The M4 is entering L = 4 and the M1 is working down through L = 2. ~159 core-h left, about 13 h, ETA around 10-11 16:00Z. L = 3–4 (561 cubes) is still 1 sample |
| 10-11 06:46 | 662 | 0 | 155.9 core-h | L = 4 is 137/223 at a mean 1,147 s; L = 2 is 209/305 at 263 s. ~142 core-h left, about 12 h, ETA around 10-11 19:00Z. L = 3 (338 cubes) is still unsampled and borrows L = 4's mean |
| 10-11 10:47 | 901 | 0 | 208.2 core-h | **every L ≥ 4 cube done.** L = 3 is 112/338 at a mean 884 s (cheaper than the borrowed L = 4 mean); L = 2 is 250/305. ~60 core-h left, about 5 h, ETA around 10-11 16:00Z |
| 10-11 14:49 | **1,182** | 0 | 260.1 core-h | **complete**: the last cube (835) was UNSAT in 1,083 s |

## Result (2026-10-11 14:49Z): QR is the unique completion of Paley(281) − 0

All 1,182 cubes are UNSAT, and the cubes are exhaustive, so the P281 h=1 completion CNF is UNSAT.
**The only way to add one vertex to Paley(281) − 0 without a monochromatic K8 is to put vertex 0
back.**

**Corollaries.** Each follows by the twin argument: a vertex whose row on C is QR is a twin of
vertex 0 over C, and two twins close a K8 in either colour, since QR holds red K6s and NQR blue K6s.
1. **Paley(281) has no one-vertex mono-K8-free extension.** This settles the question the
   2026-10-03 pilot left open; it had estimated 10⁷–10⁸ core-days for brute force.
2. **Paley(281) is the only mono-K8-free colouring of K281 that contains Paley(281) − v.**
3. **No mono-K8-free colouring of K282 contains Paley(281) − v** (280 vertices) as an induced
   sub-colouring. Its two extra vertices would both have row QR on the copy, making them twins.
   This holds with no symmetry assumed, and it subsumes the whole two-vertex study
   ([`2026-10-08-two-vertex-extension-sat.md`](2026-10-08-two-vertex-extensions.md)).

**What it means for the search:**
- A witness for R(8,8) ≥ 283 must not contain Paley(281) minus any vertex.
- **So the fleet's frozen-Paley-core descent (campaigns 10–16: a Paley(281) core plus one row)
  can never reach 0.** Its graphs contain Paley(281) itself.
- A witness must differ from Paley(281) in more than a single vertex's worth of structure.

**The proof chain, with the evidence for each link:**
1. **The CNF is right.**
   - `k7free compl` matches an independent brute-force graph search on every assignment for P5–P41,
     including the R(3,3) and R(4,4) ground truth, and is mutation-tested.
   - At P281, its K7 clauses hash identically, after normalising, to the e-free clauses of the swap
     generator, a different code path.
   - The A ≠ QR clause was checked literal by literal.
2. **The symmetry is exact.** `checkbig` checks the full 5,830,721-clause CNF under a residue and a
   non-residue generator.
3. **Lex-leader is sound:** for any order, the lex-least member of each orbit survives.
   `test_symmetry_break.py` checks this exactly, orbit by orbit, on 20 instances, including
   completion CNFs with mixed subgroups, and is mutation-tested.
4. **The cubes are exhaustive:** SB CNF ∧ ¬(all cubes) is UNSAT (58 s).
5. **Every cube is UNSAT:**
   - 840 by CaDiCaL 3.0.1 on the M4, and 344 by Kissat 4.0.4 on the M1;
   - 2 cubes were decided by both solvers, and they agree;
   - every row's literals match the cube list;
   - the CNF and cube files hash identically on both machines.

**Not certified:**
- There are no DRAT proofs for the h = 1 run. Per-cube proofs would total roughly 100+ GB and take
  longer to check than to solve. The symmetry breaking would also need a dominance-capable proof
  system, such as VeriPB, to certify.
- The symmetric cases (h ≥ 2) ARE DRAT-certified.
- Cheaper ways to add confidence: Kissat re-solves of a random cube sample, or a full second pass
  with the other solver.

**Cost:** 260 core-hours over ~20 h wall (M4: 11 CaDiCaL workers; M1: 2 Kissat workers on the same
list from the other end).
- Median cube 652 CPU-s, mean 792 CPU-s, max 3,957 s.
- That is 56% of the swap run's cost, on a CNF with half the clauses.
