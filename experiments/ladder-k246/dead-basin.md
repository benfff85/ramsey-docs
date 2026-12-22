# The dead basin of the rung-245 ladder (2026-11-30)

> **Finished** · 2026-11-30 to 2026-12-05 · [The repair ladder: a K8-free K246](README.md) · [Home](../../README.md)
>
> **In short:** Rung-245 states under ~100 conflicts were trapped by a full blue K7 class; guards and polishing cut the viable frontier from 104 to 48.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

**Finding:** every rung-245 ladder state under about 100 conflicts can never reach 0. Every lift and descent run on
those states since K246 (11-29) was spent inside one structural trap.

## Structure of the K244 seed (n244-u = c202 + 42 extras)

| vertices | red degree to the 202 core vertices |
|---|---|
| core (202) | 121 ± 2 (balanced; the double D(Paley(101))) |
| 7 **red-heavy** extras, CL = {15, 44, 79, 136, 223, 230, 242} | 154–170 |
| about 15 **blue-heavy** extras (3, 5, 6, 52, 57, 97, 109, 156, 157, 201, 210, 212, …) | 47–98 |
| the other ~20 extras | balanced |

**Why the classes fill up:**
- Two red-heavy rows share a red neighbourhood with tens of thousands of red K6s, so the edge between them must be
  **blue**. A red edge inside CL creates 4,000–116,000 red K8s.
- So the red-heavy extras form a blue clique, and a blue clique stops at 7 (K8-free). **CL is that K7: the class is
  full.**
- In the other colour, blue-heavy extras form red K7s, e.g. {3, 52, 57, 156, 201, 210, 212}, whose cheapest internal
  flip creates 19,603 K8s. That class is full too.
- This is the "blue core" that trapped rungs 243/244. It was a K6 inherited from the c202 origin and became a K7
  at K244. **Adding a red-heavy vertex to it was the ladder's cheap rung move. That move is now gone.**

## The dead basin

- **The trap:** a vertex x blue to all of CL makes CL + x a blue K8.
- **The cost to break it:**
  - every CL edge costs ≥ 4,000;
  - x's own edges to CL cost 17,000–98,000 each (measured with `--flip-first`).
- **Why descents fall in:** the trap counts as one conflict, and it lets the search shed dozens of ordinary ones. A
  red-heavy new vertex (red to ~150 core vertices, blue to all of CL) is the typical way in.

**Census of every rung-245 try** (`viabscan.py`; tables `v245-*.tsv`, `prof-*.tsv`):

| | dead (CL + x) | viable | best viable |
|---|---|---|---|
| M4 rung 245 | 603 (min 19, p10 28) | 112 | **104** |
| M1 rung 245 | 356 (min 27) | 47 | 173 |
| M4 rung 247 (J1, n246) | 88 (min 81) | 18 | 150 |

**Every state the finishers worked on was dead:**
- the 12-state (A2-33);
- I2-17 (17 conflicts; there the descent pushed extra 6 blue to all of CL);
- every lifted K247 (23, 31, …);
- the Kissat row-rebuild inputs.

**Break costs** (`rigid.py`: for each conflict, the smallest net change over its 28 edge flips):

| state | conflicts | rigid (≥ 1,000) | costs |
|---|---|---|---|
| 12-state | 12 | 6 | 130 … 52,967 |
| I2-17 | 17 | 4 | 12 … 52,296 |
| best viable try ends (104 / 108 / 129) | | 0 / 1 / 0 | median 30–77 |

The viable states are unconverged; the dead ones are converged on a trap.

## The fix: `repair --guard` / `--guard-file` (src/bin/repair.rs)

- **The rule** for each guarded set S in colour c:
  - S's own edges never flip;
  - no vertex may flip its last non-c edge into S.
- With S a c-K7, that forbids exactly the K8s that contain S.
- **Where it applies:** search's main move, kicks, prepare, eject, risk_step, drift and repel_drift. It does **not**
  apply to `--risk-descend`, `--descend` or `--rebuild`, which rebuild the State.
- **Event line:** `{"event":"guard","sets":N,"open":K}`. `open` counts (set, vertex) completions already present;
  the guard cannot undo those.
- **Tests (TDD):** 3 guard tests, 37 of 37 in the suite.
- **Binaries:**
  - `risk-ab/repair-guard` (one set, md5 46abc6aa);
  - `risk-ab/repair-guard2` (multi-set `--guard-file`, md5 c7ce9f7c).
  - Both are built in `target-guard/`; the ladders' `target/release/repair` is untouched.
- **Guard files** (`guardsets.py SEED 1000 OUT`): every mono K7 among the seed's extras whose cheapest internal flip
  creates ≥ 1,000 K8s.

  | file | sets (red / blue) |
  |---|---|
  | `ladder-seeds/guard-n244-u.txt` | 144 (132 / 12) |
  | `ladder-seeds/guard-n244.txt` | 184 (166 / 18) |
  | `ladder-seeds/guard-n246.txt` | 176 (164 / 12) |

