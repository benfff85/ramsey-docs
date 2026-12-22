# A3: symmetric extras on c204 (plan v3, track A3)

> **Finished** · 2026-11-30 · [The repair ladder: a K8-free K246](README.md) · [Home](../../README.md)
>
> **In short:** Symmetric orbit extras on the c204 core: single large orbits stall far from zero. An order-3 weighted orbit ladder reached K234 with 30 extras, versus the plain ladder's 42 extras.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

**The question:** can extras that form orbits of a subgroup H of Aut(c204) replace the ladder's one-vertex rungs?
- c204 is Mathon's R(7,7) ≥ 205 colouring and the exact core of every ladder zero.
- One orbit of 50 or 51 extras would be K254 or K255, against the ladder's K246.

## Construction (`sym.py`)

- **Core.** c204 = D(G'), where G' = Paley(101) plus an isolated point ∞, on the 102 points of PG(1,101).
  - Vertex (p, e) has index 2p + e, with ∞ = 101.
  - colour((p,e),(q,f)) = G'(p,q) ⊕ e ⊕ f. The anti-twin edge (p,0)(p,1) is red; it lies in no mono clique on 3 or
    more vertices.
  - **Counts (lk):** c204 has 2,472,480 mono K6 and 0 K7; c202 = D(Paley(101)) has 2,327,040 and 0. Both match
    the ladder's core.
- **Group.** Each Möbius map g in PSL(2,101) preserves the two-graph.
  - It lifts to g^(p,e) = (gp, e ⊕ w(p)), where w is the switching with G'(gx,gy) ⊕ G'(x,y) = w(x) ⊕ w(y).
  - If that lift has twice g's order, it is composed with σ (which swaps e).
  - Every lift is checked edge by edge to be an automorphism.
- **Generators used:**

  | element | spec |
  |---|---|
  | order 50 / 25 (multipliers) | `mult:4` / `mult:16` |
  | order 51 / 17 (non-split torus) | `mob:0,100,1,6` / `mob:0,100,1,4` (x → −1/(x+t)) |
  | order 101 | `trans:1` |

- **Families.** Extras are orbits of ⟨g^⟩. `sym.py family` writes three files:
  - `.fam`: one perm_sat_up family line;
  - `.hint`: every core edge;
  - `.json`: metadata and the generator.

  `run.sh` fixes the core with `PERM_UP_HINT_FIX` = the hint's line count.
  - **Gotcha:** macOS `wc -l` pads with spaces, and perm_sat_up then reads the count as 0 (nothing fixed).
    `run.sh` strips them.

## Calibration (passed 2026-11-30)

- **Family:** c202 plus 2 fixed points of the order-50 multipliers, at k = 7 (`cal50`, 13 free parts).
- **Result:** exactly 4 zeros, complete in 0.08 s. Each is Mathon's ∞ pair:
  - the two new vertices take constant, opposite colours to the two layers;
  - they come in either order, with either colour on their joining edge.
- The decoded zero has 2,472,480 K6 and 0 K7, so it is c204.

## Families at k = 8

| family | H | extras | n | free parts |
|---|---|---|---|---|
| z17a / z17b / z17c | order 17 | 17 / 2×17 / 3×17 | 221 / 238 / 255 | 212 / 441 / 687 |
| z25 | order 25 | 25 | 229 | 216 |
| z50 | order 50 | 50 | 254 | 229 |
| z51 | order 51 | 51 | 255 | 229 |
| z101 | order 101 | 101 | 305 | 254 |

## Local search inside a family (`symls.py`, A4's measurement)

- **A move** flips one free part (an edge orbit), so states stay invariant and the core is never touched.
- **The objective** is the number of mono K8 through each orbit's first extra. It is 0 exactly when the colouring is
  K8-free: c204 has no mono K7, so every K8 holds at least two extras.
- **The kernel** `k8lib.c` counts K7s in a colour neighbourhood.
- **`test_symls.py`** checks four things:
  - the objective against lk on the induced neighbourhoods;
  - incremental flips against a rebuild;
  - invariance of states;
  - the twin start.
- **The twin start (`twin:V`).**
  - Extra g^i e0 copies g^i V's colours towards the core.
  - Each extra–extra edge gets the opposite colour to the corresponding core edge.
  - Then no mono K8 holds exactly two extras: their common neighbourhood lies inside one core vertex's neighbourhood,
    which is K6-free because c204 has no K7. This holds for any copies of distinct core vertices, symmetric or not.
  - The remaining K8s pair a c̄-clique A of copied vertices (|A| ≥ 3) with a c-clique B of the core, with every A–B
    edge coloured c.

## Results (2026-11-30)

**One big orbit is far from a zero:**

| family | start | best | time |
|---|---|---|---|
| z50 (K254) | twin:2 = 16,974 | 8,002 | 600 s |
| z51 (K255) | twin:0 = 26,608 | 5,769 | 600 s |
| z17a (K221) | twin:0/4/6 = 1,296 | 5, three times (2 orbits of K8s: one with 2 extras, one with 3) | 8–28 s, then flat |

**Small orbits reach zeros:**
- **z17a = K221.** perm_sat_up, started from the 5-state's phases (`phasehint.py`, core fixed), found a zero.
  - It took 2 complete assignments and 61,100 clauses.
  - Four counters give 0 (lk, repair start event, clique_census, repair_seed.py): `z17a.zero.txt`.
  - c204 plus one orbit of 17 symmetric extras.
- **z5k2 = K214.** 2 orbits of 5 under x → 95x, from twin:2,4: 1,088 → 0 in 11 steps (5.6 s). lk gives 0.
- **All at once does not scale.** z5k4 from a 4-orbit twin start went 12,428 → 768 in 200 s.

**The C engine (`symc.c`, `symc.py`; A4's search):**
- It keeps every mono K8 of the colouring with per-edge counts. A flip removes the K8s through the edge and adds
  the K6s of the common new-colour neighbourhood, exactly as `repair.rs` does.
- A move flips one part's edges in turn, so the delta is exact even when two edges of a part share a K8.
- Candidates are the parts that hold an edge of a current K8. Each step checks its count against the list
  ("bookkeeping drift").
- **Check against lk on z17a:** the twin start is 7,038 by both, and the best after 60 s is 17 by both (one orbit
  of K8s, where the Python search left two).
- The ladders use it by default (`OL_ENGINE=c`). With the C engine, `OL_SATMAX` counts all K8s (default 150).

**G-space orbit families (`gfam.py`, `gphase.py`, `goladder.py`; A5 with A3's symmetry):**
- New points join the 102-point Paley two-graph in orbits of g. Each point is an anti-twin vertex pair, so the
  colouring stays a double D(G''), as with Mathon's ∞.
- **perm_sat_up setup:**
  - generators: g^ (the lift on c204, shifting each new orbit) and σ;
  - ties (`perm_sat_up-20261130t`): ((p,0), v) is opposite to ((p,1), v);
  - the core fixed by the hint.
- **Twin start.** (p,0) copies x towards the core and (p,1) is its complement. The edge (p,0)–x must be blue: σ, the
  tie and c204's red anti-twin edges force it.
- **g3a = K210** (one orbit of 3 points, order 3): the twin start has 72 K8s, and perm_sat_up found a zero in 0.18 s
  (lk 0, every tie checked by `gfam.decode`).
- **`goladder.py`** adds one orbit (6 vertices) per rung. Each new orbit copies a core orbit, with the edges to older
  new vertices opposite to the original's. Candidates are ranked by their start's lk count and solved by perm_sat_up
  from phases.
- **`gsym.py`** runs symc on G-space families. Each tied part pair is one super-part, so flips keep the double. On
  rung 2 it matched lk: start 402 by both, best 72 by both.
- **Result: paired extras are much tighter than single ones; stopped 03:10Z.** Rung 2 (K216, the second orbit)
  never closed. The vertex orbit ladder passed K216 in 17 s.

  | candidate | start | search | perm_sat_up |
  |---|---|---|---|
  | V = 26 | 402 | 102 | timeout at 600 s |
  | V = 8 | 546 | 132 | timeout at 600 s |
  | V = 16 | 678 | 78 | stopped |

**Breakout weights (`symcw.c`; plan v3 B2, prototyped here). Measured win on orbit families.**
- **The method.**
  - Each mono K8 (vertex set and colour) carries a weight, starting at 1, kept in a hash table.
  - Moves minimise the weighted sum.
  - At a local minimum every current K8 gains 1 instead of a move being made.
  - The best state and the patience are judged by the plain count.
- **A/B** on the same input, the order-3 rung-10 start (K234, V = 42, 2,151 conflicts), plain `symc` against `symcw`
  running in parallel:

  | seed, time | plain | weighted |
  |---|---|---|
  | 11, 300 s | 60 | 72 |
  | 12, 900 s | 60 | **18** (688 breakouts) |
  | 13, 900 s | 60 | **21** (577 breakouts) |

- **Reading:** plain tabu sits at 60 every time. The weights need a few hundred breakouts to pay off, and then end
  about 3× lower. One improvement came 685 steps after the previous one, so weighted runs need long patience or
  time-only stops.
- The order-3 ladder runs on `symcw` from 03:20Z (`SYMC_BIN=symcw`, patience 1,500).
- **The weighted engine broke the rung-10 wall at 06:35Z: K234.**
  - Under plain symc, rung 10 had stalled at 60-states that 300 s windowed and 600 s full SAT finishes could not
    close.
  - Under symcw, four candidates got to 12–33 but their SAT finishes timed out.
  - The fifth, V = 2, went 2,619 → **0 by search alone** (1,191 s). lk gives 0. That is c204 plus 30 symmetric
    extras in 10 orbits of 3 (`o3-10.zero.txt`).
  - The ladder went on at rung 11 (K237).
- **Stopped 11-30 17:17Z at K234.**
  - About 22 rung-11 candidates went through symcw (25 min each). They ended at 12–438, and every SAT finish
    timed out at 600 s; every windowed finish was refuted in about 2 s.
  - A K237 would still be below K246, so the CPU went to the main route's descents.
  - **Bottom line for A3:** symmetric single orbits stall far below the ladder. The order-3 orbit ladder reached
    30 extras (K234) against the plain ladder's 42.

**The orbit ladder (`oladder.py`):**
- Each rung adds one orbit to the last zero. It starts by the copy-and-complement rule and searches the whole
  family.
- A stall at ≤ `OL_SATMAX` (60) goes to perm_sat_up from the best state's phases.
- **First rung: o5 rung 3 (K219):** 1,737 → 0 in 15 steps (18.5 s).
