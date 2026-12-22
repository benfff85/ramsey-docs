# Symmetric "remove one, add two" extensions of Paley(281)

> **Superseded** by [Completion uniqueness: no one-vertex extension at all](2026-10-10-completion-uniqueness.md) · 2026-10-08 to 2026-10-10 · [Paley(281) and its neighbourhood](README.md) · [Home](../../README.md)
>
> **In short:** Symmetric two-vertex extensions of Paley(281) minus a vertex: both families UNSAT for every order, including the 467 core-hour swap h=1 case. Superseded by the completion-uniqueness result.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

> **Outcome (2026-10-10).** Both symmetric two-vertex families are UNSAT for every order h:
> - family A (both new rows H-invariant): h = 140 … 2;
> - the swap family (an automorphism exchanging x and y): h = 70 … 1, including the hardest case,
>   **h = 1, closed after 467 core-hours** of symmetry-broken cube-and-conquer.
>
> So no 282-vertex witness of the form "Paley(281) − v + two vertices" has either symmetry. The
> next frontier was the completion-uniqueness question in the last section.
>
> **Superseded 2026-10-11** by [`2026-10-10-completion-uniqueness.md`](2026-10-10-completion-uniqueness.md). QR is the unique completion
> of Paley(281) − 0, so the WHOLE family is UNSAT with no symmetry assumed. More generally, no
> mono-K8-free colouring of K282 contains Paley(281) − v.

Follows [`2026-10-08-symmetric-extension-sat.md`](2026-10-08-symmetric-extensions.md), which proved that Paley(281) has no symmetric
one-vertex extension.

**Family.** Delete vertex 0 from Paley(281), which leaves the 280-vertex core C on GF(281)\*. Add two
new vertices x and y. The unknowns are:
- x's 280 edge colours;
- y's 280 edge colours;
- the colour of the edge x–y.

A colouring with no monochromatic K8 is a 282-vertex witness for R(8,8) ≥ 283.

This family **strictly contains every one-vertex extension of Paley(281)**: put x back as vertex 0,
whose row is QR, and let y be the extension vertex. Here x's row is free as well.

**Encoding** (`k7free ext2 p r h`). C has no monochromatic K8, since it is a subgraph of Paley(281),
so every monochromatic K8 passes through x or y:

| K8 through | red case | blue case |
|---|---|---|
| x only | red K7 of C inside A_x → (¬a…) | blue K7 of C inside B_x → (a…) |
| y only | same, with b | same, with b |
| x and y | x–y red and a red K6 of C inside A_x ∩ A_y → (¬e ∨ ¬a… ∨ ¬b…) | x–y blue and a blue K6 inside B_x ∩ B_y → (e ∨ a… ∨ b…) |

For P281 the core has 2,915,360 red K7 (the 2,989,840 of Paley(281) minus the 74,480 through 0)
and 10,780,000 red K6, with the same numbers in blue.

**Symmetry.** x and y are both fixed, and their rows are invariant under the order-h residue subgroup
H. Each z ↦ hz is an automorphism of C. The rows are collapsed to H's orbits, with
(p−1)/h orbits per row: 2(p−1)/h + 1 variables. As before, the collapse is exact.

**Checks.**
- `scripts/test_two_vertex_extension.py` turns every orbit assignment, for P5, P13, P17, P29, P37
  and P41 (instances with ≤ 13 variables), into the actual (p+1)-vertex graph. It searches that
  graph directly for a monochromatic K_(r+1), with no CNF involved, and requires agreement with the
  CNF on every assignment.
- **Ramsey ground truth:** P5−0+2 has 6 vertices and P17−0+2 has 18, and R(3,3) = 6, R(4,4) = 18.
  The test requires them UNSAT for every h, and they are.
- The solver verdict matches brute force.
- `ext2verify` accepts a valid model and rejects an invalid one.
- **Mutation:** dropping the K6 clauses through both new vertices is caught (P5 h=1: the CNF
  accepted a colouring with a mono triangle through x and y).

**Calibration.**

| Instance | Result |
|---|---|
| P113 (r=7) | SAT for every h (56, 28, 14, 8, 7, 4, 2), each verified as a 114-vertex graph with no mono K8 |
| P101 (r=5) | UNSAT for every h (50, 25, 10, 5, 2) |
| P137 (r=7) | UNSAT for h = 68, 34, 17, 4; **h = 2 (137 vars, 170k clauses) UNKNOWN at its 30-min cap**: these instances get hard fast |

## Results: P281 (2026-10-08)