## Experiments

**A/B 1** (`ab.sh`): CL-only guard vs none. Six copy-starts of core vertices on n244-u, same seeds, 900 s.

| start | guarded (CL) | unguarded |
|---|---|---|
| s0 | 252, 1 rigid | 253, dead |
| s1 | 449, 0 | 124, dead |
| s2 | 366, 0 | 459, dead |
| s3 | 108, 0 | 126, viable |
| s4 | 420, **72 rigid** | 396, dead |
| s5 | 386, **76 rigid** | 364, dead |

- Unguarded: 5 of 6 tries died.
- The CL guard alone is not enough: two guarded runs fell into the blue-heavy class's rigid red K7s instead.

**A/B 2** (`ab2.sh`): the 144-set guard on the same starts and seeds.
- Ends: 253 (1 rigid), 404, 314, 134, 303, 236. Every run except s0 has 0 rigid conflicts; s0's one rigid conflict
  comes from a structure outside the list.
- The iteration counts match the unguarded runs, so the guard costs nothing.

**Polish chains** (`pchain.sh`): 6 rounds of 600 s (drift 100,000, prep 10, eject 25) from the same viable states,
144-set guard (G) vs none (U), same seeds. Each line lists the round-by-round counts.

| start | G | U |
|---|---|---|
| E3-34 try 7 (104) | 99 79 76 62 60 **56** | 104 95 90 88 82 81 |
| s3.g (108) | 90 78 74 71 69 65 | 105 75 64 63 62 **53** |
| s3.m (134) | 118 110 96 91 86 **85** | 118 114 101 96 96 96 (1 rigid from round 4) |

- **Polishing viable states works:** the viable frontier went 104 → 53 in an hour and was still falling slowly. The
  ladder never polished viable states. Its polish rule (≤ 60) only ever caught dead ones.
- **The guard's own effect is not significant** with 3 pairs (G better on 2 of 3, totals 206 vs 230). Above ~50
  both arms mostly stay viable.
- **Rigidity drifts.** In one chain an unguarded try had flipped extras edge 235–243 to blue, forming a new blue K7
  {79, 136, 196, 223, 235, 241, 243}; it was not in the seed's list, and with core vertex 220 it became a rigid
  K8 (1,375). Hence the deployed lists use T = 300 (`guard300-*.txt`: n244-u 287 sets, n244 237, n246 287).

## Deployed 2026-11-30 22:30Z: guarded ladders on both machines

- **Slot spec, per slot:**
  - `"repair": ["--guard-file", ".../ladder-seeds/guard300-<seed>.txt"]`;
  - `"repair_bin"` pointing to the guarded binary.
