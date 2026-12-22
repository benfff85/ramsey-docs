# Does Paley(281) extend by one vertex? — exact SAT pilot plan

> **Finished** · 2026-10-03 to 2026-10-05 · [Paley(281) and its neighbourhood](README.md) · [Home](../../README.md)
>
> **In short:** Exact SAT pilot: Paley(137) has no one-vertex extension (16,384 of 16,384 cubes UNSAT, 10.3 core-days, uncertified). Paley(149) projects 160 core-days, so brute force cannot reach 281.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

Status: **Pilot COMPLETE (2026-10-05).** P137 resolved (no extension); P149 calibrated at about 160 core-days. **Brute-force cube-and-conquer cannot reach P281.** See the gate decision below. Runner:
`scripts/paley_extension_pilot.py`; results in `results/paley-extension-pilot/results.jsonl` and
`omega.json`.

## Phase 0 results (2026-10-03)

`k7free` was rebuilt first: its binary (Aug 7) predated a Sep 27 edit to its source. It reproduces
Paley(281) = 2,989,840 K7 and 0 K8.

| p | ω | one-vertex extension? | how it was decided |
|---|---|---|---|
| 5, 17 | 2, 3 | **no** | matches R(3,3) = 6 and R(4,4) = 18 |
| 13, 29, 37, 53, 61, 73, 89 | 3–5 | no | < 3 s |
| 41 | 5 | yes | model verified by `extverify` |
| **101** | 5 | **no**, 0.2 s | consistent with R(6,6) ≥ 102 standing |
| 97 | 6 | **no** | unbroken CNF UNKNOWN at 300 s on both solvers; case (i) UNSAT by Kissat in 152 s; case (ii) by unit propagation |
| 109 | 6 | unresolved at 300 s | |
| 113 | 7 | yes, instantly | models verified |

- **Symmetry breaking agrees** with the unbroken CNF on every instance where both resolved, and
  every SAT model passed `extverify`.
- **It helps:** at p=97 it turned a timeout into an answer.
- **The solvers differ:** Kissat solved a case CaDiCaL did not, so Phase 1 runs both.

**ω correction:** the Aug 8 table listed 197, 229 and 269 as ω = 7 primes; direct counts give
**8, 9 and 8**. The ω = 7 ladder below 281 is **113, 137, 149, 157, 181, 193, 233, 241, 257**.
Phase 1 solves each of these (113 done) with CaDiCaL and Kissat, 1 h cap, symmetry-broken cases
only, at nice 15 beside the production fleet. Timing is solver CPU seconds.

## P149 calibration and gate decision (2026-10-05)

P149 case (i) at depth 14 has 16,379 cubes, exhaustive. A random sample of 64 at a 600 s cap gave
**19 UNSAT and 45 UNKNOWN**, with a censored mean ≥ 473 CPU-s per cube. At the same depth P137 was
64/64 UNSAT at a 56.5 s mean, so P149 is ≥ 8.4× per cube and its depth-14 profile matches P137 at
depth 10.

P137's own depth-10 → depth-14 ratio between the censored lower bound and the true total is ~1.8.
Applying it gives the full P149 cost as **~1.4×10^7 CPU-s ≈ 160 core-days**: ~16× P137 for +12
vertices.