| h | vars | clauses | verdict | solve |
|---|---|---|---|---|
| 140 | 5 | 14 | UNSAT | 0.02 s |
| 70 | 9 | 78 | UNSAT | 0.01 s |
| 35 | 17 | 1,368 | UNSAT | 0.02 s |
| 28 | 21 | 5,118 | UNSAT | 0.01 s |
| 20 | 29 | 48,920 | UNSAT | 0.05 s |
| 14 | 41 | 352,382 | UNSAT | 0.37 s |
| 10 | 57 | 1,266,678 | UNSAT | 1.8 s |
| **7** | 81 | 2,846,670 | **UNSAT** | 5.5 s |
| **5** | 113 | 5,017,558 | **UNSAT** | 21 s |
| 4 | 141 | 6,875,162 | UNSAT | 38 s |
| **2** | 281 | 15,788,990 | **UNSAT**: CaDiCaL and Kissat independently, as whole instances | CaDiCaL 9,576 s; Kissat 9,154 s wall |

Each order's CNF takes 30–64 s to generate (clique enumeration).

**Result: no "Paley(281) minus a vertex plus two vertices" colouring without a monochromatic K8 has
both new rows invariant under ANY nontrivial residue subgroup.** h = 2 (z ↦ −z) contains all the
others.

How h = 2 was settled: both solvers first ran at background QoS, at about 25–45% of a core. They
were moved to normal priority with `taskpolicy -B -p` once the fleet was paused, and both finished
within ~2.7 h. A naive 10-variable cube-and-conquer, stopped once the solvers finished, had decided
222/1,024 cubes, all UNSAT, which is consistent. h = 2 is not DRAT-certified: the proof for a 2.7 h
solve would be very large.

**Certified:** all ten UNSATs (h = 140 … 4) are **`s VERIFIED` by drat-trim**
(`results/two-vertex-extension/certify.jsonl`). The largest proofs are 90.6 MB (h = 5, checked in
1,047 s) and 60.1 MB (h = 4, 669 s).

## Swap family: an automorphism exchanging x and y

`k7free ext2swap p r h`: x's row is H-invariant and **A_y = g·A_x**, where g is the smallest residue
of order exactly 2h (so g ∉ H and g² ∈ H). Then z ↦ gz on the core together with x ↔ y is an
automorphism of the 282-vertex graph. The variables are x's (p−1)/h orbits plus the x–y edge. This
family is NOT contained in the one above, where x and y are both fixed, so it adds new coverage.

The two possible conventions, g and g⁻¹, give the same family, because g² ∈ H. That makes a
"use g instead of g⁻¹" mutant equivalent, so it is no test.

**Checks.**
- The brute-force test was extended to this family.
- The first version only used r = ω, where every small instance is UNSAT. A mutant that dropped
  the rotation therefore SURVIVED, because both versions rejected every assignment.
- Fix: both tests now also run r = ω + 1, which is still sound because the core is K_(r+2)-free,
  and they assert that at least 4 cases are satisfiable. With that, the no-rotation mutant is
  caught (swap P5 h=1, r=3).

**Calibration.**
- P113: SAT for h = 7, 4, 2, 1, each verified as a 114-vertex graph with no mono K8. UNSAT for
  h = 28 and 14; a narrower family need not contain a solution.
- P101: UNSAT for h = 25, 5, 1.
- P137: UNSAT for h = 34, 17. **h = 2 (69 vars) and h = 1 (137 vars) both UNKNOWN at their 30-min caps.** The swap instances are hard at small h too.

**P281.**

| h | vars | clauses | verdict | solve |
|---|---|---|---|---|
| 70 | 5 | 30 | UNSAT | 0.07 s |
| 35 | 9 | 476 | UNSAT | 0.06 s |
| 14 | 21 | 122,538 | UNSAT | 0.14 s |
| 10 | 29 | 370,342 | UNSAT | 0.34 s |
| 7 | 41 | 769,254 | UNSAT | 7.6 s |
| 5 | 57 | 1,583,904 | UNSAT | 7.4 s |
| **2** | 141 | 7,037,954 | **UNSAT by cube-and-conquer**: 1,024/1,024 cubes UNSAT, exhaustive (see below). A single solver was UNKNOWN at 1 h | 1.5 core-hours |
| **1** | 281 | 15,907,150 | **UNSAT**: lex-leader symmetry breaking + 1,182 symmetry-reduced cubes, all UNSAT, exhaustive (see "Result" at the end). g = −1: x ↔ y via z ↦ −z | 467 core-hours |

