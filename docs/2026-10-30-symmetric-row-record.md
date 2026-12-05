# New record count: 24,927 from a symmetric row (2026-10-30)

**Result.** Paley(281) plus one vertex whose row is invariant under the order-7 multiplier subgroup has
**24,927 monochromatic K8**. The previous record was **25,439** (graph 3334326, fleet, 2026-09-07), so this is
**512 lower (−2.0%)**. It was found in 18 s by tabu search over 41 orbit variables, and all 3 restarts reached it.
- Graph: `results/symmetric-row-min/paley281-h7-24927.bits` (282 vertices, 39,621 bits in the DB's edge_data
  layout), sha256 `ed1754a2…6dbd6f`.
- Row: `results/symmetric-row-min/h7-24927.row` (281 characters, `1` = red neighbour, 141 red).

**In the database since 2026-11-02 as graph 5578937** (the owner's call, made that day). It went in through
`POST /api/ramsey/graphs` as a snapshot row: `lineage_depth = 0`, full `edge_data`, `graph_hash` = the sha256 above,
`clique_count = 24927`, `subgraph_size = 8`, `identified_date = 2026-10-30`. The nightly prune keeps every
`lineage_depth = 0` row. The row was read back through the API: same sha256, and `clique_census` counts 24,927. It is
now the lowest `clique_count` of the 5,573,859 graphs on 282 vertices; the next is 25,439 (graph 3334326). No fleet
campaign was seeded from it.

**What it is not.** It is still Paley(281) + 1 vertex. Since 2026-10-11, QR is the unique completion of
Paley(281) − 0 (uncertified, see `project_frozen_paley_core`). So this shape can never reach 0, and a lower count here
does not move R(8,8). It is the best mono-K8 count known for a 282-vertex colouring, and a new seed far from the old
basin.

**Status (2026-11-02 14:00Z): the record looks final for Paley(281) + 1.** Details are in the dated sections at the
end. Nothing below 24,927 anywhere:
- **h1 optimum, by two dynamics.** 217 random-row 400-restart tabu-ILS runs (156, then 61 in lqueue3), and 4 tempering
  runs. Tabu reached the record several times from random rows. With a tabu quench, tempering reached it from random
  in 2 of 2 runs and then stayed in its funnel 85% of the time. Every other deep funnel is known: the h = 5 region
  (24,993 / 25,008 / 25,021) and the 25,113 funnel.
- **Locked against every one-vertex row rewrite.** That covers vertex 281 and all 281 core vertices (21 orbit
  representatives, SATLike), as well as single and pair flips (pair_scan) and a 1,000-stage offline fleet walk.
- **Core changes are priced out.** Every core flip creates exactly 784 core-only K8s. A flip saves at most 266
  record K8s, and re-optimising row 281 afterwards gains nothing.
- Not proven optimal: exact MaxSAT at 281 variables and 6M clauses is out of reach. Going lower needs a different
  core, and none is known.

## Why it works

Every record graph is Paley(281) plus vertex 281, with the core bit-identical to Paley(281). Graph 3334326 was
checked again here: deleting vertex 281 leaves exactly the QR graph in label order. Paley(281) has no mono K8,
so every mono K8 passes through the new vertex:

```text
count(row) = #(red K7 inside the row's red side) + #(blue K7 inside its blue side)
           = violated clauses of the extension CNF `k7free ext 281 7`
             (2,989,840 red + 2,989,840 blue K7 clauses, results/paley-extension-pilot/p281-r7.cnf)
```

`docs/2026-10-08-symmetric-extension-sat.md` restricted the row to be invariant under z ↦ hz, for h in a subgroup H of
the quadratic residues. That paper asked only whether a ZERO exists, and every H was UNSAT. Here the same restriction
is used to MINIMISE. Substituting x_v → y_orbit(v) maps each K7 clause onto an orbit clause. Counting how many K7s
land on each orbit clause gives a weight, so the weighted count of violated orbit clauses equals the exact count of the
expanded row. For |H| = 7 that is 41 variables and 725,160 weighted clauses.

**Why a month of search missed it.** The new row is at least **96 bit-flips** away from every image of the record row
that has the same count. The images are x ↦ ax + b with a a square (39,340 automorphisms), and the complement under
x ↦ cx + b with c a non-square. The plain Hamming distance is 143.

The work around 3334326 was all local:
- the fleet's single and pair moves with ILS kicks (1.77M stages on campaign 10 in October alone);
- about 180k exact MaxSAT/SAT windows (Codex, September);
- row windows, joint-row SATLike and forced core departure.

None of it constrains the row to a symmetric subspace, so none of it reaches this region.

## Verification

Three independent counts agree on **24,927**. Each counter also gave exactly 25,439 on graph 3334326, the control,
whose rebuilt bits are identical to the DB's edge_data.
1. `scripts/symmetric_row_min.py` expands the orbit row to 281 bits and recounts it against the full 5,979,680-clause
   CNF (`full_count`). It asserts equality with the weighted orbit count on every restart.
2. The worker kernel, `get_cliques_comprehensive` (the counter that produced every DB `clique_count`), is reached
   through `target/release/bound_headroom` on the 282-vertex bitstring.
3. `target/release/clique_census`, an independent increasing-order recursion.

## Tool

`scripts/symmetric_row_min.py`, run with conda's `python3` (numpy):
- `check ROW.json`: full-CNF count of a row.
- `search H RESTARTS STEPS SEED [INIT]`:
  - collapses the CNF onto the H-orbits with weights, runs tabu search with incremental make/break scores, and
    appends one line per restart to `results/symmetric-row-min/hH.jsonl`, with the expanded row;
  - H = 1 is the unrestricted row;
  - INIT starts every restart from a given row;
  - the CNF is cached as `results/symmetric-row-min/p281-r7.npz`.
- Cost per tabu step: 0.65 s at H = 1 (281 variables), 0.3 s at H = 2, about 0.06 s at H = 7.

## Running (2026-10-30 23:50Z)

`results/symmetric-row-min/sweep1.sh`, one search at a time at nice 10 beside the screen, about 2 h:
- |H| = 7 with fresh seeds, to confirm 24,927 is its optimum;
- |H| = 5 (57 variables) and |H| = 4 (71);
- the composite orders 10–140;
- |H| = 2 (141 variables);
- 2 × 3,000 unrestricted tabu steps from the 24,927 row.

## Next

- Run unrestricted descent (H = 1) from the best row of each subgroup. A symmetric optimum is a good seed, not
  necessarily a local minimum of the full problem. Twenty steps from 24,927 found nothing lower.
- Find the exact optimum for each small H with a weighted MaxSAT solver (`rc2.py` is in conda). At |H| ≥ 7 there are
  at most 41 variables. That says whether 24,927 is the best H-invariant row or only the best found.
- Apply the same symmetric minimisation to Paley(281) − v + 2 vertices, with both new rows invariant under an H that
  fixes v = 0. This is a larger space that contains Paley + 1 (take one new vertex equal to v).
- If the owner agrees: insert the graph and seed a fleet campaign from it. The fleet, paused since 10-08, would then
  descend from a new basin.

## Follow-ups (2026-10-31)

### Is 24,927 a local minimum? Yes, by every test available

- **Single flips:** `target/release/single-flip-check` evaluated all 39,621 single edge flips in 18 s
  (`results/symmetric-row-min/single-flips-24927.csv`). None improves. One is neutral: the new vertex's edge to
  vertex 0. Every core-edge flip costs at least +638. The self-check passed (sum of destroyed = 28 × base count).
- **Unrestricted tabu (H = 1):** 3,000 steps from the record row, 34 min, found nothing lower. A second restart from
  the same row was stopped as redundant.
- **SATLike:** `rowopt_pilot vertex … 281 600` made 439,136 moves on the new vertex's row in 600 s, including
  perturbed restarts, and found nothing lower (`rowopt-24927.log`).

### Every symmetric family (sweep1, sweep2)

Best count found per subgroup order h. Tabu means `search`; exact means `exact`, a proven optimum from pysat's
RC2Stratified. The "a" families are rows that complement under G's non-squares (x_cz = 1 − x_z); they need 8 | h.

| h | 140 | 70 | 35 | 28 | 20 | 14 | 10 | 7 | 5 | 4 | 2 | 1 (from record) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| vars | 3 | 5 | 9 | 11 | 15 | 21 | 29 | 41 | 57 | 71 | 141 | 281 |
| tabu best | 31,360 | 31,360 | 31,780 | 27,006 | 27,460 | **24,927** | 27,460 | **24,927** | 25,345 | 26,032 | 24,927 | 24,927 |
| exact | 31,360 | 31,360 | **31,360** | 27,006 | 27,460 | **24,927** | 27,460 (11-01, in 32 parts) | | | | | |

The h = 5, 4, 2 and 1 entries are from the wtabu sweep (`sweep3.log`, below); the numpy tabu had 26,207 at h = 2.

| anti family | 280a | 56a | 40a | 8a |
|---|---|---|---|---|
| vars | 2 | 6 | 8 | 36 |
| best | 31,360 (exact) | 27,006 (exact) | 27,460 (exact) | 27,006 (tabu) |

Rows invariant under a group that contains non-squares, without complementing, are far worse: 76,440 at h = 56 and
57,840 at h = 40.

- **The record row is invariant under the order-14 subgroup**, not just order 7, since h = 14 reaches it. With
  primitive root 3, its red side is vertex 0 plus the cosets 3^i·H14 for i ∈ {0, 1, 5, 6, 7, 11, 12, 13, 15, 19}
  (mod 20). That is 3 residue cosets (even i) and 7 non-residue cosets, with no further symmetry visible.
- **Tabu is unreliable on small rugged spaces.** At h = 35 (9 variables) it returned 31,780 in 5 of 5 restarts, but
  the optimum is 31,360 (RC2 and brute force over all 512 rows agree). At h = 2 it found only 26,207, although that
  space contains the 24,927 row. So the tabu bests at h = 5, 4 and 2 are upper bounds, not optima. Lower rows may
  exist there.
  - A quick variant test: tenure n/2 instead of about n/8 found the h = 35 optimum 10/10, but no setting won at
    every h.
- **24,927 is PROVEN optimal among rows invariant under the order-14 subgroup.** `exact 14` enumerates all 2^21
  rows in 66 s (`target/release/wexhaust`).
- **RC2 does not scale to these instances**: 100 s at 11 variables, 284 s at 21 variables (two-vertex, below), and
  it was stopped after 20 min at 15 variables (67k clauses). `exact` now enumerates every row in Gray-code order
  with `wexhaust` up to 26 variables, and keeps RC2 only above that. Proving h = 7 (41 variables) optimal is out of
  reach either way.

### New family: Paley(281) − 0 + two vertices (`scripts/two_vertex_min.py`)

Delete vertex 0 and add vertices x and y, with H-invariant rows and the x–y edge e. Mono K8s pass through x only,
y only (K7 clauses of the core), or both (a K6 of the core in e's colour inside both rows' e-sides).
- The 10,780,000 red K6 of the core are enumerated by translating the 235,200 through 0. Blue K6 are their images
  under a non-square multiplier. Both lists are checked to be cliques, and the counts match the 10-08 doc.
- Weights make the count exact, as before. The total weight is 2 × 5,830,720 K7 + 21,560,000 K6 = 33,221,440.
- The family contains every Paley + 1 graph (x = vertex 0). Started from the 24,927 row, it reproduces 24,927,
  and the graph's bits are byte-identical to `paley281-h7-24927.bits`.
- Tests: `scripts/test_two_vertex_min.py` and `scripts/test_symmetric_row_min.py`, using
  `python3 -m unittest` with conda's python.

| h | 140 | 70 | 35 | 28 | 20 | 14 | 10 | 7 | 5 | 4 |
|---|---|---|---|---|---|---|---|---|---|---|
| vars | 5 | 9 | 17 | 21 | 29 | 41 | 57 | 81 | 113 | 141 |
| two-vertex best | 31,360 | 31,360 | 31,360 (exact) | 27,006 (exact) | **27,000** | 24,927 | **27,000** | 24,927 | 25,345 | 26,032 |
| Paley + 1, same h | 31,360 | 31,360 | 31,360 | 27,006 | 27,460 | 24,927 | 27,460 | 24,927 | 25,345 | 26,032 |

**At h = 20 and h = 10 the two-vertex family beats every Paley + 1 row of the same symmetry: 27,000 against
27,460.** Neither new vertex is a copy of vertex 0. Each row differs from QR on 40 vertices (two order-20 orbits),
and the rows differ from each other on 80. Splitting vertex 0 into two perturbed copies helps. At h = 14, all 10
restarts return the 24,927 Paley + 1 graph, sometimes with x and y swapped.

At h = 7 and 5 the best two-vertex graph is the Paley + 1 record of that h (x = QR). At h = 4 it reaches the same
26,032 with x moved; whether the two graphs are isomorphic was not checked. **The two-vertex family is not below
24,927 at any h ≥ 4.** Its only wins are at h = 20 and 10, where Paley + 1 is far from its best.

### Rust engine: `target/release/wtabu` (src/bin/wtabu.rs)

- The same tabu as `Search.run`, with incremental make/break scores: a flip touches only the clauses that hold the
  variable.
- Both scripts' `rsearch H RESTARTS STEPS SEED TENURE KICK [INIT]` write a WCNF, run it, and re-verify its best row
  against the uncollapsed clauses.
- Speed per step: 1.6 ms at h = 7 and 2 ms at h = 5 on an idle core, against 60 ms and 100 ms in numpy. Under the
  screen's load at nice 10 the sweeps measured 2.3 ms at h = 4, 3.7 ms at h = 5, 6.8 ms at h = 2 and 8.9 ms at h = 1.
  It recounts every restart's best from scratch.
- Tests: `test_wtabu_cost_is_the_expanded_count`, `test_wtabu_finds_the_brute_force_optimum`.

**Calibration (20 restarts each, seed 7).** Hits of the best known count, by tenure (× variables) and kick:

| family | best known | 1/8 | 1/8 + kick | 1/4 | 1/4 + kick | 1/2 | 1/2 + kick |
|---|---|---|---|---|---|---|---|
| h = 35 (9 vars) | 31,360 (exact) | 0 | 0 | 0 | 1 | **20** | **20** |
| h = 7 (41 vars) | 24,927 | **17** | **17** | **18** | 14 | 4 | 4 |
| h = 5 (57 vars) | 25,345 | **16** | **17** | 11 | 4 | 1 | 3 |

Short tenure (n/8) is right for the families that matter, and kicks after 100 idle steps never help. The h = 35
miss is a tiny-space effect. Production sweeps use tenure n/8 with no kicks: `results/symmetric-row-min/sweep3.sh`
(h = 4, 2, 1 and 5) and `results/two-vertex-min/sweep2.sh` (h = 35 down to 4).

### wtabu production sweeps (finished 2026-10-31 04:29Z)

Tenure n/8, no kicks. Hits are restarts that reached the best count.

| sweep | h | vars | restarts × steps | best | hits | median | wall |
|---|---|---|---|---|---|---|---|
| one-vertex | 5 | 57 | 100 × 1,000 | 25,345 | 77/100 | 25,345 | 374 s |
| one-vertex | 4 | 71 | 100 × 1,500 | 26,032 | 37/100 | 26,068 | 351 s |
| one-vertex | 2 | 141 | 100 × 3,000 | 24,927 | 1/100 | 26,277 | 2,050 s |
| one-vertex | 1 (random) | 281 | 40 × 6,000 | 25,545 | 1/40 | 26,238 | 2,141 s |
| one-vertex | 1 (from record) | 281 | 20 × 6,000 | 24,927 | 20/20 | 24,927 | 851 s |
| two-vertex | 7 | 81 | 100 × 2,000 | 24,927 (x = QR) | 99/100 | 24,927 | 1,550 s |
| two-vertex | 7 (from record) | 81 | 20 × 2,000 | 24,927 (x = QR) | 20/20 | 24,927 | 324 s |
| two-vertex | 5 | 113 | 50 × 3,000 | 25,345 (x = QR) | 25/50 | 25,360 | 2,739 s |
| two-vertex | 4 | 141 | 50 × 3,000 | 26,032 (x moved) | 4/50 | 26,598 | 1,896 s |

- **Nothing below 24,927.** The h = 2 space contains the record and wtabu found it once in 100 random restarts; the
  other 99 ended between 25,519 and 26,719. Random h = 1 restarts are worse still (best 25,545). The record looks
  like a rare, deep basin rather than one of many near-equal rows.
- From the record, h = 1 tabu stays at 24,927 in 20 of 20 restarts of 6,000 steps.

### Pair moves: the record is pair-locked (`target/release/pair_scan`)

`src/bin/pair_scan.rs` evaluates every unit of a production stage (DUAL_EDGE_CARDINALITY_WITH_SINGLES: both-colour
single flips and red × blue pair flips) with the worker's hoisted path, the path hoist_equiv_replay proved identical
to the kernel. Checked against hoist_equiv_replay on a random 40-vertex k = 5 graph at slack 0 and +20 (same units,
improvements and best count), and the best move recounted independently with bound_headroom.

On `paley281-h7-24927.bits`, threshold base + 100, 3 threads, 9.8 s (`results/pair-scan/record-24927-slack100.log`):
- 392,495,531 units, **0 improving**.
- 15 units within +100, all single flips at vertex 281: the neutral (0, 281) and 14 at +61 (one orbit of the
  order-14 group).

So a fleet stage on the record would take a sideways or uphill step first.

### Offline fleet descent (`target/release/offline_descent`)

`src/bin/offline_descent.rs` repeats that scan as a walk: each stage moves to the lowest-count neighbour whose bits
were never a base (the QM's best-novel rule, with a hash set standing in for processed_graph_hashes), and flips 60
random edges when the walk goes 150 stages without beating its basin floor. Every new base is recounted from scratch
and must equal the scan's prediction. About 11 s per stage on 3 threads at nice 10. Tested on the 40-vertex graph
(1,223 → 85 in 400 stages, 19 kicks, final graph recounted by bound_headroom).

**Result (`results/offline-descent/record-s1/`, 1,000 stages from the record, seed 1, 2.7 h): no floor below 24,927.**
- Stage 1 takes the neutral (0, 281) flip; the walk then wanders a plateau of 281-row moves and drifts up: median
  25,068 over stages 1–100, 25,114 over 901–1,000. Only 133 of 996 moves touched a core edge.
- Each 60-edge kick (4 of them) sent the count to about 73,000, and the next 30–50 stages simply undid it, landing a
  little higher each time (basin floors 25,069, 25,081, 25,093, 25,101). Random core flips cost ≥ +638 each, so a kick
  sized for an ordinary campaign graph is pure noise here.

**The fleet record has the same shape.** All 25,439 mono K8s of graph 3334326 pass through vertex 281
(`pair_coupling`), so its other 281 vertices are K8-free too. The fleet's descents from Paley + 1 seeds were row
searches in effect, and the record's row is already far better than the one the fleet found. A fleet campaign seeded
from 24,927 would most likely behave like this walk: the remaining question is the row, not the core.

### Iterated local search on the row (wtabu `ils`)

`wtabu … [init|-] [ils]` and `symmetric_row_min.py ils H RESTARTS STEPS SEED TENURE FLIPS [INIT]`: every restart after
the first starts from the best row so far with FLIPS distinct random orbit variables flipped. Test:
`test_wtabu_ils_restarts_one_flip_from_the_best`. Rows below 24,927 are written to `hH-COUNT-ils-sSEED.row`.

**Result (`results/symmetric-row-min/sweep4.sh`, finished 08:15Z, 1.5 h, three lanes at nice 10): nothing below
24,927.** Tenure n/8, no kicks inside a restart. "Back" counts restarts that returned to 24,927.

| lane | h | start | flips | restarts × steps | back to 24,927 | best other | median |
|---|---|---|---|---|---|---|---|
| A | 1 | record | 10 | 60 × 3,000 | 60/60 | | 24,927 |
| A | 1 | record | 25 | 60 × 3,000 | 60/60 | | 24,927 |
| A | 1 | record | 50 | 60 × 3,000 | 29/60 | 25,108 | 25,167 |
| B | 2 | record | 5 | 100 × 2,000 | 100/100 | | 24,927 |
| B | 2 | record | 12 | 100 × 2,000 | 100/100 | | 24,927 |
| B | 2 | record | 25 | 100 × 2,000 | 84/100 | 25,366 | 24,927 |
| C | 1 | h = 5 best (25,345) | 15 | 40 × 3,000 | | **25,119** | 25,119 |
| C | 1 | h = 4 best (26,032) | 15 | 40 × 3,000 | | 25,598 | 25,707 |
| C | 1 | random h = 1 best (25,545) | 15 | 40 × 3,000 | | 25,427 | 25,427 |

- **The record is the bottom of a wide funnel.** Flipping 25 of the 281 bits at random always comes back to 24,927;
  flipping 50 comes back half the time. Nothing inside the funnel is lower.
- ILS does improve other seeds, but each stays in its own funnel. The best is **25,119** from the h = 5 row
  (`h1-25119.row`, not an image of the record: 110 bits from its nearest image under z ↦ az + b, 112 under multipliers
  alone; an earlier "122" here was wrong). It is the best saved row that is not the record. One 50-flip restart from the
  record ended at 25,108, but `ils` keeps only the best row of a run, so that row was not kept.
- So a lower row, if one exists, lies in another funnel. Finding it takes many independent starts, not deeper
  search from the record.

### Breadth: random h = 2 restarts on the M1, and the next-best order-14 rows (2026-10-31)

- **M1** (idle since the fleets were paused): `~/ramsey-sat/rowmin/run-h2.sh` runs `wtabu` on the h = 2 instance
  (141 variables, the same WCNF the script writes, sha256 `63d315ae…`) in 4 lanes at nice 10. Lanes 1–2 do 50
  restarts × 3,000 steps per chunk and lanes 3–4 do 15 × 10,000. Seeds are 1000 × lane + chunk. A step takes 3.8 ms on an
  M1 P-core alone, but 8.9 ms with all four lanes running: the lanes share memory bandwidth, and two macOS daemons
  (suggestd, mediaanalysisd, left alone) hold about two cores. That is about 1.6M tabu steps an hour, or 270 + 75
  restarts. The record turned up once in 100 restarts of 3,000 steps. `wtabu` now prints each restart's best row, so
  the basins can be told apart afterwards (`test_wtabu_restart_lines_carry_their_row`).
  Stop the sweep with `touch ~/ramsey-sat/rowmin/STOP` (done at 10:12Z; the lanes finished their chunk at 10:23Z).

  **Result (08:18–10:23Z, 780 restarts, 3.6M steps): nothing below 24,927, and h = 2 now looks solved.**

  | lanes | restarts × steps | hits of 24,927 | steps per hit |
  |---|---|---|---|
  | 1–2 | 600 × 3,000 | 3 | 600k |
  | 3–4 | 180 × 10,000 | 4 | 450k |

  Merged into classes of images (`canonical`), the 7 hits are the record (4) and its neutral-bit twin (3). Below
  25,600 the other classes are 25,409 (×1), 25,455 (×2), 25,496 (×6), 25,516, 25,517, 25,519 (×7), 25,525, 25,537 (×4),
  25,538 … 25,588. These are the basins the memetic runs found too. So the h = 2 landscape has the record, a gap of
  482, then a band of basins from 25,409 up. The 16 classes below 25,600 are the first seeds for h = 1 (below).
- **Next-best symmetric rows as seeds.** The record is the order-14 optimum. `symmetric_row_min.py top 14 4000`
  lists the 4,000 lowest of all 2^21 order-14 rows (`wexhaust WCNF K`, test `test_exhaust_top_lists_the_lowest_rows`).
  It merges rows that are images of each other under z ↦ az, plus complementing when a is a non-square
  (`canonical`, test `test_canonical_is_shared_by_count_preserving_images`).

  **Result: the record is an extreme outlier among order-14 rows.** The 4,000 lowest rows form 203 classes
  (`top-h14.jsonl`):

  | count | 24,927 | 25,886 | 27,006 | 28,833 | next |
  |---|---|---|---|---|---|
  | classes | 2 | 2 | 1 | 2 | ≥ 29,456 |
  | bits from the record | 0 / 1 | 28 | 84 | 28 | ≥ 42 |

  The pairs differ only in the neutral bit 0. 25,886 and 28,833 are two orbits (28 bits) from the record, so they sit
  in its funnel. 27,006 has only 10 images and is the order-28 optimum. So there are almost no symmetric seeds outside
  the record's funnel.

### Two-vertex family at h = 2, from the record (2026-10-31)

`two_vertex_min.py rsearch 2 6 3000 61 0.125 0 h7-24927.row` uses 281 variables (x's 140 orbits, y's 140, and e) and
15,799,070 weighted clauses. All 6 restarts of 3,000 steps ended at 24,927 with x = QR, in 474 s (26 ms per step under
load; `results/two-vertex-min/h2-from-record-s61.log`). Its moves include flipping vertex 0's edges to z and −z
together, a same-colour pair the pair scan does not cover. Moving x away from QR does not help near the record.

### Memetic tabu search (`wtabu memetic`, finished 2026-10-31 10:12Z)

Random restarts throw away everything a restart learned. A memetic search keeps a population and breeds it. This is
the scheme of MATS, the strongest known heuristic for low-autocorrelation binary sequences, another rugged
objective that is a sum of high-order monomials:
- a population of tabu-polished rows;
- binary-tournament parents, uniform crossover, and per-bit mutation with probability 1/n;
- each child is polished by steps/2 + U[0, steps] tabu steps;
- the child replaces the worst member if it is cheaper and not a duplicate.

Usage: `wtabu memetic WCNF POP GENS STEPS SEED TENURE [INIT]` and `symmetric_row_min.py memetic H POP GENS STEPS SEED
TENURE [INIT]` (writes `hH.jsonl` with the `gen` lines). Tests: `test_memetic_cost_is_the_expanded_count`,
`test_memetic_starts_from_init`, `test_memetic_finds_the_brute_force_optimum`. At h = 7 it reaches 24,927 in its
initial population (6 × 200 steps, 2.7 s).

`results/symmetric-row-min/sweep5.sh`: h = 2, population 30, 2,000 generations, 600 steps per child, seeds 1 and 2
at nice 10 on the M4. That is about 1.2M tabu steps per seed (5.1 ms a step), and each run took 1.7 h.

| seed | first population | path of the best | final population |
|---|---|---|---|
| 1 | 26,100 | 25,604 (gen 3), 25,537 (113), 25,519 (155), 25,455 (217), **25,409** (gen 246, 167k steps) | 25,409–25,583, stuck for the last 1,754 generations |
| 2 | 25,409 | 25,366 (gen 21), **24,927** (gen 38, 42k steps, 247 s) | 30 distinct rows, all 24,927 |

**Result: nothing below 24,927.** Seed 2's population filled up with images of the record and its neutral twin,
and no crossover of them produced anything lower. Seed 1 converged on the 25,4xx–25,5xx basins and never left.
- **Against random restarts** (the M1's h = 2 lanes below): pooled, memetic hit the record once in about 1.26M steps,
  and random restarts hit it once per 450k–600k steps. Seed 2 alone would look 13× faster, but seed 1 never
  got there, and two runs cannot separate the two methods. Seed 1 shows the known
  failure mode: the population loses diversity and every child polishes back into the same few basins. At these
  settings memetic search is no better than random restarts, so it was not scaled up.
- Its 25,409, 25,455, 25,516, 25,517, 25,519, 25,537 … are exactly the deep basins the random restarts find (below).

### Asymmetric rows: h = 1 ILS from every deep symmetric basin (2026-10-31)

After h = 2, the only part of the Paley(281) + 1 family that has not been searched hard is the unrestricted row
(h = 1, 281 variables). Two facts point there:
- The best non-record row, 25,119, is asymmetric. ILS at h = 1 took it down from the h = 5 optimum (25,345), a gain of 226,
  and it is lower than every non-record h = 2 basin (25,409 and up).
- It is unrelated to the record: 110 bits from the nearest image of it, exactly what a random row shows (20 random
  rows: 105–114, mean 110.25). The h = 5 seed it came from is 112 away and the random h = 1 best (25,545) is 80 away. `record_distance(row)` measures this, using
  `affine_images`/`canonical_affine`, which also merge translates z ↦ z + b. Those matter once no vertex is
  fixed. Tests: `test_affine_canonical_also_merges_translates`, `test_record_distance_is_zero_on_images_and_counts_flips`.

So the plan is symmetry-breaking descent from as many deep symmetric basins as possible:
- **M1:** `~/ramsey-sat/rowmin/run-h1.sh` runs `wtabu` ILS on the h = 1 WCNF (5,979,680 weight-1 clauses, sha256
  `59372859…`, written by `write_wcnf` with the identity orbit map), 40 restarts × 3,000 steps with 15 random flips between
  restarts, one seed at a time, in 4 lanes at nice 10. 676 MB per lane on the 8 GB M1.
  The first 16 seeds are one row per deep h = 2 class from the M1's random restarts (25,409 … 25,588, all recounted).
  A 200-step smoke test from the 25,409 seed already reached 25,366.
- **M4:** `sweep6.sh` collects seeds from the other families with `symmetric_row_min.py census H RESTARTS STEPS SEED
  TENURE` (test `test_census_merges_restarts_into_verified_classes`), at h = 5, 8, 10, 4, 7 and 8a, 300 random restarts
  each. Their deep classes join the M1's queue.

**Result for the 16 h = 2 seeds (M1, 10:23–11:35Z): nothing below 24,927, and nothing below 25,119.** The ILS bests
were recounted and merged into classes of images (`scripts/row_classes.py`, using `canonical_affine`). Logs and rows are
in `results/symmetric-row-min/m1-h1-ils/`.

| h = 1 class | 25,331 | 25,364 | 25,436 | 25,460 | 25,469 | 25,493 | 25,513 |
|---|---|---|---|---|---|---|---|
| h = 2 seeds that end there | 3 | 6 | 1 | 2 | 2 | 1 | 1 |
| bits from the record | 105 | 93 | 104 | 103 | 92 | 88 | 106 |
| bits from 25,119 | 98 | 94 | 94 | 94 | 99 | 100 | 98 |

- Breaking the symmetry gains 36–240 per seed (25,496 → 25,460, 25,571 → 25,331). Different h = 2 basins often fall
  into the same h = 1 funnel: six of them end at the same 25,364 class.
- Every funnel bottom is 88–106 bits from the record, almost as far as a random row (mean 110), and 92–100 bits from
  25,119. These are separate funnels, none of them near the record's.
- The h = 5 census (300 restarts, 2,433 s) is 25,345 ×298, 25,360 and 26,240. The h = 4 census (3,799 s) is 26,032 ×187,
  26,068 ×37, 26,076 ×64, 26,196 ×4 and five classes above 26,300. So h = 5 and h = 4 are effectively solved too, and
  neither gives a seed below 25,345. Their next classes (h5-25360, h5-26240, h4-26068, h4-26076) and a re-run of
  h5-25345 with a different seed are queued on the M1.
- A seed's own count does not predict where it ends up (see the h = 5 seeds below: 26,240 ended at 25,021). What
  matters is the region a seed starts in.

**Result for the h = 4 and h = 5 seeds (M1, `wtabu_flat`, 11:38–11:41Z): a new best non-record row, 25,021.**
(`m1-h1-ils/bests-from-h45.txt`, `classes-from-h45.txt`; row saved as `h1-25021.row`, recounted.)

| seed | h = 1 ILS best | bits from the record | bits from 25,119 |
|---|---|---|---|
| h5-26240 (an h = 5 class hit once in 300) | **25,021** | 105 | 45 |
| h5-25345, re-run with another random seed | 25,119 (the same row as before) | 110 | 0 |
| h5-25360 | 25,164 | 110 | 12 |
| h4-26068 | 25,949 | 104 | 96 |
| h4-26076 | 26,015 | 100 | 98 |

- 25,021 is 94 above the record and 98 below 25,119. It is asymmetric (its only count-preserving self-map is the
  identity) and has 136 red neighbours, against the record's 141.
- **The h = 5 rows lead into one deep region that is not the record's.** 25,021, 25,119 and 25,164 are 12–45 bits from
  each other, but every one is 105–110 bits from the record. Rows from h = 2 and h = 4 seeds end 92–100 bits from
  25,119, in other funnels, and 300+ higher.
- From 26,240 the first restart reached only 26,207. A 15-flip kick then reached 25,021 in restart 2, and the next 37
  restarts stayed there. So which funnel a seed finds is partly luck, and more seeds and kicks in this region are
  cheap now.
- Next (from 11:42Z):
  - M1: 32 random h = 5-invariant rows (`h5r-NN`, not polished) queued as seeds.
  - M4: `sweep7.sh` first runs a census of many distinct h = 5 local minima (200 restarts × 300 steps, more seeds),
    then deeper ILS inside the region: from 25,021 with 25 and 40 flips, and from 25,119 with 25, each 100 × 3,000
    steps.
  - The M4's 100k-step random h = 1 lane was stopped after 3 chunks to make room.

### `wtabu_flat`: the h = 1 step is about 10× cheaper (2026-10-31)

At h = 1 a `wtabu` step costs 4 ms on an idle M1 core and 9–15 ms under load. Almost all of that is memory latency, not
arithmetic. A flip visits the ~149k clauses holding the variable three times, and each visit goes through
`clause_of[inc[k]]` into 170 MB arrays, so a step is about 450k random DRAM reads.

`src/bin/wtabu_flat.rs` is the same search for instances whose clauses all have one size and one target, which is
exactly the h = 1 instance. Each variable's incidence list stores, per clause, the clause id, its target and the other
6 members inline (16 bytes). A flip then streams its own list (2.4 MB) and makes one random access per clause, to a
one-byte `own` counter (6 MB in all). It reads the member list only when that counter goes through k − 2, k − 1 or k,
and the list is already in the record. Memory is about 800 MB per process, against `wtabu`'s 676 MB.

It refuses other instances (mixed sizes, mixed targets within a clause, repeated variables) with exit code 2.

- **Same output.** It makes the same random draws and computes the same integer scores, so its trajectories are
  identical, not just similar. `scripts/test_wtabu_flat.py` diffs its output against `wtabu`'s on random uniform
  instances: kicks, ILS from an init row, and size-3 clauses, plus the two refusals. On the real `h1.wcnf` the outputs
  are identical, apart from timings, for:
  - 2 × 1,000 steps of ILS from the 25,409 seed;
  - 2 × 2,000 steps from random rows with kick 300, run twice.

  The M1 build (`rustc --edition 2021 -C opt-level=3 -C target-cpu=native`) prints the same lines as the M4.
- **Speed** (M4 with the screen's 16 processes running, nice 10, runs alternated A B A B): a 2,000-step restart took
  21.7, 23.6, 26.4 and 30.7 s with `wtabu`, and 1.6, 2.2, 2.3 and 2.4 s with `wtabu_flat`. That is about 12×, or
  ~1 ms a step. On the M1, with the four old lanes still running, 1,000 steps took 1.8 s, against about 9 s.

**What it is running (from 11:38Z):**
- **M1:** `run-h1f.sh` replaced `run-h1.sh` (STOP1). The 4 seeds that had just started were killed and re-queued;
  `wtabu_flat` would have produced the same results.
  - Seeds come first: the same ILS, 40 × 3,000 steps with 15 flips.
  - When the queue is empty, each lane runs one chunk of random-row restarts: lanes 1–2 do 10 × 10,000 steps and lanes
    3–4 do 4 × 30,000, into `rand-TAG-LANE-CHUNK.log`.
  - Stop with `touch STOP2`.
- **M4:** `results/symmetric-row-min/rand-h1.sh` runs one lane of 100,000-step random restarts at nice 10, into
  `rand-h1/`. It uses a copy of the binary, `wtabu_flat.run`.

The random restarts are a calibration. At h = 2, random restarts reach the record about once per 450k–600k steps, but
no h = 1 run from a random row has ever reached it: the best of 40 × 6,000 steps was 25,545. If h = 1 search can
rediscover the record at some measurable rate, a long run that finds nothing lower says something about the asymmetric
rows. If it cannot, the asymmetric space is still effectively unsearched, and that would call for a better method, not
just more steps.

### The h = 5 region: 24,993 (2026-10-31, from 11:45Z)

**Result: a row of 24,993, 66 above the record, found twice independently. Nothing is below 24,927 yet.**
(`results/symmetric-row-min/h1-24993.row`, recounted.)
- From M1 seed `h5r-10`, one of 32 random h = 5-invariant rows (unpolished), with h = 1 ILS of 40 × 3,000 steps and
  15 flips.
- From M4 `sweep7.sh`, ILS from 25,119 with 25 flips, 100 × 3,000 steps.

The two rows are images of each other (`canonical_affine`). They are 105 bits from the record and 22 from 25,119.

| source | seeds | below 25,100 | below 25,300 | best |
|---|---|---|---|---|
| h = 2 deep classes | 16 | 0 | 0 | 25,331 |
| h = 4 classes | 2 | 0 | 0 | 25,949 |
| h = 5 census classes (3,000-step polish) | 3 | 1 | 3 | 25,021 |
| random h = 5-invariant rows | 32 | 2 | 3 | **24,993** |

- **Short census at h = 5** (`sweep7.sh` part 1, 200 restarts × 300 steps, 134 s): 50 classes (`census-h5-s7.jsonl`),
  from 25,345 ×64 up to 26,550. The 47 not already run were queued on the M1 as `h5s-COUNT-RANK`.
- **ILS inside the region** (`sweep7-ils-*.log`, 100 × 3,000 each): from 25,021 with 25 flips and with 40 flips, both
  stayed at 25,021. From 25,119 with 25 flips it reached **24,993**.
- **The region is a tight cluster.** Aligned to their nearest images, the elites sit 13–42 bits from 24,993: 25,082
  (13), 25,119 (22), 25,274 (27), 25,164 (30), 25,021 (42). Every one is 105–111 bits from the record. The rows also
  stay close to h = 5 symmetry: about its best centre, 25,119 is 12 bits from an h = 5-invariant row, and 25,021 is
  28 bits from one centred at 219. A random row is about 75 bits from any, and the record 84.

**Next (running):**
- **M1:** 64 more random h = 5 rows (`h5r-32…95`), then the 47 `h5s` census classes. Also 45 crossover children
  (`c5x-A-B-J`), which the lanes take first:
  - each child is a uniform crossover of two of the six elites, at the bits where the aligned pair differs;
  - three children per pair, each polished by the same 40 × 3,000 ILS.
- **M4:** `sweep8.sh`, two lanes:
  - ILS from 24,993 with 15, 25 and 40 flips;
  - ILS from 25,082, 25,164 and 25,274 with 25 flips.

**`sweep8` result (finished 12:03Z): 24,993 is the bottom of the region's funnel.** 100 × 3,000 steps per job:

| start | flips | best | restarts ending at 24,993 | next |
|---|---|---|---|---|
| 24,993 | 15 | 24,993 | 98 | 24,995 ×2 |
| 24,993 | 25 | 24,993 | 87 | 24,995 ×7 |
| 24,993 | 40 | 24,993 | 52 | 24,995 ×12 |
| 25,082 | 25 | 24,993 | 69 | 24,995 ×10 |
| 25,274 | 25 | 24,993 | 55 | 24,995 ×2 |
| 25,164 | 25 | 25,119 | (48 at 25,119) | 25,125 |

The first crossover children on the M1 also all come back to 24,993. So the h = 5 region behaves like the record:
one funnel, now bottomed out, 66 above the record. The landscape so far has two deep funnels, the record (24,927,
order-14 symmetric) and this one (24,993, asymmetric but near h = 5 symmetry). Every other row found below 25,331
belongs to one of them: 25,108 to the record's funnel (a 50-flip ILS restart), and 25,021, 25,082, 25,119, 25,164 and
25,274 to this region (all within 42 bits of 24,993).

**Next: other symmetric families as seeds.** Does a random row from another family lead somewhere new, the way h = 5
did? On the M1, 24 random unpolished rows each from h = 2, 4, 7, 10, 14 and 8a (`fam-hH-NN`, 144 seeds, run first).
The 42 h = 5 census seeds that had not started moved to a 2-lane queue on the M4: `queue-h1.sh`, with `queue/seeds`,
`queue/claimed` and `queue/ils-*.log`, the same claim-by-mkdir as the M1. On the M1 they were marked claimed with
mkdir, so nothing was deleted and no seed runs twice.

**Control: is it the symmetric start or the ILS?** A single random-row tabu run at h = 1 is weak. Of 77 restarts
(74 on the M1 at 10k/30k steps, 3 on the M4 at 100k), the best was 25,522 and the median about 26,100. ILS from random
h = 5 rows did far better: 2 of 32 ended below 25,100. To separate the two effects, 24 fully random rows (`fam-h1-NN`)
were queued with the same ILS (40 × 3,000 steps, 15 flips). Helper: M1 `~/ramsey-sat/rowmin/bests.sh PREFIX [count]`
lists finished seeds with their best.

**Crossover children (M1, finished 12:08Z): nothing below 24,993.** The 45 children of the six aligned elites ended
at 24,993 ×17, 25,008, 25,018 ×4, 25,021 ×6, 25,075, 25,078, 25,082, 25,088, 25,119 ×8, 25,145, 25,164 ×3 and 25,274
(logs in `m1-h1-ils/ils-c5x-*.log`). Recombining the region's elites only finds the region's own local minima again.

**All 47 h = 5 census classes as seeds (M4 `queue-h1.sh` and M1, finished 12:31Z): nothing below 24,993.** Best per
seed: 24,993 (from class 25,665), 25,021, 25,078, 25,113, 25,119 ×4, 25,197, 25,209, 25,327, then 25,453 … 25,7xx
(`queue/ils-h5s-*.log`). The h = 5 region's floor stays 24,993.

**`sweep6` census, complete (finished ~12:20Z)**: 300 random restarts per family, merged into classes of images.

| family | classes | lowest (hits) |
|---|---|---|
| h = 5 | 3 | 25,345 (298), 25,360, 26,240 |
| h = 4 | 9 | 26,032 (187), 26,068 (37), 26,076 (64), … |
| h = 7 | 4 | **24,927** (139 + 158: the record and its twin), 27,552, 31,486 (2) |
| h = 8 (contains non-squares) | 2 | 36,118 (288), 36,316 (12) |
| h = 10 | 3 | 27,460 (297), 31,360, 34,790 (2) |
| h = 8a | 2 | 27,006 (140), 27,168 (160) |

The families with 57 or fewer variables are solved for practical purposes: one or two classes take almost every
restart. None has a non-record class below 25,345.

The family breadth test is split between the machines. The M1 runs `fam-h1`, `h10`, `h14`, `h2` and `h4`. The M4
queue runs `fam-h7` and `fam-h8a`, which were marked claimed on the M1 first.

### Which symmetric starts reach which funnel (family breadth test, finished 13:02Z)

24 random unpolished rows per family, each followed by the same h = 1 ILS (40 × 3,000 steps, 15 flips; M1
`run-h1f.sh` plus the M4 `queue-h1.sh`). Logs: `m1-h1-ils/fam/`, best per seed: `m1-h1-ils/fam/bests.txt`. Every
row listed was recounted.

| start family (vars) | best results, 24 seeds | deep funnels reached |
|---|---|---|
| h = 14 (21) | **24,927 ×5**, 25,125, 25,232, 25,357 … | the record (5); h = 5 region (25,125 is 23 bits from 24,993) |
| h = 7 (41) | 25,113, 25,265, 25,377, 25,438 … | a third funnel, **25,113** (99 bits from the record, 85 from 24,993) |
| h = 5 (57), from the earlier 32 | **24,993**, 25,082, 25,274, 25,387 … | h = 5 region (3) |
| h = 4 (71) | 25,021, 25,553, 25,596 … | h = 5 region (25,021 itself) |
| h = 10 (29) | 25,438, 25,489, 25,499 … | none |
| h = 2 (141) | 25,402, 25,429, 25,458 … | none |
| h = 8a (36) | 25,384, 25,501, 25,522 … | none |
| **h = 1, fully random (control)** | 25,330, 25,340, 25,526 … | **none** |

- **The symmetric start matters within a 40-restart budget.** With the same ILS, 24 fully random rows never got below
  25,330. (Corrected 18:50Z: with 400 restarts a fully random row did reach 24,993; see "Long ILS from random rows".
  Symmetric starts are a shortcut, not a requirement.)
  Symmetric starts reach the deep funnels: h = 14 reaches the record 5 times in 24, and h = 5 the region 3 times in 32.
- The deep funnels found so far are:
  - the record, 24,927, reached from h = 14 (and polished h = 2/7/14);
  - the h = 5 region, 24,993, reached from h = 5, h = 4 and h = 14;
  - a third funnel, 25,113 (`h1-25113.row`), reached from h = 7 and from one h = 5 census seed (the same class).
- **`sweep9`** (M4, deeper ILS outside the two deep funnels, 100 × 3,000 steps per job):
  - 25,113 returns to itself with 15, 25 and 40 flips (98, 91 and 75 of 100 restarts), so it is that funnel's floor;
  - 25,265 with 40 flips reaches 25,184;
  - 25,384 with 25 flips reaches 25,358.
- Deep results are first reached anywhere from restart 0 to restart 39 of the 40 (24,993 at restart 17, 25,082 at
  36), so the 40 restarts per seed are worth keeping.

**Large run (from 13:05Z, about 4 h on both machines):** more samples per family to reach rarer funnels.
- **M1:** after the 56 remaining random h = 5 rows, 200 random h = 7 rows (`g-h7-NNN`), 100 h = 4 and 100 h = 10.
- **M4 queue (3 lanes):** 100 random h = 20 rows and 60 random h = 28 rows, then every non-record class of
  `top-h14.jsonl` (201 rows, `t14-RANK-COUNT`). Those are the lowest order-14 rows, the most promising h = 14 starts.

**Large run, M4 half (finished 15:34Z): nothing below 24,927, no new funnel.** Best per seed:
`queue/bests-g-t14.txt` (name, best, restarts). Every row below 25,300 was recounted and placed with
`scripts/row_classes.py FILE h1-24993.row h1-25021.row h1-25113.row`, which now takes reference rows.

| start | seeds | record | below 25,150 (not the record) | 25,150–25,299 | 25,300–25,499 | 25,500 and up |
|---|---|---|---|---|---|---|
| random h = 20 | 100 | 0 | 2: **25,008** ×2 (one class) | 1 | 8 | 89 |
| random h = 28 | 60 | 0 | 1: 25,021 (the 25,021 class itself) | 1 | 4 | 54 |
| `t14` (201 lowest order-14 classes) | 201 | **109** | 1: 25,128 | 6 | 5 | 80 |

- **25,008 (`h1-25008.row`) is a new elite of the h = 5 region,** 19 bits from 24,993 and 110 from the record. h = 20
  contains the order-5 subgroup, so this is the h = 5 region reached from a smaller family. The 25,021 row reached
  from h = 28 is the same class as `h1-25021.row` (0 bits).
- The other t14 results below 25,300 are satellites of known funnels or isolated:
  - 25,128 and 25,163 lie 11 and 27 bits from 25,113;
  - 25,175 and 25,222 lie 19 and 22 bits from 25,021;
  - 25,232 ×2 and 25,277 are 84–101 bits from everything known, but 300 above the record.
- **The record's funnel captures most order-14 starts, and the better the start, the more often.** By start rank:
  31/40 for ranks 2–41 (h = 14 counts 25,886–31,738), 28/40, 18/40, 17/40 and 15/40 for ranks 162–201
  (33,866–34,160). The other starts stay above 25,500. Nothing in the order-14 neighbourhood leads below the record.

**Next on the M4 (from 15:40Z): every row of the small families.** `scripts/family_seeds.py OUTDIR PREFIX FAMILY…`
(test `scripts/test_family_seeds.py`) enumerates all 2^n orbit rows of each family, counts them and merges images
(`canonical`; a symmetric row's only fixed point is 0, so multipliers are enough). It writes one seed per class,
lowest count first, as `e-RANK-hFAMILY-COUNT.row`. Families 28, 35, 70, 140, 40a, 56a, 280a, 40, 56 and 280 give
**310 classes**: 208 h = 28, 66 h = 35, 18 h = 40a and 18 h = 40. The rest are images of those rows: 56a and
56 rows are h = 28 rows, and 70/140/280(a) rows are h = 35 or h = 28 rows. All 310 run through the same h = 1 ILS in
the M4 queue (3 lanes, about 2 h), so every symmetric family has now been used as a start.

**Large run, M1 half (finished 17:06Z): nothing below 24,927, no new funnel.** 400 random rows through the same ILS.
Logs: `m1-h1-ils/g/`, ranking `m1-h1-ils/g/bests.txt`. Rows below 25,300 were recounted and placed as above.

| start | seeds | record | below 25,150 (not the record) | 25,150–25,299 | 25,300–25,499 | 25,500 and up |
|---|---|---|---|---|---|---|
| random h = 7 | 200 | **2** | 4: 25,021 ×3, 25,075 | 3 | 15 | 176 |
| random h = 10 | 100 | 0 | 2: 25,021, 25,113 | 0 | 10 | 88 |
| random h = 4 | 100 | 0 | 0 | 2 | 5 | 93 |

- Every deep result belongs to a known funnel:
  - **25,021 is a common stopping point**: the same class is reached from h = 4, 5, 7, 10 and 28;
  - 25,075 is 14 bits from 24,993;
  - 25,113 (from h = 10) is the 25,113 class itself;
  - 25,249 (h = 4) is 16 bits from 25,113.
- **Totals for the large run (761 seeds), counting results below 25,150:** the record 111 times, the 24,993 region
  8 times (25,008 ×2, 25,021 ×5, 25,075) and the 25,113 funnel twice (25,113, 25,128), but no fourth deep funnel. Of the 3 deep funnels, the record is reached most often and is also the lowest.

### Neighbourhood-pattern rows: a dead end (`scripts/pattern_rows.py`, 17:15Z)

The new vertex's edge to x is a function of x's Paley adjacency to a small random core set T. Vertices with the same
pattern share a variable, and each member of T has its own, so `collapse` gives an exact instance with at most
2^|T| + |T| variables. These rows have no multiplier symmetry, so they sample row space the families above miss. Test:
`scripts/test_pattern_rows.py` (with T = {0} the family is h = 140 and the optimum is 31,360). Results go to
`pattern-rows.jsonl`.

| \|T\| | variables | samples | best (method) |
|---|---|---|---|
| 3 | 11 | 3 | 31,360 every time (exact) |
| 4 | 20 | 3 | 31,360 every time (exact, about 160 s each) |
| 6 | 70 | 2 | 31,360, 32,360 (tabu 20 × 1,000) |
| 7 | 122–125 | 2 | 30,858, 31,239 (tabu 10 × 2,000) |

**The optimum is copying one vertex's row** (31,360, 84 bits from the record), even though copying is only one of
the family's rows. Symmetric families with the same number of variables reach 27,006 (11 variables) and 24,927
(21). The multiplier structure is what makes small families good; Paley adjacency to random vertices does not help.

### Projection seeds: a dead end (`scripts/projection_seeds.py`, 17:40Z)

Idea: take an image of a deep row and project it onto another family's orbits by majority vote. The result would be
a symmetric start shaped by that deep row. Projecting *random* images does not work: a translate's symmetry centre
is not 0, so the 288 trial seeds landed 68–116 bits from their source (counts 31,290–77,550), like random rows; they
were not queued. The script instead takes the images that lose the fewest bits. That number, over all 78,680 images,
is the real result:

| source | h = 2 | h = 4 | h = 5 | h = 7 | h = 10 | h = 14 |
|---|---|---|---|---|---|---|
| record 24,927 | 0 (itself) | 80 | 84 | 0 (itself) | 84 | 0 (itself) |
| 24,993 | 47 | 73 | **11** | 79 | 63 | 79 |
| 25,113 | **44** | 70 | 59 | 83 | 84 | 97 |

- **A deep row is close to at most one kind of symmetry.** The record is exactly order-14 symmetric, 24,993 is 11
  bits from an h = 5 row, and 25,113 is 44 bits from an h = 2 row, even though it was found from h = 7 starts.
- From any other family the nearest rows are 59–97 bits away, about as far as random rows, so cross-family projections
  are not a new kind of start. Test: `scripts/test_projection_seeds.py` (the 3 nearest h = 5 classes to the record are
  all 84 bits from it).

### Mixed-symmetry families: poor (`scripts/mixed_rows.py`, census in `mixed-census.log`)

These rows are invariant under the order-a subgroup on the residues and under order b on the non-residues
((a, b) ≅ (b, a)); test: `scripts/test_mixed_rows.py`. The idea was to combine the record's order-14 structure with
the h = 5 region's. A tabu census (40 × 600 steps per family) shows these families are far worse than the symmetric
ones. Different symmetries on the two halves break the weight concentration that makes symmetric families good.

| (a, b) | vars | best (hits of 40) | what the best is |
|---|---|---|---|
| (14, 14) control | 21 | 24,927 (17) | the record (h = 14) |
| (2, 7) | 91 | 24,927 (3) | the record (it is h = 2 and h = 7 invariant) |
| (4, 14), (4, 7) | 46, 56 | 27,006 | the h = 28 optimum, which both contain |
| (4, 5), (2, 5) | 64, 99 | 27,460 | the h = 20 / h = 10 optimum |
| (10, 14) | 25 | 31,360 | a copy of a vertex (h = 140) |
| (5, 7) | 49 | 29,147 | the best genuinely mixed row, 4,220 above the record |
| (7, 10), (5, 14) | 35, 39 | 32,606, 32,900 | mixed |
| (5, 28), (7, 20), (4, 35), (14, 20) | 34, 28, 40, 18 | 36,570–38,740 | mixed |

No mixed family has a mixed row below the symmetric rows it contains. They were not used as ILS seeds.

**Every small family as a start (M4 queue `e-*`, 310 seeds, finished 17:54Z): nothing new.** Best per seed:
`queue/bests-e.txt`. The record ×2 (from the h = 28 classes 35,238), then 25,021 (the 25,021 class), 25,113 (a
*different* row from the 25,113 funnel's floor: 10 bits from 24,993, so a satellite of the region), 25,174 (17 bits
from 25,113), 25,262 (isolated) and 35 seeds at 25,300–25,499. The other 269 stayed at 25,500 or higher. Every
symmetric family has now been used as a start.

### Crossover between funnels (`scripts/cross_seeds.py`, finished 18:07Z)

B is aligned to A: the images of B nearest to A. A child takes B's bit on a fraction f of the bits where they differ
(f = 1/2 is a uniform crossover, other f are points on the path). Test: `scripts/test_cross_seeds.py`. For each pair,
2 alignments × f ∈ {0.25, 0.5, 0.75} × 4 children, each through the usual h = 1 ILS.

| A × B (bits apart) | f = 0.25 | f = 0.5 | f = 0.75 |
|---|---|---|---|
| record × 24,993 (105, M4) | record 8/8 | record 2/8, others 25,519–25,997 | 24,993 8/8 |
| record × 25,113 (100, M1) | record 8/8 | record 1/8, 25,113 2/8, others 25,514–25,878 | 25,113 8/8 |
| 24,993 × 25,113 (85–88, M1) | 24,993 7/8, 25,018 | 24,993 3/8, 25,021, 25,113, 25,236, 25,530, 25,563 | 25,113 8/8 |

**Children return to whichever parent they started nearer.** From the midpoint most fall into neither funnel. Of 72
children, none ended below its better parent, so there is no deeper funnel between any two of the three. M1 logs:
`m1-h1-ils/x/`.

### Long ILS from random rows (`long-h1.sh`, M4, finished 18:47Z): deep funnels do not need symmetric starts

Is the optimizer strong enough to find deep funnels without a symmetric start, given 10× the budget? 12 fully
random rows, each with 400 restarts × 3,000 steps (15 flips, tenure n/8), into `long-h1/L-N.log`, about 13 min each.
The 40-restart control never went below 25,330.

| run | best after 40 restarts | best after 400 | reached at restart |
|---|---|---|---|
| **L-4** | 25,708 | **24,993** (the 24,993 class itself, 0 bits) | 280 |
| L-5 | 25,982 | 25,295 | 347 |
| L-7 | 25,356 | 25,305 | 186 |
| L-10, L-3, L-2, L-11, L-1, L-12, L-9, L-6, L-8 | 25,408–26,080 | 25,408–25,796 | 2–304 |

- **A fully random row reached the h = 5 region's floor**, so "deep funnels need a symmetric start" was wrong. With
  40 restarts it holds; with 400 the ILS keeps hopping to deeper funnels (L-4 was 25,708 at restart 40). Symmetric starts
  are a shortcut into the deep funnels.
- Improvements come late: 5 of the 12 bests were found after restart 180. So the 40-restart runs above stopped early,
  and their mid-level endpoints may lead deeper too.
- **M1, 8 more random long runs (finished 19:02Z, `m1-h1-ils/long-h1/`):** L-8 also reached the 24,993 class (0 bits),
  at restart 206 (25,711 at restart 40). The others ended at 25,377–25,821.
- So **2 of 20** random long runs reach the h = 5 region's floor, and none reaches the record or 25,113. The region is
  the deep funnel a random row finds most easily. The record's funnel is reached mainly from order-14 starts.

**Next (from 18:55Z), long ILS on both machines** (`queue-h1n.sh WCNF LANES RESTARTS QDIR`, a copy of `queue-h1.sh`
with the restart count and queue directory as arguments; M1 copy `~/ramsey-sat/rowmin/queue-h1n-m1.sh`):
- **M4 `lqueue/`, arm A:** the 48 lowest of 121 distinct mid-level endpoints of all 1,563 earlier 40-restart runs
  (25,175–25,4xx, each more than 40 bits from the record, 24,993 and 25,113), continued to 400 restarts.
- **M1 `~/ramsey-sat/rowmin/lqueue/`, arm B:** 8 more random long runs (`long-h1/`), then 40 random rows (`B-NN`).
- Watchers on both machines cover the new logs.

### Long ILS queues (`lqueue/`), results (M4 finished 10-31 ~22:00Z; M1 finished 11-01 21:41Z)

Every deep result is an exact member of a known class (0 bits, `scripts/row_classes.py` against the record,
`h1-24993.row`, `h1-25021.row` and `h1-25113.row`). Nothing went below 24,927.

| arm | runs | deep results (< 25,150) |
|---|---|---|
| A, M4: 48 mid-level endpoints → 400 restarts | 48 | **record 24,927** from A-37 (a 25,357 h = 28 endpoint) at restart 191; 24,993 class (A-01, from 25,175, at restart 15); 25,021 class (A-05, at restart 283) |
| B, M1: random rows, 400 restarts | 36 complete, 4 partial | **record 24,927** from B-03 at restart 295; 25,021 class (B-09, at restart 8); B-16 to B-39 nothing below 25,232 |

- **A fully random row reached the record itself.** This is the first time without a symmetric start. With
  arm B and `long-h1/`, 56 random long runs give: record 1, the h = 5 region (24,993 or 25,021) 3, 25,113 0.
- In arm A, 33 of 48 endpoints never improved in 360 more restarts, and 15 did, 12 of them after restart 40. Mid-level
  endpoints are no better starts than random rows: 3/48 deep vs 4/56.
- The M1 rebooted at 21:27Z on 10-31 (macOS 27.2 installed itself) and killed the queue. B-12 to B-15 stopped at
  190–199 restarts, ending above 25,150. The queue was restarted 11-01 20:19Z for B-16 to B-39 (4 lanes). B-12 to B-15
  stay claimed. M1 logs: `m1-h1-ils/lqueue/`.
- **A mid-level attractor:** one 25,232 class (88 bits from the record) ended 6 runs, 3 random and 3 in arm A.
  It is the most common end above the deep funnels, not a way down.
- **Reading:** the landscape has three deep funnels, and long ILS finds them from anywhere at about 1 run in 15 (7 of 104). If
  there were a fourth, deeper funnel with a basin of similar size, 104 long runs should have hit it a few times.
  It hit only the known three. A deeper row, if one exists, has a much smaller basin.

### Deep improvement-only ILS (`deep-ils.sh`, M4, from 11-01 20:19Z)

`deep-ils.sh WCNF LANES QDIR` runs the lines "NAME ROW KICK RESTARTS" of `QDIR/jobs.txt`. Each restart kicks the best
row so far, so any value below the start is new. Jobs in `deep/`, 3 lanes, 2,000 restarts × 3,000 steps each:
the record with 10, 25 or 50 flips; 24,993 with 15 or 35; 25,021 with 25. This is 5× the restarts and larger kicks
than any earlier run from these rows.

The M1 runs the same thing from 11-01 21:50Z (`~/ramsey-sat/rowmin/deep-ils-m1.sh`, `deep/`, 4 lanes): 25,113 with
15 or 35 flips, the record with 100, and 24,993 with 70. Together the two machines cover all three deep funnels.

**M4 result (finished 11-01 22:11Z, 1 h 50 min): nothing below any start.** "Back" counts restarts that returned
exactly to the start row.

| job | start | back | best other end | median other end |
|---|---|---|---|---|
| rec-k10 | 24,927 | 1,999 / 1,999 | none | none |
| rec-k25 | 24,927 | 1,996 / 1,999 | 25,141 | 25,284 |
| rec-k50 | 24,927 | 1,158 / 1,999 | 25,108 | 25,878 |
| d993-k15 | 24,993 | 1,905 / 1,999 | 24,995 | 24,995 |
| d993-k35 | 24,993 | 1,331 / 1,999 | 24,995 | 25,070 |
| d021-k25 | 25,021 | 1,921 / 1,999 | 25,024 | 25,151 |

- **The record's funnel is very wide:** a random 25-bit kick returns to it 99.8% of the time and a 50-bit kick 58%.
  ILS from the record cannot see beyond its own funnel unless the kicks reach about 50 bits, and there the walk lands
  far higher (median 25,878). Nothing lies just over the funnel's rim.
- 24,995 is a satellite of 24,993 (a near tie, 2 above it) and is the only nearby end.

**M1 result (finished 11-01 22:53Z, logs `m1-h1-ils/deep/`): nothing below any start.**

| job | start | back | best other end | median other end |
|---|---|---|---|---|
| d113-k15 | 25,113 | 1,979 / 1,999 | 25,130 | 25,173 |
| d113-k35 | 25,113 | 1,653 / 1,999 | 25,124 | 25,198 |
| d993-k70 | 24,993 | 18 / 1,999 | 24,995 | 26,220 |
| rec-k100 | 24,927 | 0 / 1,999 | 25,373 | 26,302 |

- The record's funnel is between 50 and 100 bits wide: a 100-bit kick never returns and lands as high as a random
  restart. So kicks can either stay in the funnel or leave it entirely, and nothing in between leads lower.
- All three deep funnels have now had 2,000 kicked restarts at 2–4 kick sizes each. None has a lower row within
  reach of its floor.

**M1 next (from 11-01 23:00Z): 100 more random rows at 400 restarts** (`~/ramsey-sat/rowmin/lqueue2/`, seeds `C-NNN`
from `random.Random(2026110101)`, `queue-h1n-m1.sh 4 400 lqueue2`). This raises the random sample from 56 to 156 and
rules out any unseen funnel that a random run would hit more than about 1 time in 50.

### Order-10 rows, enumerated exhaustively (`split_wcnf.py`, `h10top.sh`, `top_parts.py`, from 11-01 22:30Z)

Every deep funnel lies near a symmetric row: the record is order-14 invariant, 24,993 is 11 bits from h = 5 and
25,113 is 44 bits from h = 2. The order-14 family was enumerated in full (2^21 rows) and its lowest rows lead to the
record. Order 10 is the next family small enough to enumerate (29 variables, 2^29 rows), which `wexhaust` cannot do
in one run.
- `scripts/split_wcnf.py WCNF F OUTPREFIX` fixes the F highest variables of a WCNF in all 2^F ways. Each part's costs are
  the full instance's costs (test: `scripts/test_split_wcnf.py`, every assignment of a random instance).
- `results/symmetric-row-min/h10top.sh PARTDIR OUTDIR LANES TOP` runs `wexhaust PART TOP` on each part (claims by
  mkdir; output `h10top/part-NN.out`).
- `scripts/top_parts.py H F OUTDIR K` merges the parts into the K lowest rows and writes `top-hH.jsonl` like
  `symmetric_row_min.py top`. Test: `scripts/test_top_parts.py`, which checks the parts of a random h = 28 instance
  against a direct `wexhaust` top list.
- h = 10: 435,806 orbit clauses (total weight 5,979,680, the K7 clause count), F = 5, 32 parts of 2^24 rows,
  about 410 s each at nice 10 (3.6 core-hours), top 2,000 per part. Part 00's optimum is 28,320.
- Plan: polish the lowest classes at h = 1 with 40-restart ILS. Random rows never go below 25,330 at that budget, so
  any deep result points to the order-10 family.
- **Result (finished 11-01 23:46Z): 27,460 is PROVEN optimal among order-10 rows** (every part's optimum is
  ≥ 27,460, three parts reach it). This fills the h = 10 "exact" cell of the family table. The 2,000 lowest rows form
  73 classes: 27,460, 27,985, 28,320, 28,680 (2), 28,755 (2), 28,770, 28,890, … (`top-h10-2000.jsonl`; merge 12 s).
- **Polish (`queue-h1n.sh WCNF 3 40 t10q`, seeds `t10q/seeds/t10-RANK-COUNT.row`, M4, finished 11-02 00:17Z):**
  nothing below 24,927, but **the order-10 starts beat random rows**. At 40 restarts, 2 of 73 went below 25,150 and
  5 below 25,330, while random rows never go below 25,330 at that budget.

  | seed | end | class (`row_classes.py`) |
  |---|---|---|
  | t10-016 (29,165) | 24,993 | the 24,993 class (0 bits) |
  | t10-065 (29,980) | 25,128 | 11 bits from 25,113: its funnel |
  | t10-020, t10-030 | 25,175 | one class, 19 bits from 25,021: the h = 5 region |
  | t10-050 | 25,320 | 72 bits from the record, ≥ 89 from the others |

  It fits the picture: an order-10 row is also invariant under the order-5 and order-2 subgroups, and those are the
  symmetries the 24,993 (h = 5) and 25,113 (h = 2) funnels sit near. The rank of a seed does not predict its end:
  ranks 16 and 65 went deep, rank 0 (27,460) did not.
- **Next (from 11-02 00:20Z):** the same enumeration with the 20,000 lowest rows per part (`h10top20k/`, about 700
  classes, `top-h10-20000.jsonl`), then the same 40-restart polish on every class.

**Interruption (11-02 ~00:50Z):** the M4 was paused for the owner's own work and rebooted. Restarted 01:53Z: `h10top20k` had
9 of 32 parts; parts 09–11 were released and re-run from parts rebuilt in `h10parts/` (the reboot cleared the
scratchpad copies, which were identical: 435,806 clauses, weight 5,979,680). `wcnf/h1.wcnf` was restored from the M1
(same sha256).

**20,000 per part (finished 11-02 03:03Z):** the 20,000 lowest order-10 rows form **719 classes**. The first 73 are exactly
the classes of the 2,000-row run, so the class list is consistent across both runs (`top-h10-20000.jsonl`). Counts run from 27,460 to 31,880;
the first twenty are 27,460, 27,985, 28,320, 28,680 ×2, 28,755 ×2, 28,770, 28,890, 29,005, 29,010, 29,025, 29,050 ×2,
29,095, 29,140, 29,165, 29,175, 29,240 and 29,355. **Polish of the 646 new classes** (ranks 73–718, 40 restarts each,
`queue-h1n.sh … 3 40 t10b`, seeds `t10b/seeds/`) started 03:06Z on 3 lanes beside the Cayley screen.

### M1 `lqueue2`: 100 more random rows at 400 restarts (finished 11-02 04:25Z)

Logs, `ranking.txt` and the classified top 16 (`top16.txt`) are in `m1-h1-ils/lqueue2/`. Classes by
`scripts/row_classes.py` against the record, 24,993, 25,008, 25,021, 25,113 and 25,164. **Nothing below 24,927.**

| end | runs | class | first reached |
|---|---|---|---|
| 24,927 | C-030, C-086 | the record and its neutral-bit twin (0 bits) | restarts 144 and 102 |
| 25,008 | C-046 | the 25,008 elite (h = 5 region) | 26 |
| 25,021 | C-038 | the 25,021 class (h = 5 region) | 107 |
| 25,128 | C-050 | 11 bits from 25,113 (its satellite) | 48 |
| 25,174 | C-073 | 17 bits from 25,113, so in its funnel | 115 |
| 25,184 | C-077 | new, ≥ 87 bits from every reference | 76 |
| 25,232 | 5 runs | two classes: C-022/068/072 = the known attractor (88 from the record), C-051/054 another (96) | |

The median end is 25,518. With `lqueue` (56 random runs) this makes **156 random long runs: record 3, h = 5 region
5, 25,113 funnel 1**, so 9 of 156 end in a deep funnel (< 25,150) and every one of them is a known class. A deeper funnel
that a random run reaches more than about 1 time in 50 would almost surely have shown up by now.

### Two-vertex family at h = 2 on the M1 (`tv2q`, from 11-02 04:55Z)

The two-vertex family (Paley(281) − 0 + x + y, section "New family") contains every Paley + 1 graph, and at h = 2 it
had only 6 restarts, all from the record. `scripts/two_vertex_wcnf.py H OUT.wcnf [ROW.row OUT.row …]` writes it as a
WCNF and turns Paley + 1 rows into its start assignments (x = QR, y = the row, e = bit 0). It asserts each start's count
equals the Paley + 1 count. Tests: `scripts/test_two_vertex_wcnf.py` (WCNF cost = direct count at h = 7 and 14; the start
expands to x = QR and y = the row).

- `results/two-vertex-min/wcnf/tv2.wcnf`: 281 variables, 15,799,070 clauses (sha256 `dd6e6941…`), 169,783,390
  incidences. Clause sizes are mixed (7: 5.34M, 13: 9.63M, others 0.8M), so `wtabu_flat` refuses it. Padding to 13 would
  cost about 5 GB a lane. `wtabu` handles it at 2.5 GB, 28 ms a step on the loaded M4.
- Seeds `results/two-vertex-min/tv2q/seeds/` (33): the record, the 16 deep h = 2 Paley + 1 classes (25,409 … 25,588,
  each recounted equal), and 16 random assignments (`random.Random(2026110201)`, 81,946–183,130), interleaved.
- M1: `~/ramsey-sat/rowmin/queue-tv2-m1.sh 1 40 tv2q`, 1 lane (the 8 GB M1 holds one 2.5 GB lane safely), 40
  restarts × 3,000 steps, 15-flip ILS. Status: `tv2q-status.sh`. Copy of the runner in `results/two-vertex-min/`.
- First restart from the record: 24,927 in 50.7 s on the M1 (17 ms a step), so a 40-restart job takes about 35 min and
  the queue about 19 h.
- A second M1 lane (from 05:00Z) continues the random census: `lqueue3/`, 100 rows `D-000 … D-099`
  (`random.Random(2026110202)`), 400 restarts, `queue-h1n-m1.sh 1 400 lqueue3`. Together the two lanes use 3.0 GB.

### Order-10 polish, ranks 73–718 (`t10b/`, finished 11-02 07:40Z)

All 646 classes, 40 restarts each (3 lanes on the M4 beside the Cayley screen). Ranking: `t10b/ranking-all.txt`;
the 14 results at or below 25,232, classified against the record and the five references, are in `t10b/top.txt` and
`t10b/classes.txt`. **Nothing below 24,927.** Median end 25,763.

| end | seeds (order-10 rank, count) | class | first reached |
|---|---|---|---|
| **24,927** | t10-542 (31,655) | the record (0 bits) | restart 7 |
| 24,993 | t10-097, 267, 442 | the 24,993 class (0 bits) | 9, 28, 7 |
| 25,021 | t10-149, 705, 716, 718 | the 25,021 class (0 bits) | 39, 23, 39, 38 |
| 25,113 | t10-483 | the 25,113 class (0 bits) | 3 |
| 25,162 | t10-189 | new; 32 bits from 25,021, 38 from 25,008: the h = 5 region | 9 |
| 25,174 | t10-493 | 17 bits from 25,113: its funnel (seen before) | 3 |
| 25,175 | t10-646 | 19 bits from 25,021: the class seen in `t10q` | 21 |
| 25,232 | t10-180, 393 | the mid-level attractor (88 bits from the record) | 4, 10 |

- With `t10q` (ranks 0–72), all **719 order-10 classes** have been polished: 2 + 9 = 11 of 719 ended deep (< 25,150),
  and every deep end is a known class. The rate falls with rank (2/73 in the first 73, 9/646 after), but it is still
  far above random rows at 40 restarts (17 of the 646 ended below 25,300; random rows never went below 25,330). The record came from rank 542 of 719, so again the seed's own count does not predict where
  it ends.

### Two-vertex family at h = 2: descent puts x back on QR (11-02 07:50Z)

The first four `tv2q` jobs (record, r00, h2-25409-00, r01; 160 restarts) ended at 24,927, 25,455, 25,409 and 26,267,
each a Paley + 1 value. **Every one of the 160 restarts ended with x exactly on QR** (0 of 140 orbits off). From the
random start r00 (x 67 orbits off QR) the first 3,000-step descent already put x on QR. So the family's local minima
are its Paley + 1 graphs: local search in it is the h = 2 Paley + 1 search with a slower engine. The queue was stopped
after the job in progress (`touch tv2q/STOP`); logs in `results/two-vertex-min/tv2q/`. This agrees with every exact
result in the family: at each symmetric level checked, its best equals the Paley + 1 best.

### Parallel tempering (`src/bin/wpt.rs`, from 11-02 07:55Z)

Every h = 1 search so far has been tabu with restarts, ILS kicks, memetic crossover or path relinking. The row problem
is a 281-spin glass with 7-body couplings (5,979,680 clauses), and on spin glasses of this size the standard
ground-state method is parallel tempering (replica exchange). `wpt` runs it on the flat instances `wtabu_flat` reads,
with `wtabu_flat`'s exact incremental cost and flip scores:

- R replicas at temperatures spaced geometrically from TMIN to TMAX;
- a sweep is n random-site Metropolis attempts per replica (accept a flip of cost change d with probability
  min(1, e^(−d/T)));
- after every sweep, neighbouring temperatures try to swap replicas (even pairs, then odd pairs), accepted with
  probability min(1, e^((1/Ti − 1/Tj)(Ei − Ej)));
- each temperature slot has its own random generator, so the output does not depend on the thread count;
- it reports the lowest cost any replica visited, recounted from scratch.

Usage: `wpt WCNF SWEEPS REPLICAS TMIN TMAX SEED THREADS [init|-] [report_every]`. Tests (`scripts/test_wpt.py`, 5
pass): it finds the brute-force optimum of a 16-variable instance (one sweep does not), the best equals the cost of its
assignment, 1 and 3 threads give identical output, 0 sweeps report the init row, and a frozen run never reports more
than its init. The M1 build (`rustc --edition 2021`) reproduced the M4's calibration log line for line, using 2
threads where the M4 used 3.

**Calibration (M4, nice 10 beside the Cayley screen, from random rows, `results/symmetric-row-min/pt/`):**
- `cal1.log`: 24 replicas, T 2–300, 30 sweeps. A 24-replica sweep takes 0.18 s on 3 threads. Replicas below
  T ≈ 10 are frozen (≤ 1% of attempts accepted); at T = 100 the energy sits near 31,000, at T = 300 near 39,000.
- `cal2.log`: 32 replicas, T 6–150, 3,000 sweeps in 411 s. Best 25,428 (reached at sweep 2,000). Swap rates 36–80% on
  every pair; the cold third all sat at 25,400–26,000 with almost no accepted flips. 25,428 is about what a median
  400-restart tabu run reaches, at a similar cost in core-time.
- Production runs: `long1.log` (M4, 28 replicas, T 9–160, 40,000 sweeps, seed 3, 3 threads; 145 s per 1,000 sweeps,
  25,314 at sweep 1,000) and `~/ramsey-sat/rowmin/pt/long-m1-s4.log` (M1, same settings, seed 4). Watcher
  `.tmp/watchers/wait-pt.sh`.

**Plain tempering runs (finished 11-02 ~10:05Z): nothing below 24,927; they reach known funnels, not their floors.**

| run | wall time (3 threads) | best | first reached | class (`row_classes.py`, `pt/ends.txt`) |
|---|---|---|---|---|
| `long1` (M4, seed 3) | 97 min | 25,222 | sweep ~35,000 | 22 bits from 25,021: the h = 5 region |
| `long-m1-s4` (M1, seed 4) | 2.2 h | 25,174 | sweep ~17,000 | the known 25,174 class, 17 bits from 25,113: its funnel |

- Both passed through 25,232 first, the mid-level attractor the tabu runs keep finding.
- At the end the cold replicas (T 9–20) sat at 25,222–25,383 with 0–2% of attempts accepted, and every neighbouring
  pair swapped 33–82% of the time. So the ladder works, but the cold replicas sit a few dozen above their funnel floor
  and Metropolis does not take them down. Per core-hour this is no better than 400-restart tabu (about 3.8 lane-hours
  per deep funnel).
- A different search dynamics found the same funnels (the h = 5 region, the 25,113 funnel, the 25,232 attractor).
  That is independent evidence for the funnel list.

**Tempering with quench (from 11-02 10:12Z).** `wpt … QUENCH_EVERY QUENCH_STEPS`: every 500 sweeps a copy of the
coldest replica gets 3,000 tabu steps (one tabu restart's length) and the run prints `quench SWEEP: COST ROW`. That
gives the floor of the funnel the cold end is in, about 80 times per run. Test
`test_quench_takes_a_frozen_run_to_the_optimum` (a frozen run stops above the optimum; with the quench it reaches it,
and every quench row recounts to its cost). Runs: `pt/pq-m4-s5.log` (M4, seed 5) and
`~/ramsey-sat/rowmin/pt/pq-m1-s6.log` (M1, seed 6), 28 replicas, T 9–160, 40,000 sweeps. Watcher
`.tmp/watchers/wait-pq.sh`.

**Tempering with quench: results (finished 11-02 ~12:45Z). Both runs found the record from a random row, and nothing
went below it.** Quench rows: `pt/quench-rows.txt` (160 lines, "name count row"); classes:
`pt/quench-classes.txt` (`row_classes.py` against the record and the h1 floors 24,993 / 25,008 / 25,021 / 25,113 /
25,164).

| run | record first reached | wall time then | quenches after that | at 24,927 | elsewhere |
|---|---|---|---|---|---|
| `pq-m4-s5` (M4) | sweep 18,500 | ~2,750 s | 44 | 40 | 25,021 ×3, 25,132 ×1 |
| `pq-m1-s6` (M1) | sweep 7,000 | ~1,610 s | 67 | 54 | 25,021 ×9, 25,163 ×3, 25,155 ×1 |

- **The cold replica itself reached the record.** The quench never feeds back into the replicas, and the
  `energies` line shows slot 0 at 24,927 from that sweep on. Both record twins (rec_dist 0, one neutral bit apart)
  turned up on both machines.
- After that, the cold end stayed in the record's funnel for 94 of 111 quenches (85%). It left only for the other
  known deep funnels:
  - 25,021, the h = 5 region floor, exactly the `h1-25021` row (rec_dist 105);
  - 25,155, 12 bits from 25,164, also in the h = 5 region;
  - 25,132 and 25,163, 10 and 27 bits from 25,113, so in its funnel.
- Before the record, the cold ends sat in mid-level classes:
  - M4: the 25,232 attractor (both known classes, rec_dist 96 and 88) from sweep 2,500 to 18,000;
  - M1: classes at 25,220–25,490.
  All 28 distinct quench rows fall into 20 classes, and every class at or below 25,232 is a known funnel.
- **Reading.** Over four tempering runs from random rows, two reached the record within 40,000 sweeps (about
  1.5–2.7 core-hours each to the hit), and two did not (the plain runs, seeds 3 and 4).
  - Once there, the cold end at T = 9 stays: the record's funnel dominates the low-temperature equilibrium, and its
    only competitors are the two other known deep funnels.
  - That is a different dynamics from tabu ILS agreeing on the same ground state, so it is the strongest evidence
    yet that 24,927 is the optimum over all Paley(281) + 1 rows.
  - It is not a proof: exact MaxSAT at 281 variables and 6M clauses remains out of reach.
- Per core-hour, tempering is now at least as good as 400-restart tabu at finding the record from scratch.

**Next (11-02 12:55Z): rewriting one core vertex's row on the record graph (`results/symmetric-row-min/core-rowopt/`).**
- So far only vertex 281's row has been searched with the core frozen, and pair_scan covered single and pair flips
  everywhere. The next-larger move rewrites all 281 edges at one Paley vertex v, with the rest of the graph fixed.
- Every mono K8 of the record contains vertex 281, so f0(v), the number of K8s through v, is the most such a move can
  save. Average f0 = 24,927 · 7 / 281 ≈ 621.
- The order-14 group fixes the record and splits Z_281 into {0} and 20 orbits of 14, with representatives
  0, 3^0, …, 3^19 mod 281. That gives 21 vertices to check.
- Run: `rowopt_pilot vertex paley281-h7-24927.bits 282 8 V… 300` in 3 lanes of 7 (SATLike, 300 s per vertex, nice 10).
- f0(0) = 21: vertex 0 lies on only 21 of the K8s.

**Core-vertex row re-optimisation: result (finished 13:26Z). 0 of 21 vertices improve.** Logs:
`core-rowopt/lane1–3.log`.

| v | f0 | best single flip | v | f0 | best single flip | v | f0 | best single flip |
|---|---|---|---|---|---|---|---|---|
| 0 | 21 | 0 @ 281 (the neutral bit) | 167 | 373 | +313 @ 281 | 210 | 979 | +453 @ 281 |
| 1 | 592 | +334 @ 281 | 220 | 1,209 | +518 @ 152 | 68 | 491 | +343 @ 281 |
| 3 | 761 | +497 @ 281 | 98 | 398 | +634 @ 281 | 204 | 637 | +194 @ 281 |
| 9 | 472 | +670 @ 50 | 13 | 384 | +170 @ 281 | 50 | 661 | +648 @ 28 |
| 27 | 510 | +639 @ 281 | 39 | 966 | +555 @ 123 | 150 | 444 | +178 @ 281 |
| 81 | 817 | +555 @ 245 | 117 | 407 | +240 @ 281 | 169 | 660 | +304 @ 281 |
| 243 | 367 | +445 @ 281 | 70 | 631 | +61 @ 281 | 226 | 703 | +543 @ 281 |

- Check: 21 + 14 · Σ f0 over the other 20 = 174,489 = 7 · 24,927, so every K8 has been counted at each of its 7 core
  vertices.
- SATLike made 234k–336k moves per vertex in 300 s, with restarts, and never got below f0. The cheapest single flip
  of a core vertex's row is usually its edge to vertex 281. The +61 at v = 70 is the known 14-flip orbit from
  pair_scan, and the cheapest core-core flip among these is +518.
- So the record is locked under rewriting any one vertex's full row: vertex 281's (from before) and every core
  vertex's (now). This is the 282-star sweep that the June campaigns ran on graph 8348, here done on the record.

**One core flip, then re-optimise row 281: the row gains nothing back (13:38Z, `core-rowopt/flip-*.log`).** Three of
the cheapest core-core flips from the table were applied to the record, then `rowopt_pilot vertex … 281 600`
re-optimised vertex 281's row on the changed core.

| flipped core edge | total after the flip | K8s through 281 (f0) | core-only K8s | SATLike, 600 s, ~468k moves |
|---|---|---|---|---|
| (220, 152), red → blue | 25,445 (+518) | 24,661 (−266) | **784** | 24,661 (no gain) |
| (81, 245), blue → red | 25,482 (+555) | 24,698 (−229) | **784** | 24,698 (no gain) |
| (39, 123), blue → red | 25,482 (+555) | 24,698 (−229) | **784** | 24,698 (no gain) |

- **Every core flip creates exactly 784 K8s that avoid vertex 281.** Paley(281) is edge-transitive, and z → cz (c a
  non-square) swaps the colours, so flipping any core edge creates the same number of core K8s: 784, the mono K6s in
  the common other-colour neighbourhood of the edge. Checked by a direct count in Python, independent of rowopt_pilot: red edge (0, 1) has a 70-vertex common blue
  neighbourhood with 784 blue K6, and blue edge (0, 3) has a 70-vertex common red neighbourhood with 784 red K6. A flip can save only the record K8s that contain both vertex
  281 and that edge. The most any edge carries is 266 (pair_scan's best core flip is +518 = 784 − 266), against an
  average of 24,927 · 21 / 39,340 ≈ 13.
- After the flip, vertex 281's row was already locally optimal for the new core: SATLike did not move it in 600 s.
  A core change of j edges costs about 784·j in core K8s, so row 281 would have to come out at least that far below
  the record's row optimum on the changed core. These runs show a gain of 0.
- This also bounds the joint move (a core vertex's row plus row 281). Moving x off QR by j edges costs about 784·j
  core K8s. The K8s through v and 281 that it can remove are f0(v) ≤ 1,209, and row 281 does not re-optimise
  downward. So j = 1 loses at least 518, and j ≥ 2 already costs more than any f0. The joint search is not worth
  running.
- **Status of the record.** 24,927 is:
  - locked against single and pair flips (pair_scan);
  - locked against every one-vertex row rewrite (all 282 vertices);
  - the h1 optimum by two independent dynamics (tabu ILS and tempering);
  - priced out of any core change by the 784-per-edge cost.
  Going lower needs a core other than Paley(281) that hosts the extra vertex better. None is known: every K8-free
  graph from the Cayley screens so far is Paley(281) itself.

**M1 random-row census lqueue3: stopped at 61 seeds (11-02 13:45Z) to free the M1 for the Cayley screen.** Two lanes,
each running a 400-restart tabu ILS (15 flips) from a fully random h1 row (`m1-h1-ils/lqueue3/`, `ranking.txt`).
- Range 24,927 – 25,840, median 25,516. Four deep ends, all in known classes (`deep-classes.txt`):

  | seed | count | class |
  |---|---|---|
  | D-010 | **24,927** | the record (rec_dist 0) |
  | D-005, D-008 | 24,993 | the h1-24993 row exactly, both of them |
  | D-000 | 25,128 | the known 25,128 class, 11 bits from 25,113 |

- Census total: 217 random-row runs, 13 deep ends, every one in a known funnel, and the record reached from random
  4 times (C-030, C-086, D-010, plus the 11-01 hit). Nothing below 24,927.

### Fleet run from the record (campaign 17, 11-07 15:03Z – 11-09 15:08Z): NULL

the owner approved a bounded ~2-day run of the M4 fleet seeded from graph 5578937 (24,927). It ran as campaign 17
(COMPREHENSIVE_EDGE_PAIR_MUTATION, first stage 5564058, `m4-max` only, M1 fleet PAUSED). Start script:
`.tmp/fleet-record-run/start.sh`. Watcher: `.tmp/watchers/wait-fleet-c17.sh`, with a 15-minute log in
`.tmp/fleet-record-run/progress.log`.

- **1,483,857 stages in 48 h** (about 8.6 stages/s). No stage base went below 24,927.
- The only stage bases at 24,927 are the first three. Edge {0, 281} is neutral in the record: flipping it leaves
  the count at 24,927. The fleet flipped it (graph 5578938) and then flipped it back (graph 5578939, which has the
  same hash as 5578937). So the record's hash was not in `processed_graph_hashes`, presumably because 5578937 was
  inserted into the DB directly rather than adopted by the QM. This is harmless here.
- The next stages stayed next to the record. Flipping row edge {25, 281} gives 24,988 (+61). Fourteen
  count-neutral swaps of two row edges ({8, 281} ↔ {25, 281}, and so on) then walked along an orbit of equal rows,
  then 24,990, and so on up. These are the lowest non-record bases of the run (24,988 is below the offline 24,993
  funnel only because it is the record with one bit changed). After the first 10,000 stages no base was below 25,190.
- From then on, the novelty rule kept the walk off visited graphs, and the floor rose steadily. The minimum stage
  base in each block of 150,000 stages was 24,927 (the seed; 24,988 apart from it), then 25,282, 25,309, 25,318,
  25,332, 25,341, 25,350, 25,357, 25,357 and 25,363. The last stages were about 25,385.
- The ILS kicks escalated to bases of about 2.8M; 42,317 stages had a base above 30,000. Every kick descended back
  to the same 25,3xx band.
- This agrees with the offline evidence above. The record is the floor of a wide funnel. Fleet descent with
  novelty plus ILS kicks finds nothing below it in 1.48M stages. Once it left the record's neighbourhood, it never
  came within 260 of the record (25,190 and up).

The M4 fleet was paused at the leash (`m4-max` PAUSED, still mapped to campaign 17, whose stage is left ACTIVE).
**Retired 2026-11-11 on the owner's word:** stage 7047915 set INACTIVE through the API and its two remaining Redis keys
(`stage_config`, `stage_work_index`) deleted. Graph 5578937 and the stage history are untouched.
The M4 then went to the symmetric sub-family screen (see `2026-10-26-prescribed-automorphism-screen.md`).