**Gate.** From 149 to 281 is 132 more vertices, about eleven steps of +12. Even at only 4× per
step (well below the ~16× just measured), the cost is on the order of 10^7–10^8 core-days, and the
281 CNF is also ~100× larger (5.98M clauses against P137's ~50k). Fixing x_0 and x_1 already uses
almost all of the affine group's 2-transitivity; only z ↦ 1−z remains.

Brute-force cube-and-conquer on the exact extension CNF therefore **cannot** settle Paley(281).
Two data points do not make a law: this is an order-of-magnitude statement, not a fit, and the
doc's own rule against extrapolating outside the measured regime applies. What settling 281 would
need is a structural reduction or a fundamentally stronger exact method, not more of this compute.

**Stopped here, per the plan's gate.** No P149 full run. Certifying P137 (LRAT, ~10 core-days) is
optional and adds rigour, not progress toward a bound.

## Result: Paley(137) has no one-vertex extension (2026-10-05)

With the m4-max fleet paused (user's request), all 16 cores ran the depth-14 conquest from
2026-10-04 08:21 to **2026-10-05 00:22**:
- **16,384 / 16,384 cubes UNSAT**, 887,172 CPU-s (10.3 core-days). The projection was 9×10^5.
- Median 12 s per cube, maximum 2,246 s. No cube reached the 1 h cap, so none needed re-cubing.

Together with:
- the exhaustiveness check (F ∧ ¬cubes UNSAT);
- case (ii) UNSAT;
- the WLOG reductions x_0 = 1 and x_1 = 1 (sound, and checked against the unbroken CNF on every
  resolved anchor),

**no 138-vertex two-colouring that contains Paley(137) is free of a monochromatic K8.** For
contrast, Paley(113) extends.

**Status of the claim:** a computational result from CaDiCaL 3.0.1, **not yet certified.** No
DRAT/LRAT proofs were produced. Certifying means re-running each cube (and the exhaustiveness
check) with `cadical --lrat` and an independent checker, at roughly the same CPU again plus the
checking time. This is not a Ramsey bound: R(8,8) ≥ 282 already exceeds 138. Its value is as the
first resolved point past 113 on the cost curve toward Paley(281).

## Phase 1 results (2026-10-03/04)

Every ω = 7 prime from 137 to 257 (137, 149, 157, 181, 193, 233, 241, 257), symmetry-broken:
- **case (ii)** is UNSAT in under 1 s by unit propagation, for every prime;
- **case (i)** is UNKNOWN at the 1 h cap, on both CaDiCaL and Kissat, for every prime.

Plain CDCL resolves nothing past P113, which is SAT instantly, so the ladder yields no solved
points to extrapolate from. That makes cube-and-conquer necessary even for the smallest unsolved
instance.

## Phase 2 calibration (2026-10-04)

**Tooling.** Cubes come from `march_cu`, built from github.com/marijnheule/CnC at
`tools/CnC/march_cu`. Each cube is conquered by CaDiCaL on base CNF + cube units
(`scripts/cube_conquer.py`). `check` proves a cube set exhaustive: F ∧ ¬cube_1 ∧ … ∧ ¬cube_n must
be UNSAT.

**Validated on known answers:**
- **P97 case (i):** 256 cubes at depth 8, exhaustive, **all UNSAT in 14.8 CPU-s total**. Uncubed,
  Kissat took 152 s and CaDiCaL > 300 s, so cubing is 10–20× faster here.
- **P113 case (i):** 64 cubes at depth 6, all SAT, every model verified with `extverify`.

**P137 case (i), depth 10:** 1,024 cubes, exhaustive. A random sample of 64 at a 600 s cap gave:

| outcome | cubes | CPU |
|---|---|---|
| UNSAT | 19 | median 220 s, max 434 s |
| UNKNOWN at 600 s | 45 | — |
| SAT | 0 | — |

The censored lower bound for the full case is **> 5×10^5 CPU-s (> ~6 core-days)**. A depth-14
sample (16,384 cubes, exhaustive) is measuring how cost scales with depth.

**P137 case (i), depth 14:** 16,384 cubes, exhaustive. A random sample of 64 at a 600 s cap:
**all 64 UNSAT**, CPU median 23.6 s, mean 56.5 s, max 497 s. Projection for the full case is
~9×10^5 CPU-s (~10–11 core-days). **Full run approved and RUNNING** (2026-10-04, resumable, in
`results/paley-extension-pilot/cnc-p137-d14/`). P149 depth 14 (16,379 cubes, exhaustive) is being
sampled the same way to measure the growth rate between consecutive primes.

**Production interference.** 12 `nice 15` solvers cut the fleet from 1,974 to 717 M u/s: stages
are ~200 ms and each one waits on its slowest worker. Every solver now runs under macOS background
QoS (`taskpolicy -b`), which measured 2,037 M u/s (no loss). The solvers get ~1.8 cores, so P137
takes ~6 days rather than 1.3.

## Why this question

Every record graph the project has produced is Paley(281) plus one vertex, and its count is
`#red K7 in A + #blue K7 in B`, where A/B are the new vertex's red/blue neighbourhoods. The fleet
and every window solver minimise that count; none of them can say whether **zero** is attainable.

The Aug 8 claim that zero is out of reach ("max K7-free is ~105, need 141") was wrong. Any vertex
neighbourhood of Paley(281) is a 140-vertex K7-free set (verified 2026-10-03: 74,480 K6, 0 K7), so
the necessary condition misses by at most one vertex. See the correction at the top of
`ramsey-mw/docs/investigations/frozen-paley-core-investigation.md`.

The question is decided exactly by a small CNF, and either answer is worth having:

- **SAT** gives a 282-vertex two-colouring with no monochromatic K8, so **R(8,8) >= 283**.
- **UNSAT** proves "Paley(281) has no one-vertex (8,8)-extension". That rules out the line the
  fleet worked on for months, with a checkable certificate instead of a heuristic.

## Formulation (exists, validated)

`k7free ext <p> <r> out.cnf` writes one variable per base vertex (`x_v` = new vertex is red to v):

- for each red K_r S: `OR_{v in S} -x_v`
- for each blue K_r T: `OR_{v in T} x_v`

For p = 281, r = 7: 281 variables and 5,979,680 seven-literal clauses, with no cardinality
constraint. `k7free extverify` rebuilds the extension from a model and recounts. The generator
already reproduces R(3,3)=6 and R(4,4)=18 as UNSAT. Earlier plain CDCL runs timed out at 2 h for
every p from 137 to 269; only p=113 finished (whether SAT or UNSAT was not recorded). There was no
symmetry breaking, no cube-and-conquer and no proof output.

## Symmetry (sound for UNSAT)

The affine maps `z -> a z + b` act on rows:

- a quadratic residue preserves both colourings;
- a non-residue swaps red and blue, so it maps a valid row x to the complement of `x∘g^{-1}`.

Together they form a group of order p(p−1) (78,680 for p = 281) acting on solutions, and it is
sharply 2-transitive on vertices. That gives:

1. **x_0 = 1 WLOG.** If x_0 = 0, apply `z -> n z` (n a non-residue), which fixes 0 and complements
   the row.
2. **Split on N(0).** Case (i): some red neighbour v of 0 has x_v = 1. The QR multipliers act
   regularly on N(0), so WLOG x_1 = 1. Case (ii): x ≡ 0 on N(0). Then all of N(0) is blue, so any
   blue K7 inside N(0) refutes it by unit propagation; check that directly.
3. Residual symmetry after (1)–(2) is only `z -> 1 − z` (it swaps 0 and 1, and −1 is a residue
   since p ≡ 1 mod 4). Add lex-leader clauses for the known generators only if Phase 1 shows the
   two fixed literals are not enough.

Each breaking step must be re-checked on the small anchors: same SAT/UNSAT verdict as the
unbroken CNF.

## Phases

**Phase 0 — anchors (minutes, 1 core).**
- Compute ω for each prime p ≡ 1 mod 4 up to 281 with the existing tool.
- For each (p, r = ω) with p ≤ 113, solve the extension CNF with and without symmetry breaking.
  Must-match anchors: P5/r=2 and P17/r=3 are UNSAT (R(3,3), R(4,4)).
- Informative anchors: P41/r=4 (Exoo's R(5,5) ≥ 43 graph was an altered cyclic graph, not a
  Paley extension) and P101/r=5 (R(6,6) ≥ 102 comes from Paley(101)). SAT on P101 would claim
  R(6,6) ≥ 103: stop and verify independently before saying anything.

**Phase 1 — difficulty ladder at r = 7 (≤ 1 h per instance, ≤ 12 h total, ≤ 12 cores).**
- Run every ω = 7 Paley prime from 113 to 269, with CaDiCaL and Kissat in parallel, using the
  symmetry-broken CNF.
- Record verdict, time and conflicts. Fit cost against p **only from instances that finished**,
  and extrapolate to 281 only if the curve stays smooth across ≥ 4 solved points. The Aug 4 fit
  was made outside the regime it was applied to and was off by about 10^6×.
- The m4-max fleet is paused during this phase so the timings mean something.

**Phase 2 — cube calibration on p = 281.**
- Split on the variables in N(0) ∪ N̄(0) nearest the fixed literals: depth 12–16, so 4k–65k
  cubes. Use march_cu if it builds here; otherwise split by occurrence count.
- Solve a uniform random sample of 200 cubes, 10 min cap each, and project the total cost from
  that sample's time distribution, with the censored (capped) cubes reported separately.

**Gate.** Bring the projection back to the user:
- under ~1 core-week: run it locally with the fleet paused;
- up to a few core-months: Vast.ai spot is a budget decision for the user;
- beyond that: stop, and record the ladder as the result.

**Phase 3 — full run (only after the gate).** Run every cube to completion with proof output:

- An UNSAT claim needs:
  - a check that the cube set is exhaustive (the negations of the cubes form a tautology);
  - an LRAT proof per cube (`cadical --lrat`), checked with an independent checker;
  - the symmetry-breaking argument above written out in the results.
- A SAT claim needs:
  - `k7free extverify`;
  - the independent pure-Python recount;
  - the primitive notebook recount, all showing 0 mono-K8 on 282 vertices, before anyone calls
    it a bound.

## Not claimed along the way

UNKNOWN or a timeout is not UNSAT. A ladder fit is not a proof. UNSAT for one-vertex extensions
says nothing about bases other than Paley(281) or about deleting d vertices and adding d+1. The
latter is the natural follow-on, with the same tooling: `boundary_split` already certifies that
any alternate completion of Paley(281)−v differs from Paley's row in ≥ 9 edges.

## Interaction with production

The fleet keeps running campaign 10 in the background between phases, with the validated GPU
settings. Every pilot phase that needs timings pauses `m4-max` via `POST /fleets/m4-max/pause` and
resumes it afterwards. Nothing here writes to MySQL.