## Cube-and-conquer (2026-10-08, fleet paused)

With the m4-max fleet paused at the owner's request, the hard instances were split into cubes.

**Runner:** `scripts/cube_conquer_stream.py` streams the base CNF from the page cache into
CaDiCaL's stdin with the cube's units appended. The older runner wrote the base plus units to a
temporary file per cube, which would have been terabytes of SSD writes for 300–700 MB CNFs.
- Validated on P113 family A at h=2: 32/32 cubes SAT, all verified as 114-vertex graphs, and the
  exhaustiveness check UNSAT.
- Validated on P101 family A at h=2: all cubes UNSAT, exhaustive.

**Cubes:**
- `march_cu` lookahead was still on its progress bar after 11 minutes on 7M clauses ("full
  lookahead due to high density"), so it was abandoned.
- Instead, naive cubes on 10 variables: the x–y edge plus the 9 most frequent orbit variables, all
  2¹⁰ sign combinations. They are exhaustive by construction, and the exhaustiveness check confirms
  it.

**Swap h=2:**
- 1,024/1,024 cubes UNSAT, median 4.6 s and max 16 s per cube, 5,365 CPU-s in total.
- Exhaustiveness check UNSAT (28.6 s).
- **Kissat independently re-solved 24 random cubes: 24/24 UNSAT**, agreeing with CaDiCaL.
- Not DRAT-certified; that would need 1,024 per-cube proofs.

**Swap h=1 (281 vars, 15.9M clauses): this first attempt, without symmetry breaking (superseded; resolved below).**
- Whole-instance CaDiCaL and Kissat have run at normal priority since 21:43Z, on a 24 h cap.
- 10-variable cubes: 4/4 sampled UNKNOWN at 900 s.
- 14-variable cubes (16,384): 9/16 sampled UNSAT, mean ~400 s (censored), 3 UNKNOWN at 1,200 s.
  That projects to ≥ 1,800 core-hours, ≥ 6 days on 12 cores.
- The full 14-variable run was started on 10 workers. It is resumable via `conquer.jsonl`.
- Cheaper route, built below: **symmetry breaking.**

## Symmetry breaking for the swap family (`scripts/symmetry_break.py`)

**The symmetry.** Every multiplier t ∈ GF(p)* commutes with z ↦ gz, so it maps the swap family to
itself. On the variables:

| t | orbit variables | x–y edge e |
|---|---|---|
| residue | a_o → a_(orbit of t⁻¹·rep_o), an automorphism of the core | e → e |
| non-residue | a_o → ¬a_(orbit of t⁻¹·rep_o): t maps the core onto its complement, and swapping every colour compensates | e → ¬e |

Multiplying by an element of H fixes every orbit, so the group acting is GF(p)\*/H, of order
n = (p−1)/h. For h = 1 that is all 280 multipliers acting regularly on x's 280 edges. The P281
swap h=1 instance has 279 non-trivial symmetries that the solver cannot see.

**Lex-leader constraints.** For each non-identity t, add x ≤_lex t(x) over a variable order
w_1…w_m. This uses the standard linear encoding: 3 clauses and one auxiliary "prefix still equal"
variable per position.
- Any truncation m, and any subset of group elements, is **sound**: the lex-least member of each
  solution's orbit satisfies every added clause. So SAT stays SAT, and an UNSAT verdict transfers
  to the original CNF.
- `symmetry_break.py add BASE OUT P H M [FIRST_VARS…]` writes the base CNF plus the constraints.
  `FIRST_VARS` lead the order, for example the cube split variables.

**Validation.**
1. **The action is an exact symmetry.** `symmetry_break.py check` maps every clause through a
   residue generator and a non-residue generator, and finds every image in the clause set. It
   passed on P41 (r=5 and r=6), P101, P113 (h=1, 2) and P137 (h=1, 2). It fails a mutant that
   drops the colour flip for non-residues.
2. **SAT stays SAT, and models check.** P13 r=4, P29 r=5, P37 r=5, P41 r=6 (all h=1) and P113 r=7
   (h = 7, 4, 2, 1) are SAT with symmetry breaking. Every model was rebuilt as a graph and checked
   by `ext2swapverify`.
3. **UNSAT stays UNSAT.** P101 r=5 h=1 and P137 r=7 h=17.
4. **Exact, by brute force.** For P13 r=4 h=1, P29 r=5 h=7, P37 r=5 h=3 and h=9, and P41 r=6 h=5:
   - every solution was enumerated and grouped into orbits under the action;
   - every image of a solution was checked to be a solution;
   - for every orbit, the base CNF plus symmetry breaking plus the lex-least member as units was
     checked to be SAT.

   This ran under both the natural order and a reversed order (that is, with `FIRST_VARS`). Every
   orbit kept its lex-least representative: 567/567, 7/7, 498/498, 7/7 and 60/60.
5. **Permanent suite: `scripts/test_symmetry_break.py`.**
   - It repeats check 4 for 9 (p, r, h, order) cases, including the cube orders below, and also
     requires every orbit's lex-least member to lie in some cube.
   - It runs `check` and `check_big` against the real action and two mutants: no colour flip, and e
     left alone. Both checkers reject both mutants.
   - **Mutation-tested.** Each of the following fails the suite:
     - cubes that drop rotation-fixed S-parts;
     - a reversed comparison clause (x ≥ t(x));
     - an `add` that ignores `FIRST_VARS` while the cubes assume them.
6. **At full scale.** `symmetry_break.py checkbig` checks the 15,907,150-clause P281 swap h=1 CNF
   for both a residue and a non-residue generator in 46 s and ~5 GB, and the action is exact. It
   stores clauses as sorted int16 records, because the Python `check` would need ~8 GB of tuples.

**Effect on the hard P137 calibration instances** (one CaDiCaL each, 30-min cap):

| instance | no symmetry breaking | natural lex order | e first |
|---|---|---|---|
| swap h=2 (69 vars) | UNKNOWN at 1,800 s | **UNSAT, 44 s** (truncated to 60 positions: 46 s) | **UNSAT, 33 s** |
| swap h=1 (137 vars) | UNKNOWN at 1,800 s | UNKNOWN at 1,800 s | UNKNOWN at 1,800 s |

**Paired cubes, P281 swap h=1.** The same naive14 cubes on the base CNF and on the natural-order
symmetry-broken CNF (CaDiCaL, CPU s):

| cube | var 1 | without | with |
|---|---|---|---|
| 16, 20, 52, 57, 81 | true | 35–366 | 6.7–7.2 |
| 14180, 12773 | true | UNKNOWN at 1,200 | 5.9 |
| 70 | false | 5.1 | 7.2 |
| 8358 | false | 181 | 22 |
| 3863 | false | UNKNOWN at 1,200 | 289 |
| 63 | false | 1,153 | 762 |
| 6879 | false | UNKNOWN at 1,200 | UNKNOWN at 1,200 |

About 7 s is parse time. With var 1 first in the lex order, var 1 = true forces x's whole row to the
quadratic-residue pattern, which is refuted at once. So half of the cubes cost nothing, and the
other half speed up unevenly: from 1.5× to more than 4×, and cube 6879 not at all.

**Symmetry-reduced cubes** (`symmetry_break.py cubes OUT P H K`). A cube design that uses the
symmetry directly:
- **Lex order [e, S, rest].** S is the order-14 residue subgroup K′, ordered by powers of a
  generator.
- **e is forced.** With e first, every non-residue t gives x_e ≤ ¬x_e, so e = FALSE (the x–y
  edge is blue), with no loss of generality.
- **Each cube decides K′ completely.** Each t ∈ K′ rotates S, so a cube on S settles x_S ≤ t(x)_S
  by itself. Only S-parts that are lex-least among their 14 rotations survive.
- **1,182 cubes in place of 32,768** for e plus 14 orbit variables, matching the necklace count.
- Any coset of K′ would do: the full group permutes the cosets and preserves the instance.
- **Exhaustive:** base + symmetry breaking + the negation of all 1,182 cubes is UNSAT (CaDiCaL,
  235 s). This is the same `cube_conquer_stream.py check` as before, run on the symmetry-broken CNF.

The non-symmetry-broken whole-instance CaDiCaL and Kissat were stopped at 2 h 18 m, UNKNOWN, to
free cores: the symmetry-broken CNF is the same question for the same solver, strictly
constrained.

## Conquering the 1,182 canonical cubes (started 2026-10-09 00:30Z)

**Reduced CNF** (`swap-p281-r7-h1.sbk14.e0.cnf`, 410 MB in place of 750 MB). The lex-leader
constraints force e = FALSE, so F ∧ SB ≡ (F ∧ SB)|e=0 ∧ ¬e:
- the 5,038,913 clauses containing ¬e are dropped;
- e is deleted from the 5,038,354 clauses that contain it;
- 11,103,434 clauses remain, plus the unit.

Effect, on the same cube at a 50k-conflict limit:

| | full CNF | reduced CNF |
|---|---|---|
| parse | 11.3 s | 6.7 s |
| conflict rate | 156/s | 162/s (+4%) |
| peak memory | | 3.24 GB |

CaDiCaL was already dropping the satisfied clauses itself. The rate is low because the formula is
so dense: ~40k watches per literal.

**Calibration** (`cube_conquer_stream.py sample`, CaDiCaL, full SB CNF, 30-min cap, 10 at once):
- 3 UNSAT, at 1,064, 1,258 and 1,304 CPU-s;
- 7 UNKNOWN at 1,800 s.

A canonical cube is therefore usually a > 30 min solve. 1,182 cubes is ≥ 650 core-hours: days, not
hours.

**Incremental runner** (`scripts/cube_conquer_inc.py`):
- **One parse per slice.** Each worker parses the CNF once and solves its slice of cubes in turn,
  using CaDiCaL's `p inccnf` mode. That keeps learned clauses between cubes.
- **Per-cube cap.** `-c` is a per-cube conflict limit. CaDiCaL prints nothing for an inconclusive
  cube, so the runner records every unreported cube as UNKNOWN when its slice ends.
- **Splitting across machines.** `MOD R1,R2,…` takes only the cubes with i % MOD in {R…}.
- **Validated** with every cube cross-checked:
  - P101 swap h=1 (k=10, 108 cubes): all UNSAT, exhaustive;
  - P113 swap h=1 (k=7): SAT cubes found, each model verified as a 114-vertex graph;
  - P137 swap h=2: inconclusive cubes recorded, then resumed to UNSAT.

**Machines.** Memory, not cores, limits the parallelism:
- **M4 Max:** 48 GB, and the paused stack's MySQL alone holds 8.5 GB. CaDiCaL needs 3.2 GB per
  cube process.
- **M1 (8 GB; spare, per the owner):**
  - Its 8 idle worker containers were stopped (`docker compose stop`; restart with `start`).
  - CaDiCaL 3.0.1 and Kissat 4.0.4 were installed from Homebrew.
  - It received the reduced CNF (zstd, 41 MB; sha256 checked) and `k7free`, which verifies P113
    models there.
  - It runs **2 Kissat workers**, because Kissat peaks at 1.84 GB on this CNF.
  - Its share is the 197 cubes with i % 6 = 5, at a 1 h cap each (`~/ramsey-sat/results/m1-k14/`).
- **M4 share:** the 985 cubes with i % 6 ≠ 5. Since 01:06Z they run **one CaDiCaL process per cube**
  (`cube_conquer_stream.py pick`, 9 workers, 1 h cap). The incremental runner crashed; see below.
- **Merging.** Both machines write `conquer.jsonl` in the same format with the same cube indices,
  and the M1's file is copied back to merge.

## Reframing: everything hinges on completions of C = Paley(281) − 0

Call a row A ⊆ C a **completion** of C when C + x, with x's red neighbourhood A, has no
monochromatic K8. Equivalently, no red K7 of C lies inside A and no blue K7 lies inside B = C∖A.
QR is a completion, since it gives back Paley(281).

1. **Swap h=1 means a completion plus K6 conditions.** In the swap family, A_y = −A_x. Since −1 is
   an automorphism of C, the y-only K8 clauses coincide with the x-only ones. So the swap h=1 CNF
   is "A_x is a completion" plus the K6 clauses through x and y.
   - QR itself fails: with e blue (forced), B ∩ −B = NQR contains blue K6s.
   - Hence **any swap h=1 solution is a non-QR completion of C.** Codex's Sep 2 `boundary_split`
     already showed that any such completion differs from QR in ≥ 9 places.
2. **The general two-vertex family needs one too, with no symmetry assumed.** A_x and A_y must both
   be completions. If both are QR, then x and y are twins over C, and the x–y edge closes a K8
   whatever its colour: a red K6 in QR or a blue K6 in NQR.
3. **So does Paley(281) + 1.** For a one-vertex extension y of Paley(281), C + y must be K8-free, so
   A_y ∩ C is a completion. If that completion is QR, then y is a twin of vertex 0 and the 0–y edge
   closes a K8.

**Therefore, if QR is the unique completion of Paley(281) − 0, then:**
- Paley(281) has no one-vertex mono-K8-free extension (the open question from the
  2026-10-03 pilot);
- the whole "Paley(281) − v + two vertices" family is UNSAT, with no symmetry assumption.

If instead a non-QR completion exists, it is a new 281-vertex mono-K8-free colouring, C + x with
x ≠ vertex 0.

**The uniqueness CNF** (`scratchpad compl/completion.py`, built from the swap h=1 CNF's clauses
that do not mention e):
- 280 variables: the 5.83M K7 clauses, plus the one clause A ≠ QR;
- the same 280-element group GF(281)* acts on it and fixes QR, so lex-leader symmetry breaking
  applies, and `check` confirms the action on P113 and P137.
- Lex order: e is now a dummy, so it must NOT come first. In first position the non-residue
  constraints would be spent on it.

**Calibration:**
- P113: non-QR completions exist, SAT in 0.0 s (Paley(113) does extend).
- P137 is running. Its one-vertex extension needed 10.3 core-days of brute-force cube-and-conquer
  in the pilot. If its completion is unique and the symmetry-broken CNF proves that quickly, the
  same attack on P281 is the next target.

**CaDiCaL 3.0.1 crashes in incremental mode on these CNFs** (2026-10-09):
- Every `p inccnf` process segfaulted in `Internal::walk_pick_lit` (local-search rephasing): all 4
  slices of the first M4 run, within 3–31 min, before any cube finished; and the 3-cube test after
  its first cube.
- One-cube-per-process runs of the same CNF and cubes have never crashed.
- No result from a crashed process was used. The runner had recorded the unreported cubes as
  UNKNOWN, and those 982 rows were removed (backup: `conquer.jsonl.pre-crash-cleanup`).
- The incremental runner now carries a warning, and tags crash exits.

**Solver configuration A/B** (the same cubes, the reduced CNF, 9 solvers at once, CPU s):

| cube | CaDiCaL default | CaDiCaL `--unsat` | Kissat default | CaDiCaL incremental, 3 cubes |
|---|---|---|---|---|
| 192 | 1,064 | 1,027 | 1,447 | 943, as the first cube (then crashed) |
| 62 | 1,258 (full CNF, calibration) | 1,439 | 1,520 | — |

No configuration is a lever: CaDiCaL is within noise of its `--unsat` preset, and Kissat is about
35% slower. The M4 stays on default CaDiCaL. The M1 runs Kissat because it needs ~45% less memory.

**First wave, and what makes a cube hard** (2026-10-09 02:00Z):
- **Cubes 0–11, 1 h cap.** M4: cubes 4, 7, 8 and 12 UNSAT at 1,492–3,265 s; 0, 1, 2, 3, 6 and 9
  UNKNOWN. M1, on Kissat: 5 and 11 UNKNOWN.
- **Cube index tracks difficulty**, and by construction. The canonical (lex-least) rotation of a
  cube's S-part starts with its longest cyclic run of zeros, of length L. Lex-leader then requires
  every aligned rotation of every other residue coset to be ≥ that pattern:
  - **short L** pins the other cosets down, and the cube is easy;
  - **long L** prunes almost nothing; cube 0 (S all blue) gets no pruning from S at all.

| L | cubes | indices | CPU s observed |
|---|---|---|---|
| 1 | 63 | 1118–1180 | 8 (cube 1180) |
| 2 | 305 | 813–1117 | 80 (cube 1100), 716 (cube 900) |
| 3 | 338 | 475–812 | 1,506 (cube 600) |
| 4 | 223 | 252–474 | > 1,733 (cube 275) |
| 5 | 123 | 129–251 | 1,064; 1,304; > 1,718; > 1,728 |
| 6 | 64 | 65–128 | — |
| 7 | 32 | 33–64 | 1,258; > 1,729 (× 3) |
| 8–14 | 33 | 0–32 | 1,492–3,265 solved; 8 cubes > 3,557 |

- **Projection: roughly 570 core-hours**, so about 2–2.5 days on M4 (10 CaDiCaL workers) plus M1
  (2 Kissat workers, ~0.65× speed each).
  - Difficulty varies 9× even within L = 2 (80 s against 716 s), so this is rough.
  - The L ≥ 3 cubes are about 95% of the work.
- **Restarted 02:20Z with a 6 h per-cube cap.** A hard cube has to be solved eventually, so a
  timeout just throws its work away. Index order is hardest first, which is
  longest-processing-time-first scheduling and minimizes the finishing time.
- The whole-instance Kissat run was stopped at 2 h 35 m (UNKNOWN), giving its core to the cubes.
  The whole-instance CaDiCaL run continues.

**Soundness rule for refining hard cubes.** Every cube must be refuted under the **same**
symmetry-breaking CNF, that is, the same lex order.
- A cube refuted under order 1 only excludes orbits whose order-1 leader lies in it. An orbit
  whose order-1 leader lies in a cube refuted under order 2, and whose order-2 leader lies in a
  cube refuted under order 1, escapes both.
- So any further splitting of a hard cube must use plain sub-cubes, which partition the cube,
  solved on this same `sbk14.e0` CNF. Alternatively, restart everything under a new order.

**Progress log**

| time (UTC) | UNSAT | SAT | CPU spent | notes |
|---|---|---|---|---|
| 10-09 02:33 | 11 | 0 | 4.2 core-h | restart with 6 h cap |
| 10-09 05:35 | 39 | 0 | 36.4 core-h | **every L ≥ 9 cube done** (the hardest 17). Cube 1 took 9,494 s, the max so far; M1 Kissat cleared cubes 5 and 11 at ~8,500 s each. Refit: ~345 core-h remaining, about 31 h, ETA around 10-10 12:00Z (L = 3–6 thinly sampled) |
| 10-09 09:36 | 108 | 0 | 86.3 core-h | every L ≥ 8 cube done, and 29/32 of L = 7. M1 cube 17 took 11,976 s (Kissat), the max so far. `scripts/cnc_projection.py`: ~302 core-h left, about 27 h, ETA around 10-10 12:30Z. L = 7's mean rose 1,648 → 3,021 s with more samples, so the 1–2-sample L = 3–5 estimates are soft. Whole-instance CaDiCaL at 9 h 53 m, undecided |
| 10-09 13:37 | 182 | 0 | 136.5 core-h | every L ≥ 7 cube done; L = 5 now 57/123 at a mean 2,169 s, which revised the projection **up**: ~353 core-h left, about 31 h, ETA around 10-10 18:00Z (L = 2–4 still thinly sampled). No room for more M4 workers: 47 GB used, 21 GB in the compressor, 11 solvers showing only 13.8 GB resident (sys time 2.4%, so the cost is small for now). The paused stack's MySQL holds 8.5 GB and was left alone. Whole-instance CaDiCaL at 13 h 54 m |
| 10-09 17:39 | 265 | 0 | 183.0 core-h | L = 5 is 102/123 at a mean 1,748 s. **L = 4 is harder than L = 5**: 30/223 at a mean 2,765 s, so difficulty is not monotone in L below 6. ~333 core-h left, about 29 h, ETA around 10-10 22:30Z. The largest unknown is L = 3: 338 cubes, 1 sample. Throughput ~11.6 core-h per wall hour. Whole-instance CaDiCaL at 17 h 56 m |
| 10-09 21:40 | 352 | 0 | 230.7 core-h | L = 4 is 114/223 at a mean 2,044 s (down from 2,765). ~246 core-h left, about 22 h, ETA around 10-10 19:30Z. L = 3 (338 cubes) is still 1 sample. Whole-instance CaDiCaL at ~22 h of its 24 h cap |
| 10-09 23:45 | 424 | 0 | 258.4 core-h | **Whole-instance CaDiCaL (natural-order SB CNF) hit its 24 h cap: UNKNOWN** (84,569 CPU-s). Its core went to the cubes: the M4 runner restarted with 11 workers (0.9 core-h of in-flight work lost) on the new runner, which re-reads `conquer.jsonl` before each cube so several runners can share a list. L = 4 is 180/223 at a mean 1,727 s. ~201 core-h left, about 17 h, ETA around 10-10 17:00Z |
| 10-10 03:48 | 533 | 0 | 309.9 core-h | L = 3 is 93/338 at a mean 1,621 s. **Rebalanced:** the M1's i % 6 = 5 share would have taken ~38 h against the M4's ~10 h. The M1 now keeps 25 cubes (251…395, ~9 h; `m1-picks-rebalanced.txt`) and the M4 takes its own remainder plus the other 131 (`m4-picks.txt`, 624 cubes, 11 workers). The lists are disjoint and, with the 533 decided cubes, cover all 1,182 (asserted). ~2 core-h of in-flight work lost to the restarts. ~150 core-h left on the M4, about 14 h, ETA around 10-10 17:30Z |
| 10-10 07:51 | 654 | 0 | 358.7 core-h | no undecided cubes left (cube 275 UNSAT on the M1 in 6,110 s). L = 3 is 195/338 at a mean 1,486 s. ~102 core-h left, about 9 h, ETA around 10-10 17:00Z. L = 2 (303 cubes) is still only 2 samples |
| 10-10 11:52 | 821 | 0 | 409.7 core-h | **all L ≥ 3 done** (L = 3: 338/338 at a mean 1,269 s). L = 2 is costlier than its 2-sample guess: 18/305 at a mean 893 s. ~77 core-h left, about 7 h, ETA around 10-10 19:00Z. **Two machines, one list.** `scripts/cnc_sync.py` merges decided rows both ways every 3 min (first round: pulled 55, pushed 766), and the runner skips any cube decided in its own log. So the M1, once its own list is done (`m1-chain.sh`), works the M4's list from the top down (`m1-tail.txt`) while the M4 works up |

## Result: swap h=1 is UNSAT (2026-10-10 16:43Z)

**All 1,182 symmetry-reduced cubes are UNSAT.** Together with the exhaustiveness check, the P281
swap h=1 CNF (281 variables, 15,907,150 clauses) is UNSAT. **No colouring of
"Paley(281) − 0 + x + y" has an automorphism exchanging x and y via z ↦ −z.**

**The proof chain, with the evidence for each link:**
1. **The symmetry is exact.** Every t ∈ GF(281)* maps the base CNF onto itself: residues permute
   the variables, and non-residues also complement them and flip e. `symmetry_break.py checkbig`
   checked the full 15.9M-clause CNF for a residue and a non-residue generator. Those two generate
   the group.
2. **Lex-leader is sound:** the lex-least member of every solution orbit satisfies the added
   constraints, for any order and any subset of group elements. This is standard.
   `scripts/test_symmetry_break.py` checks it exactly, orbit by orbit, on 9 enumerable instances
   including this cube order, and was mutation-tested.
3. **The e = 0 reduction is equivalent.** The constraints with e first force e = FALSE, so
   `sbk14.e0.cnf` = (F ∧ SB)|e=0 ∧ ¬e. An independent `awk` derivation from `sbk14.cnf` hashes
   byte-identical to the Python one.
4. **The cubes are exhaustive.** e0 CNF ∧ ¬(all 1,182 cubes) is UNSAT (CaDiCaL, 180 s). It was
   also UNSAT on the full `sbk14` CNF (235 s).
5. **Every cube is UNSAT on the e0 CNF:**
   - 1,119 by CaDiCaL 3.0.1 on the M4, and 65 by Kissat 4.0.4 on the M1.
   - 2 cubes were decided by both solvers, and they agree.
   - Every result row's literals match the cube list (`cnc_status.py` audit).
   - The CNF and cube files had identical SHA-256 hashes on both machines.

**Not certified:**
- No DRAT/LRAT proofs. The mean cube took 1,423 CPU-s, so per-cube proofs would be very large, and
  checking them would cost more than solving.
- The result rests on two independent solvers plus the checks above. That is the same standard as
  the P137 one-vertex result.
- Certifying would need proof logging for every cube, plus a symmetry-breaking certificate (for
  example, a dominance/substitution-redundancy proof in VeriPB style).

**Cost:** 467.2 core-hours over ~40 h wall on the M4 Max and the M1, with the fleet paused.
- Median cube 1,048 CPU-s, mean 1,423 CPU-s; max 11,976 s (cube 17, Kissat).
- Difficulty by L, the longest zero run of the S-part (CaDiCaL-equivalent mean CPU-s):

| L | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8–14 |
|---|---|---|---|---|---|---|---|---|
| mean CPU-s | 26 | 599 | 1,269 | ~1,700 | ~1,850 | ~1,900 | ~3,100 | ~3,700–9,500 |

**Operational lessons:**
- **Per-cube caps.** A per-cube cap only throws away the work done on the hard cubes; 6 h was
  right, 1 h was not.
- **Scheduling.** Index order is hardest first: longest-processing-time-first, which minimizes the
  finishing time.
- **Shares.** The fixed i % 6 split made the slow M1 the long pole (38 h against 10 h), which was
  fixed by rebalancing. Better still: one list shared from both ends, with `cnc_sync.py` plus the
  runner's per-cube recheck of `conquer.jsonl`.
- **Memory, not cores**, bounds parallelism on these 3 GB CNF processes (21 GB compressor at
  11 solvers).
- **CaDiCaL 3.0.1 `p inccnf` segfaults** on these CNFs (`walk_pick_lit`). Use one process per cube.

**What it means:**
- Both symmetric two-vertex families are now closed for every order h.
- By the reframing above, any remaining two-vertex witness, symmetric or not, needs a non-QR
  completion of Paley(281) − 0. The swap family was the most structured way to look for one.
- The natural next targets:
  - the completion-uniqueness CNF itself (calibrate on P137 first: UNKNOWN at 30 min there);
  - other automorphism types, e.g. an automorphism moving x and y to core vertices.
