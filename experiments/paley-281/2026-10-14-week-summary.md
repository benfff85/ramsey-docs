# R(8,8) search, 2026-10-08 to 2026-10-14: what was established

> **Finished** · 2026-10-08 to 2026-10-14 · [Paley(281) and its neighbourhood](README.md) · [Home](../../README.md)
>
> **In short:** Week record: Paley(281) has no one-vertex mono-K8-free extension; any other K8-free K281 differs from it in at least 19 edges; no order 282-300 invariant Cayley colouring avoids K8.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

R(8,8) ≥ 282 rests on Paley(281). A witness for **R(8,8) ≥ 283** is a 2-colouring of K282 (or larger)
with no monochromatic K8. This week mapped where such a witness cannot be, and ran exact searches
for one in the natural structured families. Each result is listed with its evidence.

## Theorems (computer-assisted)

| # | Statement | Evidence | Certified? | Doc |
|---|---|---|---|---|
| 1 | **QR is the unique completion of Paley(281) − 0.** Equivalently: **Paley(281) has no one-vertex mono-K8-free extension**, **no mono-K8-free K282 colouring contains Paley(281) − v**, and Paley(281) is the only K8-free K281 colouring containing Paley(281) − v | 1,182 symmetry-reduced cubes, all UNSAT and proven exhaustive; CaDiCaL + Kissat, 2 cubes cross-checked; 260 core-h | No (DRAT infeasible at this size) | [`2026-10-10-completion-uniqueness.md`](2026-10-10-completion-uniqueness.md) |
| 2 | No **symmetric** non-QR completion of Paley(281) − 0, for any residue subgroup order h ≥ 2 | 11 SAT instances, all UNSAT | **Yes: DRAT, every h**, on the plain CNFs (h = 2: 29.7 MB proof) | same |
| 3 | No symmetric "Paley(281) − v + 2 vertices" colouring: family A for every h ≥ 2, and the swap family for every h ≥ 1 (swap h = 1 took 467 core-h of cube-and-conquer) | SAT and cube-and-conquer | Partly (family A h ≥ 4 DRAT) | [`2026-10-08-two-vertex-extension-sat.md`](2026-10-08-two-vertex-extensions.md) (superseded by 1) |
| 4 | Any other mono-K8-free colouring of K281 differs from Paley(281) in **≥ 19 edges** | MIP lower bound (implicit hitting set) | No (MIP optimum) | [`2026-10-11-paley-neighbourhood.md`](2026-10-11-neighbourhood.md) |
| 5 | **Paley(101) (R(6,6) ≥ 102) is rigid to rung 7**: no mono-K6-free K102 colouring contains Paley(101) minus ≤ 7 vertices | Every orbit of deleted k-sets, k ≤ 7 (17.2B 7-sets); no non-obvious completion anywhere | No | [`2026-10-13-delete-extend-ladder.md`](2026-10-13-delete-and-extend.md) |
| 6 | Completion uniqueness for Paley(p) − 0 holds for p = 5, 13, 17, 29, 37, 53, 73, 89, 97, 101, 109 (so none of those Paley(p) extend), and fails for 41, 61, 113 | SAT ladder | No | [`2026-10-10-completion-uniqueness.md`](2026-10-10-completion-uniqueness.md) |
| 7 | **No Cayley colouring of any group of order 282–300 that is invariant under an automorphism with ≤ 26 orbit-parts avoids mono K8.** At order 281 the only one is Paley(281) | Exact enumeration of all 22.8B unions over 1,171 groups (`cayley_orbits`, orbit-reduced to 4.5B checks, 150 core-h); Paley found 5×, as the control | No | [`2026-10-13-cayley-screen.md`](../symmetry-screens/2026-10-13-cayley-screen.md) |

## What this means for the search

- **The Paley(281) neighbourhood is closed for single-vertex changes.** Campaigns 10–16 (a Paley(281)
  core plus a row) can never reach 0.
  - The fleet does leave the core: kicks move ~2,550 core edges. Descent restores the exact Paley core
    every time, so it is an attractor with no zero in it.
  - A viable core must differ from Paley(281) by changes not all at one vertex, and by ≥ 19 edges.
- **Delete-and-extend around Paley graphs.** It is hopeless at P101 to depth 7. At P281 it is
  computationally blocked beyond rung 1: rung 2 at the ω = 6 primes is already UNKNOWN at 1 h.
- **Structured families.**
  - Circulants were covered by the community.
  - Automorphism-invariant Cayley colourings of all 1,170 groups of order 282–300 are covered with
    m ≤ 26 (theorem 7).
  - The 801 groups with no single automorphism small enough are being extended through non-cyclic
    automorphism subgroups.

## Methods that FAILED, recorded so they are not retried blindly

- **Local search as a detector for Cayley families.** On Z281, which contains Paley's 0, it only got to
  ~750k; Paley is a needle.
- **Exact lazy SAT (CEGAR) for Cayley colourings at k = 8.** It could not recover Paley(281) in Z281,
  even with symmetry breaking (3–9M clauses, no convergence).
- **CaDiCaL 3.0.1 incremental (`p inccnf`)** segfaults on these CNFs (walk_pick_lit).
- **Rung-1 lemmas** did not speed up rung 2 at P97/P109.
- **A greedy most-neighbours branch** in the clique search was 9× slower.

## Bugs caught by tests or safety checks this week

- Python `hash()` collisions in clause deduplication: `hash(-1) == hash(-2)` in CPython. The full-graph
  safety check refused the resulting false SAT.
- A totalizer built before the MIP dispatch blew up to 7.5 GB.
- The test harness and pkill patterns: a mutation harness running from stdin restored a stale copy
  over an edit; a pkill missed processes launched with absolute paths.
- Tests that could not discriminate: all-UNSAT small cases, and a flag the tool silently ignored. Each
  was fixed, and every tool here is mutation-tested.

## Tools (all in `single-flip-check/`, all tested)

- `k7free compl` / `complverify`
- `scripts/symmetry_break.py` (lex-leader, canonical cubes, `checkbig`)
- `cube_conquer_stream.py`, `cnc_sync.py`, `cnc_status.py`, `cnc_projection.py`
- `paley_neighbourhood.py` (SAT and MIP)
- `delete_extend.py` (+ `--lemmas`), `paley_ladder.py`
- `cayley_sat.py` (lazy SAT; failed calibration), `cayley_screen` (local search)
- **`cayley_orbits`** (exact orbit enumeration with orbit reduction)
- GAP scripts: `gap_tables.g`, `gap_orbit_partitions.g`, `gap_orbit_partitions2.g`
- GAP 4.16.1 is built in `tools/`.