- **slots.py (both machines):** now takes optional per-slot `repair` (extra repair.rs options after common's `--`)
  and `repair_bin` (REPAIR_BIN).
- **Binaries:**
  - M4: `risk-ab/repair-guard2` (md5 c7ce9f7c).
  - M1: `~/ramsey-sat/bin/repair-m1-20261130guard` (md5 e15e2128, built in `repair-crate5` from the same source).
  - Without a guard, both are byte-identical to production: same end line and the same output file on a fixed seed,
    on both machines.
- **Common polish options for viable counts:** `--polish-max 150`, `--polish-gate 10:60`, `--polish-deep 30:10`.
  They were 60, 5:30 and 15:10; those only ever polished dead states.
- **Backups:**
  - `slots-m4.json.bak-20261130-preguard` (scratchpad) and `slots.py.bak-20261130-guard`;
  - M1: `slots-m1.json.bak-20261130-guard`, `slots.py.bak-20261130-guard`.
- **The ladder forwards `--guard-file` to every try and polish.** This was tested with a logging REPAIR_BIN wrapper.
  Only the two `--iters 1` start counts run without it.
- **Known gap:** a try that copies a member of a guarded set can start already complete. The guard cannot undo that
  (~5-9% of tries).
- **Stopped:**
  - finishers deepfin245/247 and liftfin (they only fed dead states);
  - slots J2/J3 (K7-free seeds that would rebuild the full class at 244);
  - all K247 chains.

## Why the core saturates: capacity of c202 (2026-11-30 23:00Z)

**The 42 extras of n244-u are of three kinds:**

| kind | count | members | profile |
|---|---|---|---|
| core copies | ~20 | 7 ≈ 240, 228 ≈ 166, 233 ≈ 187, 142 ≈ 218, 199 ≈ 229, 69 and 243 ≈ 220, 215 and 236 ≈ 138, … | red to ~101 core vertices; core row within distance 0–6 of one core vertex |
| red-heavy | 7 | CL | red to 154–170; no core row within 69 |
| blue-heavy | ~14 | 212, 156, 201, 3, 57, 52, 5, 157, 109, 210, 97, 76, 31, 6 | red to 47–86 |
| in between | 2 | 235 (115), 196 (126) | |

**Why copies are cheap.** c202 has no mono K7, so a core vertex's c-neighbourhood in the core has no c-K6. A copy x'
of x joined to x in c therefore makes no K8 on the core.

**Why their capacity is small.** In c202, 99.4% of red and 99.6% of blue core edges lie in a mono K6 (median 1,656 K6s
per edge). The ~100 exceptions are the anti-twin edges (p,0)(p,1), which lie in no mono clique of 3 or more.
- Two core vertices x, y that both carry a c-joined copy, with x–y in colour c, give x, x', y, y' plus 4 more = a
  c-K8.
- So each colour's copied set is a clique of the other colour: about 6 at most (c202 has no K7).
- No mono triangle may form among one vertex's copies, so at most 4 copies per vertex.
- In the pure copy model this allows only about 15 copies. The ladder fits ~20 because its copies differ from the
  originals on a few core edges and on their extra–extra edges.

**Every kind of extra therefore has a small cap set by the core's K6 density:**
- copies: about 15–20;
- red-heavy: 7;
- blue-heavy: about 7 per red K7 class.

The ladder has used them up. K246 = c204 + 42 is near the ceiling of the c204-core construction. **Rung 245 needs a
vertex of a new kind** (the ∞ pair was one: rows that are a whole layer). Short of that, it needs a core with
sparser K6 structure.

**Every conflict needs two extras.**
- c204 has no mono K7: its 102-point two-graph has no complete or empty 7-set. So **every mono K8 of a ladder state
  contains at least 2 non-core vertices.**
- A "point-like" row (red to exactly one of each anti-twin pair, as copies and the ∞ pair are) is a new point of the
  two-graph, so it is K8-free against the core whatever its row.
- **All constraints are between extras.** A new vertex joined to extra y in colour c must hit every c-K6 inside
  N_c(y) ∩ core with an edge of the other colour.
- For a heavy y, that neighbourhood is ~160 core vertices dense with K6s. That is why the one-row extensions (Kissat,
  4 h) time out: the row problem is nearly infeasible, not just hard.

**Which extras can coexist (measured on c204, 2026-11-30 23:25Z):**
- **Two generic point-like rows** (random new points of the two-graph, one layer each) share red K6s (70–1,369) AND
  blue K6s (50–1,131) in their common core neighbourhoods. That was 0 of 12 random pairs compatible: their edge cannot
  be either colour.
- **Copies of two core vertices** share 0 K6s in both colours. That is automatic, since a K6 in a core vertex's
  colour neighbourhood would be a K7 of c204.
- **So the only extras that coexist freely are copies of the core.** That is what the ladder's ~20 balanced extras
  are. Copies are then capped by the doubling constraints (K8s with three or more extras).
- **The c204 core + extras construction saturates near K246:** about 20 copies, 7 red-heavy, about 14 blue-heavy, and
  the ∞ pair. A new rung needs a new kind of vertex or a new core.

**Point-like one-row extension by SAT (`plx/`):**
- The one-row CNF plus anti-twin equivalences, also substituted down to 144 variables (`reduce.py`).
- Calibration: n246 minus core vertex 0 has a known point-like solution (the deleted vertex). On the loaded M4, Kissat
  `--sat` timed out at 1,800 s on both the full CNF (245 variables, 6.9M clauses) and the substituted one (144
  variables).
- **Closed:** exact SAT cannot find even a planted point-like row here. With generic point-like rows pairwise
  incompatible, the class is not worth hours of Kissat.

**Mathon doubles of larger Paley graphs (`mathon/dpaley.py`, 2026-11-30 23:35Z): null.**

| double | vertices | mono cliques |
|---|---|---|
| D(P(101)+∞) | 204 | **0 K7** (calibration: Mathon's R(7,7) ≥ 205) |
| D(P(137)+∞) | 276 | 1,928,412 K8 |
| D(P(149)+∞) | 300 | 1,653,900 K8 |

- For P(149), random would be ~1.2e7, so it is ~7× better than random but nowhere near 0.
- Each vertex lies in ~44,000 K8s, so no 18-vertex deletion down to 282 can hit them all.
- The q = 101 case is special to k = 7.

## Doubled local search: calibration failed (2026-12-01 00:05Z)

`repair --double 1` (src/bin/repair.rs; TDD with 2 tests, 39/39 in the suite; `risk-ab/repair-double`, md5 1e65b5d2):
- **The move:** each move flips one point pair of a double D(G), i.e. its four tied edges, scored by
  `double_delta` = the sum of their single-edge deltas. That is exact: anti-twins share no mono triangle.
- **Not available in this mode:** prep, eject and risk, which would break the double.
- **Calibration targets (`mathon/dpaley.py`):** Mathon doubles with 0 mono K_k exist at k = 5 (P13, P17: 28 and
  36 vertices), k = 6 (P29, P37: 60 and 76) and k = 7 (P73, P89, P101: 148, 180, 204). There are none at P41 or P97.

**Results from random doubles (`dbl/rdouble.py`):**

| case | doubled search | plain search (same size, 60 s) |
|---|---|---|
| k = 5, 36 vertices | 0 within 1,100 iterations, 3/3 seeds | |
| k = 6, 76 vertices (a zero double exists) | stalls at 1,690–1,834: 13M iterations / 180 s, with stall 4,000, 50,000 or 500,000 | 386 |

**Verdict:**
- The doubled restriction makes local search worse, not better.
- Neither search finds the structured Ramsey colourings from scratch.
- **Do not run doubled search at 282.**

**Guarded ladders, first 1.5 h (M4, 2026-12-01 00:15Z):** 48 try and polish ends, **0 dead**. Unguarded, about 85% of
ends were dead.
- Tries end at 124–393.
- Polish chains descend in viable space: E1-35 124 → 81, D2-43 138 → 106, B1-32 140 → 108, D3-38 145 → 126.
- J1-38, at rung 247 on n246, went 95 → 78.

**Frontier chains, final (2026-12-01 00:29Z):** guarded, 12 × 600 s each.
- 53 → 49 → **48** (`frontier/v245-48.txt`, viable, 0 rigid);
- 56 → 51 (`frontier/v245-51.txt`).
- The last 8 rounds gained 1–2 in total: the viable rung-245 frontier on n244-u is a plateau at about 48 for this
  engine.
- Chain logs are in `frontier/*.chain`.

**Breakout weights (symcw) on the viable 48-state (2026-12-01 03:15Z):** `wfin/viable/`, frozen core, 9,589 free edges.
- Two seeds × 1,800 s: both **stayed at 48** (~1,700 steps, ~70 breakouts each).
- symcw's exhaustive per-step evaluation is ~600× slower than repair's sampled loop, so this neither shows nor rules
  out a gain from breakout weights. It only confirms they would have to live inside repair.rs (B2).

## The copy-start gap, closed: `repair_ladder.py --avoid` (2026-12-01 05:10Z)

- **What happened:**
  - M4 E1-36's try 2 copied CL member 242 with a blue join. Its blue start was far cheaper than its red one (1,668
    against tens of thousands), so the ladder chose it.
  - The new vertex was then blue to all of CL: dead from the start. The guard cannot undo a completion that is
    already there, and the ladder polished the state 81 → 56 for ~1.5 h.
  - M1 H1-33 was in the same state (81).
- **The fix: `--avoid FILE`** (same format as `--guard-file`). A copy of a member of a listed set, joined to it in
  the set's colour, is never started. A vertex with no allowed join is not drawn again. If no copy start is left,
  the rung ends with a `no_copy_start` record.
  - Without `--avoid`, the random draws are unchanged.
  - TDD: 2 new tests, 20/20 in `scripts/test_repair_ladder.py`. The avoid tests also pass on the M1.
- **Deployed:** per-slot `"ladder": ["--avoid", <the slot's guard300 file>]`, a new slots.py field inserted before
  `common`, on both machines. Supervisors restarted at 05:05Z. Running instances finish on the old code, except
  E1-36 and H1-33, which were restarted at once.
- **Backups:** `*.bak-20261201-avoid` (repair_ladder.py, test_repair_ladder.py, slots.py, the specs; on both
  machines).

## Near-miss mining, first look (2026-12-05)

**`nearmiss/nearmiss.py`:** tabu over the part assignment of a vertex-transitive family, minimising mono K8 (counted
through vertex 0 with the C kernel, ×n/8).

**f343_e171 (Cayley colourings of GF(343) with Frobenius, 59 parts)** is certified to have no zero (LRAT). Its best
member after 4 minutes has **7.67M mono K8** (178,856 through each vertex), only ~5× better than random. **Not a
near-miss.**

This agrees with earlier evidence:
- direct 282 circulants floor near 1M;
- Kuznetsov: (8,8) cyclic colourings die out by ~206–220 vertices;
- Mathon doubles at 276/300 carry 1.6–1.9M.

**Arithmetic for overshoot-and-delete with a vertex-transitive base:** each vertex lies in 8/n of the K8s, so
deleting d = n − 282 vertices removes at most 8d/n of them:

| n | max share removed |
|---|---|
| 289 | 19% |
| 343 | 142% |
| 361 | 175% |

So pure deletion needs n ≥ ~320, plus very few K8s. Otherwise deletion must be followed by repair (Exoo's R(5,5) route).
