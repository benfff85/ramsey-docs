# Repair ladders: the full notebook, 2026-11-21 to 2026-11-29

> **Finished** · 2026-11-21 to 2026-11-29 · [The repair ladder: a K8-free K246](README.md) · [Home](../../README.md)
>
> **In short:** Full dated notebook of the repair engine and ladders, climbing from K202 to K246 colourings. Records the K244 zero (11-29 01:29Z) and K246 zero (22:39Z), each checked by several counters.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

This is the complete README as it stood on 2026-11-29 ~21:45Z, moved here unchanged when README.md was rewritten
as a short current-state page. Every dated run, number and null is below; section names are as other notes cite them.

---

# Track 4: the repair engine (2026-11-21)

`src/bin/repair.rs`: exact conflict repair after Cremer (arXiv 2610.12122, Algorithm 1, rebuilt from the paper's
prose; his repository has only witnesses and a verifier). Seeds and an independent counter: `scripts/repair_seed.py`.
Ladder driver: `scripts/repair_ladder.py`.

## What it does

- Keeps every red K_r and blue K_s (the conflicts) and, for each edge, how many conflicts contain it. Flipping uv of
  colour c removes the cnt(uv) conflicts through it and creates one per K_{k(c')−2} of colour c' in the common
  c'-neighbourhood of u and v, so every delta is exact.
- One iteration: colour c with probability ∝ w_c·|K_c| (w_R = s²/r², w_B = 1), a uniform conflict of that colour, its
  edges (all by default, `--m` to sample), δ = w_R·ΔR + ΔB, tabu edges only by aspiration (the flip would beat the
  best total). Flip the best if δ ≤ 0 or with probability exp(−δ/T); tabu 5–19 iterations. After `--stall` iterations
  (default 4,000; the paper gives no number) without a new best since the last kick: 8 random conflict-edge flips,
  tabu cleared, w_R = (s²/r²)·e^U, U ~ U[−0.8, 0.8].
- Temperature T = t0 + min(tmax, t/tdiv), t = iterations since the last improvement or kick. Paper: 0.25, 2.5, 100.
  **That schedule is tuned for (8,10), where a flip moves the count by tens. At (5,5) a flip moves it by 1–3 and
  T = 2.75 accepts nearly everything** (K40: best 37 in 120 s). Small k needs T ≈ 0.6–0.8 (flags `--t0 --tmax --tdiv`).
- Not built yet: global preparation, risk chains, clique weights with ejection chains, section crossover/patches,
  rectangle and block moves, the max-clique loss.
- `--softness`: for every edge, the conflicts one flip would create; min, median, max and free flips per colour.

## Tests

- `cargo test --bin repair`: 6 tests. Conflict lists and per-edge counts against brute force over all subsets after
  60 random flips each, at (3,4), (4,4), (5,3), (4,3) on 10–13 vertices; the predicted delta against the actual change
  on every flip; the capped counter; both file formats; search reaches 0 at (3,3) n = 5, (4,4) n = 17, (3,5) n = 13
  and never reports 0 at (3,3) n = 6, (3,4) n = 9.
- Mutation check: 4 of 5 mutants caught (third vertex of a new clique, wrong colour for created, counter off by one,
  removal of conflicts through u only). The survivor changes aspiration from "< best" to "≤ best": a search heuristic,
  not correctness.
- `python3 scripts/test_repair_seed.py`: 5 tests (the counter against brute force, Paley(17), add-copy, delete, swap,
  file round trip, K342's red side through vertex 0).

## Controls (plan 4b): all pass

| control | pass condition | result | files |
|---|---|---|---|
| Kuznetsov K342 + a blue-joined copy of vertex 0, (8,10) | 0 on K343 within 4 core-hours | **0 in 126 s and 121 s** (two seeds; paper schedule; `--m 16` for the second). Start 10,146 blue conflicts, as in the paper. | `controls/k343-*.log`, `k343-*.best.txt` |
| Exoo's route: the best circulant on 43 vertices (43 red K5, found by `orbit_count_tabu` in 0.1 s), delete vertex 0 (38 conflicts), repair | a (5,5)-colouring of K42 | **0 in 36 and 68 iterations** (T = 0.8, and the paper schedule) | `controls/c43*` |
| (5,5) and (4,6) from random starts | at least 40 and 33 | **(5,5): 40 in 25 s, 41 in 16 s (T = 0.8), 42 in 99 s** (t0 0.6, tmax 0.4, tdiv 200; the other K42 run, T = 0.8 constant, ended at 31 after 600 s). **(4,6): 33 in 16 s**; 34 had 3 conflicts after 300 s. | `controls/r55-*`, `r46-*` |
| order-170 circulant + 1 vertex, and upward | each rung to 0 | superseded by the ladders below | |

- Every zero: repair's from-scratch recount (`State::new` on the saved colouring) and `repair_seed.py --check`
  (plain bitmask recursion, no shared code) for the (5,5) ones. K343: red K8 by `repair_seed.py` (0); blue K10 by
  repair's recount only (the worker crate's counter stops at 320 vertices; Python would take hours).
- A (5,5)-colouring of K42 from a random start in under two minutes is record level (R(5,5) ≥ 43 since 1989).

## Seeds for the ladders (`ladder-seeds/`)

The K8-free circulants of order ≥ 202 found by Track 1a (`results/recall-circulants/mult/zeros-pass*.jsonl`), each
recounted to 0 by repair. Softness (conflicts one flip creates, over all edges):

| seed | n | red flips: min / median / max, free | blue flips | reading |
|---|---|---|---|---|
| c202_1, c202_2 | 202 | 0 / 0 / 0, all free | 0 / 0 / 0, all free | no mono K7 at all: (7,7)-good |
| c217_1…5 | 217 | 8 / 377 / 452 | 6 / 100 / 423 | stiff, no free flip |
| c218_1 | 218 | 0 / 112 / 126, 109 free | 112 / 126 / 126 | like the 220 doubling |
| c241_1 | 241 | 539 everywhere | 539 | rigid |
| c257_1 | 257 | 385 everywhere | 385 | rigid |
| c281_1 (Paley) | 281 | 784 everywhere | 784 | rigid |

## Ladders (plan 4c)

`scripts/repair_ladder.py SEED 8 8 OUTDIR --secs 600 --tries 3`: add a copy of a random vertex, joined in whichever
colour gives fewer conflicts, repair; next rung on 0, up to 3 vertices tried per rung. Results below.

### First results (about 03:50Z)

| ladder | seed | vertex choice | reached | note |
|---|---|---|---|---|
| `ladder/from-c202_1` | c202_1 | random | **224** in about 3 min (rungs 203–224 in 0.1–77 s each) | rung 225: 3 tries of 600 s |
| `ladder/from-c202_2-pick8` | c202_2 | cheapest of 8 | **229** in about 5 min | |
| `ladder/from-c217_1` | c217_1 | random | 217 | rung 218, try 1: 14,400 → 2,631 conflicts in 600 s |
| M1 `~/ramsey-sat/results/repair/ladder/m1-from-c202_1-pick16` | c202_1 | cheapest of 16, 900 s | climbing | |

- **The K229 colouring is K8-free in both colours by three counters**: repair's from-scratch recount, the worker crate's
  `clique_census` (0 mono K8, 0.1 s) and `repair_seed.py --check` (plain Python). Copy kept as
  `ladder/from-c202_2-pick8/n229.txt`.
- **It is not a sub-colouring of Paley(281) or of the 220 doubling.** Paley(281) is srg(281, 140, 69, 70), so in any
  induced sub-colouring every degree is at most 140 and two vertices share at most 70 neighbours of either colour.
  K229 has a vertex of degree 157 and a pair with 111 common red neighbours. The doubling has only 220 vertices.
- So the plan's metric ("the largest n with a K8-free colouring that is not a sub-colouring of Paley(281) or the
  doubling") is already at least 229, against the expectation of 207–212. It does not touch R(8,8) ≥ 282.

### Global preparation, first A/B

`--prep-every P`: every P-th iteration picks its edge by Cremer's global preparation (32 sampled conflict edges; while
the cheapest still costs, free flips of edges inside the cliques it would create, which leave both conflict sets
exactly as they were; at most 8). Tests: `preparation_keeps_both_conflict_sets_and_reports_the_true_delta` (states
from mid-search at (5,5) n = 30, (4,5) n = 22, (3,6) n = 16, where `debug_prep::prep_stats` found free improving
flips; none exist at (4,4) n = 17) and `search_with_preparation_reaches_zero`.

From the 4-conflict K225 state left by the failed rung-225 try (`prep-ab/`), 300 s each:

| run | seed 1 | seed 2 |
|---|---|---|
| plain | 4 | 4 |
| `--prep-every 10` | 3 | **0 in 116 s** |

Two runs per arm, so only a hint; the ladders now pass `-- --prep-every 10`.

### Ejection chains

`--eject-every E --eject-depth D`: every E-th iteration is an ejection chain instead: flip the cheapest edge of a
random conflict, then the cheapest edge of up to 4 of the conflicts that flip created, at most D flips; kept as soon as
the weighted total is lower, otherwise every flip is undone. Test `ejection_either_lowers_the_weighted_total_or_
changes_nothing` (both branches exercised, brute-force check after each) and `search_with_ejection_reaches_zero`.

A/B from a 2-conflict K231 state (`eject-ab/`, 300 s): plain 2 / 2, `--prep-every 10` 2 / 1, prep + `--eject-every 20`
2 / 2 (3 and 13 chains kept). No run solved it. Meanwhile a fresh ladder (L3, prep, from c202_2) reached **232**, so
independent lineages are worth more than end-game moves on one stuck state.

## At 282 (plan 4d), first probe

- From the record (24,927 conflicts, `at282/record-24927.txt` from `results/symmetric-row-min/paley281-h7-24927.bits`;
  repair's count agrees with the fleet's): softness red flips 21 / 784 / 1,762, blue 554 / 784 / 1,558, none free.
  One hour with the paper schedule (`at282/record-s1.log`): 1,455,316 iterations, 18,310 flips, 319 kicks, **best
  24,927 (no improvement)**. As expected from rigidity.
- Paley(281) + a copy of vertex 0: 74,480 conflicts (the K7s through a vertex of Paley(281)). Not run yet.

## Row-search extension

`repair SEED r s --extend STEPS ...`: before repairing, add one vertex z whose row is chosen by tabu search. z joined in
red to R and in blue to the rest adds one conflict per red K_{r−1} inside R and blue K_{s−1} outside R, so the search
lists every such clique once and minimises their number over R (start: the cheapest copy, which costs exactly the
colour-c K_{k−1} through v; tenure 5–14). Test `row_extension_count_matches_the_rebuilt_state_and_starts_at_the_
cheapest_copy` (brute force over every copy, and the rebuilt state's count, on 24 small colourings; the tabu beat the
copy at least once). `repair_ladder.py --extend STEPS` uses it in place of copies.

- On the K232 top (`extend-test/`): the cheapest copy adds 1,008 conflicts, 300 tabu steps find a row with **67**
  (5.7 s with the clique listing). Repair from there reached 9 in 300 s.
- A fresh ladder from c202_2 with `--extend 500` (E2) went 202 → 224 in 20 s with **0-conflict rows** at every rung, where
  the cheapest copies had 305–3,342: no repair needed at all.
- Copy ladders, all lineages, stalled at 230–232 (from-n229-prep 231, from-c202_1-prep 230, L3 232, L4 231, L5 230,
  M1 230). Two were stopped for extend ladders: E1 from L3's n232, E2 from c202_2; the M1 now runs m1-extend from its 230.

### Exact extension check, and the row ladder above 224

- `--extend-sat S`: CaDiCaL decides whether some row adds no conflict at all (one clause per clique; test
  `exact_extension_agrees_with_brute_force_over_all_rows`, all 2^n rows on 25 small colourings, both answers seen).
  On the K232 top: 1,526,172 red K7 and 1,578,018 blue K7 clauses over 232 variables, **undecided in 600 s**. The best
  tabu rows there plateau at 60–67 conflicts (4 seeds × 2,000 steps, 33 s each).
- E2 (row ladder from c202_2) made 202 → 224 with zero-conflict rows, then slowed: at 225–226 the best rows have 4–8
  conflicts and repair often fails from them. The copy ladders passed 225 quickly. A likely reason: copies make twin
  vertices, which keep the colouring soft for repair; optimised rows tighten it.
- **K232 (`ladder/L3-c202_2-prep/n232.txt`), the top so far: 0 mono K8 by all three counters** (repair's recount,
  `clique_census`, `repair_seed.py --check`). Max degree 162, a pair with 125 common blue neighbours: not a sub-colouring
  of Paley(281) (≤ 140, ≤ 70), and too big for the 220 doubling.

## Small-k proxy (plan 4e): (6,6) against Paley(101)

`r66/`. The paper's temperature schedule is too hot at (6,6), as at (5,5); runs here use T = 1.2 constant with
preparation. From random starts, 60 s each: K50 and K60 reach 0 (103 and 625 iterations), K70 stops at 55 conflicts,
K80 at 856–909 for every T tried (0.5, 0.8, 1.2, and the paper's).

| ladder | seed | reached | record (Paley(101)) |
|---|---|---|---|
| copies, cheapest of 12 | random K60 repaired | 67 (stopped by hand) | 101 |
| row search (`--extend 500`) | random K60 repaired | 66 (stopped by hand) | 101 |
| copies, cheapest of 12 | the (5,5)-good K42 from the Exoo-route control (every flip free) | **67** (every try at 68 failed) | 101 |

So for (6,6) the engine reaches about two thirds of the algebraic record (67 / 101), whether it starts from random
or from a record-level (5,5)-good colouring. For (8,8) the ladder from the (7,7)-good 202 colourings reached
233 / 281 = 0.83 of Paley; most of that is the seed (202 is itself 99% of the (7,7) record), the climb added 31.
At (5,5) the engine matches the record (42). The small-k picture: search reaches the record at k = 5, about two
thirds of it at k = 6, and at k = 8 a climb of about 15% over a good seed, ending 48 short of Paley(281).

### K233, drift, and the rigid rungs

- **K233** (`ladder/L4-c202_1-prep/n233.txt`): 0 mono K8 by all three counters. Its rung was won by a copy that
  started at **26,148** conflicts (repaired in 11.6 s), after the three cheaper candidates (841, 3,278, 18,970)
  failed at 90 s. So the cheapest copy is not the best one to repair; ladder L6 (from n233) now takes random vertices
  (`--pick 1`) with 12 quick tries of 60 s per rung.
- K232's softness: 425 red and 432 blue edges flip for free (3%), but the median flip costs 732 / 709, close to
  Paley's 784. The ladder stiffens the colouring as it climbs.
- `--drift N`: N random free flips first (test `drift_keeps_both_conflict_sets`). On K232, 0 / 500 / 2,000 / 10,000
  drift flips: cheapest copy 1,008 / 758 / 632 / 440, best row 67 / 71 / 95 / 70. Drifting along the plateau does
  not make the next vertex easier.
- Rigid rungs, 1 hour each with preparation (no free flip ever existed): **257 + 1: 38,976 → 11,860; 218 + 1:
  12,978 → 972.** Neither extends.

### The wall at 234

All the (8,8) ladders have stopped: L4 at **233**, L6 and L7 (random copies from L4's n233) at 233, the M1's row ladder
(m1-extend) at 231. 39 tries at 234 (9 + 15 + 15, 60–900 s): best ends 1, 4, 4, 5, 5, 9, … The 1-conflict state
(`polish234/n234-1conf.txt`, from L7 try 1) gets two 30-minute repairs with preparation and ejection chains.
- **Polished: K234.** Both 30-minute repairs of the 1-conflict state reached 0, in 41.5 s and 73.8 s (preparation
  plus `--eject-every 25`; 71 and 15 preparation flips, 4 and 3 kept chains). `polish234/n234.txt`: **0 mono K8 by all
  three counters**; max degree 166, a pair with 129 common red neighbours, so not a sub-colouring of Paley(281).
- So the end-game tools do matter, for states one or two conflicts out. `repair_ladder.py --polish-max P
  --polish-secs S`: a try that fails within P conflicts is repaired again from its best state with ejection chains
  (smoke test at (5,5): a polish won rung 41 in 30 s, checked by `repair_seed.py --check`). Ladders L9, L10 (M4) and
  m1-L11 (M1) climb from n234 with random copies, preparation, ejection chains and polish at ≤ 10.
- **K235** (`ladder/L10-n234-polish/n235.txt`, 07:15Z): 0 mono K8 by all three counters. Won by polish: try 9 (a random
  copy, 38,373 conflicts) ended at 1 after 60 s, and the 600 s polish reached 0 in 150 s. The other 9 quick tries
  ended at 9–70; the polish of try 0's 9 got to 2.
- **Second K235** (M1, `ladder-seeds/n235-m1.txt`, from m1-L11): 0 mono K8 by all three counters; differs from L10's
  K235 in 609 edges; red degree 66–168, a pair with 127 common red neighbours (not Paley). Won by polish: try 12
  (901 s) ended at 7, and its polish reached 0 in 76 s.
- **The wall at 236.** All three ladders stopped (L9 never passed 234). 45 tries at 236 across L10 and m1-L11, best
  ends **1** (m1 try 12: 5 after 901 s, polish to 1), 3, 7, 8, 8. Polish success so far: of the states one or two
  conflicts out, 2 of 6 reached 0.

### Exact window repair (`--window U`)

For a near-miss state: free every edge inside a vertex window (every conflict vertex, plus vertices drawn by how
often they lie in a clique that a conflict-edge flip would create), fix the rest, and ask CaDiCaL whether some
assignment of the window has no conflict at all. Clauses are added lazily: each conflict of each candidate becomes a
clause over its window edges, valid because its other edges never change, so UNSAT is a proof for that window.
Variable = "edge keeps its colour", so the default phase starts from the current colouring. Tests:
`window_solve_agrees_with_brute_force_over_the_window_edges` (6-vertex windows, all 2^15 assignments, both answers
occur; a flipped clause sign fails it) and `picked_window_holds_every_conflict_vertex`.

On the 1-conflict K236 state (`ladder-seeds/m1/try-n236-12.polish.txt`) every window is **UNSAT**, fast:

| window | free edges | clauses | rounds | time |
|---|---|---|---|---|
| 16 | 120 | 129k–190k | 3 | 0.1 s |
| 24 | 276 | 324k–358k | 3–5 | 0.3 s |
| 32 | 496 | 638k–826k | 3 | 0.7–0.9 s |
| 48 | 1,128 | 1.28M | 3 | 2.9 s |
| 64 | 2,016 | 2.06M | 5 | 7.8 s |
| 96 | 4,560 | 3.20M | 25 | 27 s (97 MB) |

Mechanism: each edge's flip creates K8s lying mostly outside any window (Paley-like softness), so the fixed
part pins nearly every window edge to its colour.

**But at 128 the window found a zero** (`window/n236-w128.txt`, a second K236, 0 by all three counters): 8,128
free edges, 23 rounds, 114.9M clauses, 332 s, 3.6 GB. It differs from the 1-conflict state in **7 edges**: (57,83),
an edge of the red conflict K8, and six edges of vertex 110's row (to 83, 84, 104, 120, 168, 210). So the smaller
windows were UNSAT only because they lacked vertex 110 or some of its partners, not because the fix was far away.
The 160 and 200 runs were stopped.

### Row windows, the one-row sweep, and exact descent

- `--window-rows K`: free the conflict edges plus K whole rows (vertices drawn by flip score). One row = 263 free
  edges; decided in 0.1–0.3 s (one of six timed out at 60 s).
- `--window-sweep 1`: one row at a time, every vertex in descending flip score. **On the 1-conflict K236 state the
  second row tried (vertex 158) gave a zero in 0.5 s** (5.9 s in all, the first window timing out at 5 s): a third
  K236, `window/n236-sweep.txt`, 0 by all three counters. On the 3-, 7- and 8-conflict states all 236 one-row
  windows are UNSAT (37.6 s, 627 s, 285 s): one row cannot fix several conflicts at once.
- `--descend S`: one conflict at a time. Window = that conflict's edges plus one row (rows by its own flip score),
  every other current conflict allowed to stay, no new conflict allowed; apply the first window that removes it, and
  repeat. The 3-conflict K236 state: 3 → 2 → 1 in 10 s, then stuck at 1 (58 s to exhaust). The 1-conflict state: 0
  in 4 s. From 237 tries at 16 and 25 conflicts it is slow (16 → 15 in 4 s, then nothing for minutes; 25 → 24 in
  323 s), so it is an end-game tool only.
- Tests: `edge_window_solve_agrees_with_brute_force`, `row_window_holds_every_conflict_edge_and_whole_rows`,
  `target_window_agrees_with_brute_force` (remove one target conflict without creating any; all 2^|W| assignments;
  removing the keep-skip fails it), `exact_descent_never_adds_a_conflict_and_recounts`. 19 tests pass on the M4 and
  on the M1 (rebuilt there in `~/ramsey-sat/repair-crate2` with cadical).
- Ladder: `--polish-tries Q` (Q polishes from the same state with fresh seeds) and `--sweep-max S --sweep-secs T`
  (a try or polish within S conflicts is descended exactly). `scripts/test_repair_ladder.py`, 4 tests. Ladders from
  ~10:18Z (M1 ~10:20Z): **L18, L19 (M4) and m1-L20 (M1)**, all from n236: 30 quick tries of 60 s (90 s on the M1), 3 of 900 s,
  polish at ≤ 20 (4 × 240 s; 4 × 300 s on the M1), exact descent at ≤ 3 (3 s per window). L14 and L16 (old policies,
  22 and 16 tries at 237: best ends 16 and 33) were stopped.
- **K236** (`polish236/n236.txt`, also `ladder-seeds/n236.txt`, ~09:44Z): **0 mono K8 by all three counters**; red
  degree 57–178, a pair with 142 common red neighbours, so not a sub-colouring of Paley(281). Won by re-polishing the
  1-conflict state (`ladder-seeds/m1/try-n236-12.polish.txt`) on the M1 with a fresh seed (`polish236.sh`, seed 201,
  1,200 s budget, `--prep-every 10 --eject-every 25`): 0 in 98.5 s (23,832 iterations, 3,507 flips, 380 kept
  chains). The first polish of the same state (seed from the ladder, 901 s) had ended at 1. **So re-polishing a
  near-miss with fresh seeds is cheap and works**: the same state, two seeds, two different outcomes.
- Ladders from ~09:46Z: L14 (M4, from n236), m1-L15 (M1, from n236), L12 (M4, still on the 236 rung from the M1
  K235, for a second, different K236). L13 (from L10's K235) was stopped by hand when K236 arrived.

### K237, and chaining the end-game

- **K237** (M1, `ladder/m1-L20-n236-desc/n237.txt` there, `ladder-seeds/n237.txt` here, ~10:50Z): **0 mono K8 by all
  three counters**; red degree 58–173, a pair with 139 common red neighbours (not Paley). Won by the new end-game on
  the 7th try: the 90 s try ended at 18; four 300 s polishes from it ended at 6, 12, 15 and **2**; the exact descent
  took the 2 to **0 in 7 s**. The 33 earlier tries at 237 on the M4 (L14, L16, L18, L19, older policies) all failed;
  L19's best went 20 → polish 3 → descent 1.
- So the ladder now **chains**: every polish starts from the lowest state found so far in that try's end-game (the
  try, its descent, earlier polishes and their descents; first of the lowest), not from the try itself.
  `REPAIR_BIN` overrides the binary, and `test_polish_chain_with_scripted_counts` drives the ladder with a scripted
  stand-in (counts 5, 4, 6, 6, 3, 2, 2, 2: polishes must start from the 4, the 4, the 2); always starting from the
  try's state fails it. 6 ladder tests pass on both machines.
- Ladders from ~10:58Z, all from n237 with chaining: **L23, L24 (M4), m1-L25 (M1)**.

### Rung 238 (first round, ~11:00Z to ~12:45Z): no K238

- L23, L24 (M4) and m1-L25 (M1) all stopped at 237, each after 33 tries (30 quick, 3 of 900 s). Quick tries ended at
  21–272; the 900 s tries at **8–37** (L23: 37, **11**, 37; L24: 38, 30, 19; M1: **8**, 57, 65). So the long tries are
  where the near-misses come from.
- Chained polishes did not move the deep states: L23 try 31 went 11 → polish **6** (3 red, 3 blue) → 6, 6, 6 (the
  same file each time: no polish got below its start); M1 try 30: 8 → 8, 8, 8, 8; L23 try 0: 18 → 18 × 4; only L24
  try 32 kept going (19 → 16 → 16 → 15 → 14). Compare K237, whose four polishes all started from the same 18 and
  ended at 6, 12, 15 and 2: starting every polish from the lowest state may trade diversity for depth.
- None of the states got near the descent gate (≤ 3).

### End-game on the 6-conflict state (`endgame238/`, from ~12:55Z)

- Why it is deep (`L23-6.txt`, 3 red + 3 blue K8; the red ones share 6 vertices including the new vertex 237): flipping
  any of a conflict's 28 edges creates **23 to 113,569** K8s of the other colour (per-conflict minimum 23, 119, 119,
  119, 566, 2,064).
- Exact windows: conflict edges + 2 whole rows, **40 of 40 UNSAT** (2 rounds, ~3.7M clauses, 1.5–3.6 s each);
  + 8 rows, **21 of 21 UNSAT** (~6 s each); a 144-vertex window timed out at 362 s with 148M clauses after 12 rounds
  (6.9 GB, stopped). Descent (30 s per window, every row) still running.
- **Drift works where polish did not**: `repair --drift 20000` (20,000 random free flips in 5.8 s, the same 6
  conflicts) then 600 s of repair reached **4** (1 red, 3 blue) within 60 s; the three chained polishes had all
  returned the 6 unchanged. So `repair_ladder.py --polish-drift N` now drifts every polish first (tests
  `test_polish_drift_goes_to_every_polish_and_nothing_else`, `test_no_drift_by_default`; 8 ladder tests pass on both
  machines). L26d (M4) and m1-L28d (M1) use `--polish-drift 20000`; L27 (M4) runs without, as the control.
- Drift chain on the 6-state: 6 → (20,000 flips, 600 s) **4** → two more 20,000-flip polishes stayed at 4 → a
  **100,000-flip** drift (28 s) then 900 s: **2** (`endgame238/L23-2.txt`, both blue). A 300,000-flip run reached 3
  and was stopped for the 2. Exact descent on the 6-state removed one conflict in 1,032 s (6 → 5); stopped. A drift
  polish of the M1's 8-state (all blue) stayed at 8.
- The 2-state: both blue K8s contain the blue K7 {15, 44, 64, 80, 208, 216, 231}, completed once by vertex 237 (the
  new vertex) and once by 224; flipping any of their edges creates ≥ 154 red K8s. The rest is K8-free, so from
  ~13:40Z: exact row rebuilds (delete 237, or 224, then `--extend-sat 1800`: is there a row in no K8 at all?), next
  to a descent (10 s per window) and a 100,000-flip drift polish of the 2-state.

### K238 (~13:46Z)

- **K238** (`endgame238/L23-2.desc.txt`, also `ladder-seeds/n238.txt`, md5 81fd6404…): **0 mono K8 by all three
  counters** (repair's recount, `clique_census`, `repair_seed.py --check`); red degree 73–172, a pair with 139 common
  red neighbours (max blue common 121), so not a sub-colouring of Paley(281).
- How: L23's 900 s try 31 (11) → polish 6 → **drift chain** 6 → 4 → 2 (free-flip drift then repair; 20,000 then
  100,000 flips) → **exact descent 2 → 1 → 0** (10 s per window; 366 s for the first, 584 s in all).
- In parallel, and independently: deleting vertex 224 from the 2-state and asking `--extend-sat` for a row in no K8 was
  **SAT in 103.5 s** (2.5M red + 2.4M blue K7 clauses over 237 variables), leaving 1 conflict. Deleting any vertex of
  that last conflict leaves a K8-free K237 (three new K237s, `endgame238/X-del{236,208,216}.txt`); `--extend-sat 3600`
  is running on each. So a near-miss whose conflicts all pass through one vertex can be finished exactly, by deleting
  it and solving for its row, where repair had failed for an hour.
- Ladders from ~13:48Z, from n238: **L29** (M4, `--polish-drift 100000`), **L30** (M4, 20,000), **m1-L31** (M1,
  100,000); all 8 quick + 8 long tries, polish 3 × 600 s at ≤ 20, descent at ≤ 4 (10 s windows). L26d, L27 and
  m1-L28d (rung 238) were stopped.

### Exact row rebuild (`repair --rebuild S`), and a second K238 (~14:07Z)

- `repair SEED r s --rebuild S [--out F]`: for each vertex in a conflict (most conflicts first), its whole row is the
  window, every conflict not through it may stay, nothing new may appear (CaDiCaL, lazy clique clauses, S s each);
  the first row that works is applied, then again. Test `exact_rebuild_stops_only_when_no_conflict_row_can_be_rebuilt`
  (brute force over every row of every vertex left in a conflict, at sizes including n = R(r,s) where it must get
  stuck); a mutant that tries only the first vertex fails it. 20 repair tests pass on both machines.
- On the K238 precursor (`endgame238/L23-2.txt`, 2 blue K8 sharing 7 vertices): **2 → 0 in one rebuild, 875 s**
  (rows 15 and 44 first, then **vertex 64's row: 57 of its edges changed**). The result,
  `endgame238/L23-2.rebuild.txt` = `ladder-seeds/n238-b.txt` (md5 40644ed6…), is a **second K238**: 0 by all three
  counters, red degree 73–170, a pair with 134 common red neighbours (not Paley), 165 edges away from the first.
- `repair_ladder.py --rebuild-max C --rebuild-secs S`: after each descent, the lowest state so far (if ≤ C, each
  state once) is rebuilt and joins the pool (tests `test_rebuild_runs_on_the_lowest_state_once_and_feeds_the_pool`,
  `test_no_rebuild_by_default`; 10 ladder tests pass on both machines).
- Ladders from ~14:10Z: **L32** (M4, from n238), **L33** (M4, from n238-b), **m1-L34** (M1, from n238), all with
  `--polish-drift 100000 --sweep-max 4 --sweep-secs 10 --rebuild-max 3 --rebuild-secs 300`. L29, L30, m1-L31 stopped.

### K239 (~14:23Z)

- **K239** (`ladder/L33-n238b-rb/n239.txt`, also `ladder-seeds/n239.txt`, md5 56521897…): **0 mono K8 by all three
  counters**; red degree 65–176, a pair with 141 common red neighbours (not Paley). L33 from the second K238
  (n238-b), with the new end-game: try 2 (60 s) ended at 16 → **drift polish** (100,000 free flips, then 600 s)
  → **1** → exact descent → **0 in 1 s**. 13 minutes from the start of the rung.
- L33 continues at 240. L32 and m1-L34 (rung 239, from n238) were moved to n239: **L35** (M4) and **m1-L36** (M1), same
  settings.
- The three K237s from deleting a vertex of the last conflict (`endgame238/X-del{236,208,216}.txt`): `--extend-sat
  3600` **timed out on all three** (2.86M red + 2.34–2.38M blue K7 clauses over 237 variables); the tabu rows then
  had 70–112 conflicts and 300 s of repair ended at 10–14. So a fresh vertex is as hard to add exactly at 237 as at
  232, while re-solving one row of a near-miss (rebuild, or delete + extend-sat inside the 2-state) took 104–875 s.
- ~14:55Z: two more M4 ladders with the same settings, **L37** (from n239) and **L38** (from n238, for a second K239
  lineage).

### A second K239, and rung 240 first round (~15:00Z to ~19:20Z): no K240

- **Second K239** (`ladder/L38-n238-rb/n239.txt` = `ladder-seeds/n239-b.txt`, md5 ebda992c…, ~17:12Z): **0 mono K8 by
  all three counters**; red degree 70–171 (not Paley); 1,385 of 28,441 edges differ from the first K239 (another
  lineage: L38 climbed from n238, L33 from n238-b). L38 try 9 (900 s) ended at 12 → drift polish → 2 → descent and
  rebuild both stuck at 2 → second drift polish → 2 → **exact descent → 0**.
- **Rung 240: all five ladders stopped** (L33, L35, L37, L38 on the M4; m1-L36 on the M1): 80 tries (40 of 900 s),
  best **22 conflicts** (three states), then 26, 30, 30, 36. At 239 the tries' best was 12 and at 238, 11, so a
  fresh copy vertex costs about twice as many leftover conflicts at 240. **The end-game never ran: every try ended
  above `--polish-max 20`.**
- A try's start conflicts barely predict its end at 900 s (Spearman 0.26 over 40 tries; 0.55 for 60 s tries), so
  `--pick` is no lever.
- `repair_ladder.py --endgame STATE`: a copy of a near miss in OUTDIR gets the end-game (descent, rebuild, polish
  chain) before any try; a win is that rung and the ladder climbs from it, otherwise it climbs from SEED (tests
  `test_endgame_state_is_finished_first_and_a_win_is_the_next_rung`, `test_failed_endgame_falls_back_to_the_seeds_ladder`;
  12 ladder tests pass on both machines).
- From ~19:25Z, end-game ladders with `--polish-max 40 --polish-tries 12 --polish-drift 100000 --sweep-max 6
  --rebuild-max 3`: **L39** (22, L35 try 12), **L40** (22, L35 try 10, tries 1,800 s), **L41** (22, L38 try 13, from
  n239-b), **L42** (26, L35 try 14, tries 1,800 s) on the M4; **m1-L43** (30, L38 try 9, from n239-b) on the M1.
- ~19:30Z, the M1's hunt share done, so three more M1 ladders with the same end-game: **m1-L44** (from n239,
  `--extend 500`: tabu rows instead of copies, to test whether rows beat copies at 240), **m1-L45** (from n239-b) and
  **m1-L46** (from n239), both with 1,800 s tries.

### K240 (~20:07Z)

- **K240** (`ladder/L41-eg38-13/n240.txt` = `ladder-seeds/n240.txt`, md5 81b98494…): **0 mono K8 by all three
  counters** (repair's recount, `clique_census`, `repair_seed.py --check`); red degree 70–176 (not Paley). From the
  second K239's lineage: L41's `--endgame` on L38's 22-conflict try 13, four drift polishes **22 → 18 → 17 → 14 → 3**
  (600 s each), then **exact descent 3 → 0 in 19 s**. On vertices 0–238 it differs from n239-b in 1,219 of 28,441 edges: the polishes move the whole
  colouring, not just the new vertex's row. 42 minutes after the end-game ladders started; the same state
  had sat at 22 because `--polish-max 20` kept it out of the end-game.
- So at 240 the end-game, not the try, did the work: four polishes took 19 conflicts off one state. The other
  chains at that time: L39 22 → 15, L40 22 → 5, L42 26 → 9, m1-L43 30 → 20.
- L41 climbs at 241. m1-L44 (extend rows at 240: 90 s tries 68–89, 900 s try 69, against copies' 900 s median
  ~60, so rows are no better than copies here) was stopped; **m1-L47** (M1) climbs from n240 with 1,800 s tries.
- ~20:35Z: four more M4 ladders from n240, no quick tries (60 s tries at 241 end at 160–322, far above the end-game
  cap): **L48**, **L49** (900 s tries) and **L50**, **L51** (1,800 s tries), same end-game. The M4's hunt was down
  to 2 lanes (the filler starts lanes only above 30 GB free and `df` shows 26 GB), so those cores went to ladders.

### Speed: a per-edge memo and capped deltas in `repair` (2026-11-21 ~20:40–21:06Z)

Profile of a live rung-241 try (`sample`, 15 s): **99% in `count`**, the capped clique counter behind
`State::created` (how many conflicts flipping an edge would create), about 86% from the search loop and ejection
chains, 13% from preparation. Three changes, each checked by bit-identical outputs (the final state's md5 and every
counter of the end line, same seed and `--iters`) against the old binary on real states:

1. **Memo per edge** (`State::memo`): created(u, v) is kept until a flip that can change it. Flipping xy changes it
   only if the pair meets x or y, or if a and b both lie in the common c′-neighbourhood of x and y, where
   c′ = 1 − colour(ab); `flip` clears exactly those (about 1/16 of the pairs plus two rows). An answer is either
   exact or a lower bound above the cap it was asked with. Trials that are undone (preparation's free flips,
   failed ejection chains) roll the memo back to its state before the trial (`memo_begin`/`memo_rollback`).
2. **Capped deltas** (`delta_upto`): preparation and ejection only need the cheapest edge, but counted every
   candidate exactly (uncapped). Now a candidate is counted only to one clique above the best so far, so a skipped
   edge is provably worse by at least one clique, and ties and RNG draws are unchanged. **This was most of the time.**
3. 4-word rows (n ≤ 256) instead of 6: **null**, 24.61 s vs 24.36 s and 4.74 vs 4.70 s (within noise). `count` is
   bound by its recursion, not by word operations. Reverted.

Tests: `memoised_created_matches_a_direct_count_through_flips` (mutants: no common-neighbourhood clearing, no row
clearing, a lower bound served as exact, the colour test inverted: all fail it),
`memo_stays_true_through_search_with_preparation_and_ejection` (mutants: trial stores not logged, rollback after a
kept chain: both fail), `capped_delta_is_exact_up_to_the_bound_and_above_it_otherwise` (mutants: a skip returning
the bound, the cap one too low: both fail). 23 tests pass on both machines.

| workload (CPU s, same seed and iterations; M4) | before | after | |
|---|---|---|---|
| W3: a 241 near miss, 45 conflicts, 12,000 iterations | 45.5 | **7.4** | **6.2×** |
| W1: start of a 241 try (copy vertex, 84,302 conflicts), 2,000 iterations | 6.8 | **1.9** | **3.6×** |
| W2: a 240 polish (drift 100,000, then 8,000 iterations) | 46.5 | 28.8 | 1.6× (drift alone is 25.4 s) |
| W4: exact descent of the K240 precursor (SAT-bound) | 20.5 | 20.6 | same; both outputs are K240 itself |
| M1, W3 6,000 iterations | 37.6 | **6.5** | **5.8×** |

Installed ~21:05Z: M4 `target/release/repair` (md5 1044ff95…, pinned `bin/repair-20261121memo`), M1 (md5
9b40ddbb…, `bin/repair-m1-20261121memo`); running tries finish on the old binary, new ones use the new. Time limits
are unchanged, so a 900 s try now does the work of 3,000–5,500 s. The end line also reports `memo_hits`,
`memo_misses`. Left: drift's 100,000 free-flip tests (25 s per polish, about 4%).

GPU: not a fit for this workload. The search is a sequential walk; each step is a few dozen small, data-dependent,
early-exiting clique counts on a ~60-vertex neighbourhood, so a kernel launch costs more than the work, and the
hunt's solvers (CaDiCaL) are sequential too. The parallelism we have is across independent ladders, which the CPU
cores already use; a GPU version would mean rewriting the whole search to run thousands of walks in lockstep.

### Rung 241 (from ~20:10Z)

- ~22:12Z: L42's end-game at 240 ended at 6 (sweep 6 → 6, 1,274 s) and it fell back to tries at 240 from n239;
  stopped and replaced by **L52** (from n240, 1,800 s tries, same end-game as L50/L51). Bests at 241 then:
  m1-L47 **4** (polish chain 34 → 27 → 20 → 15 → 10 → 7 → 4), L41 **6** (29 → 23 → 11 → 6), L51 16; at 240
  L40 2, L39 4, m1-L46 3, m1-L43 6.
- Profile of the SAT steps (`sample`, 8 s each, live): L40's `--rebuild` and L41's `--descend` are both about 80%
  in CaDiCaL's `propagate`; `State::flip` + `enumerate` (the CEGAR bookkeeping) are about 7% of the descent.
  So the exact end-game is solver-bound; the clique-side memo does not help it.
- **Second K240** (~22:26Z, `ladder/m1-L46-n239/n240.txt` = `ladder-seeds/n240-b.txt`, md5 3951943f…): **0 mono K8
  by all three counters**; red degree 76–179 (not Paley). From the *first* K239's lineage (n239), so independent of
  n240 (n239-b's): m1-L46's 1,800 s copy try 5 at 240 ended at 11; drift polish 6, sweep 4, polish 3, sweep 3,
  rebuild 3, polish 2, **sweep 2 → 0** (162 s). It differs from n240 in 1,711 of 28,680 edges. m1-L46 climbs on
  from it. Then L39 (240 end-game at 4) → **L53** and m1-L43, m1-L45 (240 chains at 6, 8) → **m1-L54**, **m1-L55**,
  all from n240-b at 241 (1,800 s tries, no quick tries). At 241: 6 ladders on n240 (L41, L48–L52) + m1-L47, and
  4 on n240-b (L53, m1-L46, m1-L54, m1-L55); L40 finishes its 240 chain (at 2).

### K241 (~22:31Z)

- **K241** (`ladder/L41-eg38-13/n241.txt` = `ladder-seeds/n241.txt`, md5 00eab3d3…): **0 mono K8 by all three
  counters** (repair's recount, `clique_census`, `repair_seed.py --check`); red degree 74–185 (not Paley). From n240
  (L41 climbed on from its own K240): copy try 12 (900 s, vertex 72 copied, joined blue, start 57,922 conflicts) at
  29; drift polishes **29 → 23 → 11 → 6**, sweep 6 → 5, polish 5 → 1, **exact descent 1 → 0** (98 s). It differs
  from n240 in 1,345 of the 28,680 edges on vertices 0–239. About 2 h 25 min after K240, and the first rung
  whose winning try and polishes all ran on the faster `repair`.
- L41 climbs at 242. L40 (240 chain at 2) and L48–L52, m1-L47 (241 from n240) were stopped; **L56–L58** (900 s
  tries) and **L59–L61** (1,800 s) on the M4 and **m1-L62** (1,800 s) on the M1 climb from n241. L53, m1-L46,
  m1-L54, m1-L55 stay at 241 on n240-b for an independent K241.

### CaDiCaL presets for the exact descent (scratch build, 2026-11-21 ~22:15–22:40Z): no speed lever

A scratch copy of `repair` (not deployed) that takes the solver preset from an environment variable and logs every
window. W4 = the 3-conflict K240 precursor, W5 = L42's 6-conflict 240 state (its sweep at 10 s made no progress).
`--descend 10`, all presets run at the same time:

| | W4 end (windows, timeouts) | W5 end (windows, timeouts) |
|---|---|---|
| default | **0** (6, 1) | 6 (1,440, 63) |
| `sat` | 1 (244, 13) | **4** (1,918, 84) |
| `unsat` | 2 (722, 45) | 6 (1,440, 63) |
| `plain` | 1 (244, 13) | – |

On the 1,440 paired W5 windows (same order until `sat`'s zero) the UNSAT times match (`sat`/default median 0.96,
`unsat` 1.01), 1,365 are UNSAT for all three and 54 time out for all three; `sat` and default disagree on 21 (8 one
way, 12 the other, and one window **default timed out on was a zero for `sat`**). So no preset is faster; they decide
different windows, and a 10 s timeout can hide a zero. On W5, timeouts were 48% of the descent's time (63 × 10 s)
and 1,377 UNSAT windows the other 52% (0.5 s each). Not worth deploying on two workloads that split one each; the
portfolio idea (re-try a timed-out window under `sat`) stays on the list.

### Rung 242 (from ~22:36Z), and the polish cap

End-game chains so far at 239–241 (try or `--endgame` state → lowest state reached): 12 → 0, 16 → 0, 17 → 6, 18 → 9
(239); 11 → 0, 22 → 0, 22 → 2, 22 → 4, 26 → 6, 30 → 8, 32 → 4, 34 → 4 (240); 20 → 13 (stopped), 29 → **0**, 34 → 3,
39 → 23 (stopped after one polish) (241). About a third reach 0, and the start predicts the end only weakly, but
nothing above 40 has been tried because of `--polish-max 40`. So from ~22:55Z three more ladders from n241 use
**`--polish-max 60`**: L63 (900 s tries), L64 (1,800 s), m1-L65 (1,800 s), beside L41, L56–L61 and m1-L62 at 40.

### K242 and a second K241 (2026-11-22 ~04:25Z)

- **K242** (`ladder-seeds/n242.txt`, md5 6d69ece392781953954e26d2df029484; three counters 0/0, red degree 69–179,
  14,543 red edges of 29,161) came from **L64** (one of the `--polish-max 60` ladders, 1,800 s tries) from n241:
  copy try 2 at 28 → drift polishes 25, 20, 13, 8, 8, 6 → sweep 3 → rebuild 3 (no change) → polish 3 → polish 2 →
  sweep 2 → rebuild 2 (no change) → polish **0** (161 s). Nine polishes. The start (28) was below 40, so the higher
  cap was not what won it. The gap to Paley(281) is now 39 vertices.
- **Second K241** (`ladder-seeds/n241-b.txt`, md5 7cd4d10c1b9e99bbc49b5ed8cbef6c2a; three counters 0/0, red degree
  79–173, 2,019 edges from n241) came from **m1-L54** on n240-b: copy try 7 → drift polishes 21, 17, 13, 13, 12, 12,
  9, 7, 4 → sweep 4 → polish **0**. Two independent lineages again.
- Rung 242 took ~6 h and 98 tries (8 quick 60 s ones, 49 at 900 s, 41 at 1,800 s). Try ends: 900 s min 33, quartile
  57, median 92 (13 at ≤ 60); 1,800 s min 28, quartile 76, median 105 (5 at ≤ 60). So doubling the try length bought
  nothing visible. Chains (start → lowest): 28 → **0**, 32 → 10, 33 → 22, 40 → 21, 40 → 29, 45 → 14 (the one cap-60
  chain that ran so far; it did go further than two of the cap-40 ones). L41, L56, L57, L58, L60, m1-L62 and m1-L65
  stopped ("every try failed") before the win.
- **What the end-game steps have bought** (every ladder log on both machines, 2026-11-22 ~04:35Z):

  | step | runs | improved | reached 0 | hours |
  |---|---|---|---|---|
  | drift polish | 246 | 138 | 4 | 40.1 |
  | sweep (exact descent) | 33 | 13 | 6 | 6.2 |
  | rebuild (exact row) | 6 | **0** | 0 | 5.8 |

  Every sweep that reached 0 started at 1–3 conflicts; sweeps at 5–6 took them to 3–4. In-ladder rebuilds (2–3
  conflicts, 2,700–4,800 s each) never changed a state; L64's two cost ~2 h of its winning chain. (The one rebuild
  success, the second K238, was a standalone `repair --rebuild` on a 2-state.) So from ~04:35Z new ladders run
  **`--rebuild-max 0`**.
- From ~04:35Z: **L78–L83** (900 s × 12 and 1,800 s × 8) on the M4 and **m1-L86, m1-L87** on the M1 climb at 243 from
  n242, with **L64** (auto, rebuilds still on); **L84, L85** (M4) and **m1-L88, m1-L89** (M1) climb at 242 from
  n241-b, with **m1-L54** (auto, rebuilds still on, cap 40). All new ones: `--polish-max 60 --rebuild-max 0`.
  (L66–L73 and m1-L74–L77 ran for ~5 min with rebuilds on before this restart; their directories hold only first-try
  files.) L53, L59, L61, L63, m1-L46 and m1-L55 were stopped (their rungs were won).

### Two end-game checks (2026-11-22 ~04:35–05:05Z): both null

- **A longer sweep window does not finish stuck 2-states.** L64's 242 state (`try-n242-2.polish7.sweep.txt`) and
  L53's 241 state (`try-n241-1.polish8.sweep.txt`), both left at 2 by `--descend 10`, re-run with `--descend 60`:
  both still 2, in 1,263 s and 1,346 s (vs 253 s and 400 s at 10 s). Keep 10 s.
- **Try length.** Three 1,800 s tries from 243 copy starts with `--log-secs 30` (on the M1 with all 8 cores busy):
  best at 300 / 900 / 1,800 s = 278 / 191 / 176, 491 / 300 / 247, 247 / 241 / 195. So tries still gain 0–19% after
  900 s, most of the drop is before it. On the per-core-hour rate of tries at **≤ 40** (wins started at 11–29),
  1,800 s tries matched or beat 900 s ones on the M4: 0.57 vs 0.42 per core-hour at 241, 0.24 vs 0.16 at 242 (small
  numbers); at ≤ 60, 900 s did better (1.06 vs 0.24 at 242). So the 900 s / 1,800 s mix stays.
- From ~05:07Z two more at 243 from n242 on the M1 (its trajectory cores were free): **m1-L90** (900 s × 12) and
  **m1-L91** (1,800 s × 8), same options. At 243 so far: L78's first try 54 → polish 43; the rest 82–314.

### Rung 243 is harder; slot supervisor (2026-11-22 ~09:08Z)

- **4.5 h at 243 from n242, no K243.** About 100 tries: best 54, most 60–380, medians ~150–170 (at 242 from n241 the
  medians were 92–105, at 242 from n241-b ~100). The step from 242 to 243 (~95 → ~165) is much larger than
  any earlier one (238: 30–57, 240: 60–69, 241: 57–91, 242: 92–105), so n242 looks like a poor base rather than 243
  being uniformly harder. Chains: 54 → 34 (L78), 46 → 40 (L80). At 242 from n241-b: 38 → 30 (L84), 40 → 26 (m1-L89),
  59 → 33 (m1-L88), no K242.
- **Cores sat idle.** By ~07:00–09:00Z, 12 of the 16 ladders had stopped ("every try failed"). The waiters only fired on
  a win or when every ladder had stopped, so this went unnoticed until m1-L90/L91 stopped (M4 load ~6).
- **Fix:** `slots.py RESULTS_DIR SPEC.json` (copy here, plus `slots-m4.json`; the M1 runs `slots-m1.json`) keeps
  each slot's ladder running: it re-reads the spec every 60 s, finds a live ladder with `pgrep -f "repair_ladder.py
  .*ladder/<slot>-<k> "`, launches `<slot>-<k+1>` when there is none, and uses a slot's `endgame` state only once.
  Ladders run in their own session, so restarting the supervisor is safe. `zeros.py` lists every verified zero in the
  logs; the waiter fires on any zero not in its starting baseline.
- **From ~09:08Z** (all `--polish-max 60 --rebuild-max 0`):
  - **243 from n242:** A1, A2 (end-game on L78's 34-state, then tries), B1 (end-game on L80's 40-state), C1–C4, and
    H1, H2 (M1).
  - **242 from n241** (sibling K242s = new bases for 243): D1–D4, and G1, G2 (M1).
  - **242 from n241-b:** E1 (end-game on L84's 30-state), E2, E3, and F1, F2 (M1; end-games on m1-L89's 26-state
    and m1-L88's 33-state).

### Base softness: mono K7s, and `soften` (2026-11-22 ~09:10–09:20Z)

A copy try adds v′ with v's row; the new edge vv′ in colour c starts in exactly as many K8s as there are colour-c K7s
through v. So the base's mono K7 count matters, and n242 is the outlier:

| seed | n240 | n240-b | n241 | n241-b | n242 |
|---|---|---|---|---|---|
| mono K7 | 6,296,859 | 5,798,149 | 6,303,939 | 5,876,374 | **6,862,495** |
| median K8s per flip (red / blue) | 1,386 / 1,804 | 1,147 / 1,747 | 1,342 / 1,823 | 1,326 / 1,539 | **1,541 / 1,910** |
| free flips (red + blue) | 815 | 783 | 750 | 544 | 778 |

(Free flips do not track try quality: n241-b has the fewest and its 242 tries were as good as n241's.)

`soften/` (scratch crate, source copied here; not part of `repair`): from a K8-free colouring, take random flips that
keep it K8-free and strictly lower the mono K7 count (the change for uv is K5s in its common other-colour
neighbourhood minus K5s in its common own-colour one). The end line recounts both from scratch. It stalls in
~20 s:

| seed | mono K7 before | after | flips | file (three counters 0) |
|---|---|---|---|---|
| n242 | 6,862,495 | 5,029,225 (−27%) | 225 | `ladder-seeds/n242-s.txt` (md5 762e0f8d) |
| n241 | 6,303,939 | 4,860,493 (−23%) | 176 | `ladder-seeds/n241-s.txt` (md5 aaa79fb7) |
| n241-b | 5,876,374 | 4,803,276 (−18%) | 147 | `ladder-seeds/n241-b-s.txt` (md5 f81c74f2) |

Taking neutral moves too (`--zero 0.2`, 120 s) ended at 5.05M on n242: no better. **A/B from ~09:18Z:** C1–C3 climb
at 243 from n242-s (control: A1, A2, B1 after their end-games, C4, H1, H2, and ~100 earlier n242 tries). D1, D2
climb at 242 from n241-s (control: D3, D4, G1, G2, ~50 earlier n241 tries). E2, E3 climb at 242 from n241-b-s
(control: E1, F1, F2, ~50 earlier n241-b tries).

### Softening A/B: null (2026-11-22 ~12:30Z)

Try ends (`softab.py`, both machines; tries only, not polishes):

| arm | tries | min | quartile | median | ≤ 60 | start median |
|---|---|---|---|---|---|---|
| 243 from n242-s | 30 | 77 | 131 | 167 | 0 | 64,883 |
| 243 from n242 (control) | 124 | 44 | 116 | 164 | 5 | 83,399 |
| 242 from n241-s | 8 | 48 | 55 | 76 | 3 | 68,478 |
| 242 from n241 (control) | 113 | 28 | 70 | 104 | 21 | 77,113 |
| 242 from n241-b-s | 15 | 57 | 93 | 138 | 1 | 65,579 |
| 242 from n241-b (control) | 39 | 38 | 81 | 105 | 6 | 73,884 |

Softening cuts the copy's starting K8s by ~20%, but the repair forgets the start: try ends are the same (n241-s a
little better on 8 tries, n241-b-s worse on 15, n242-s the same on 30). **The base's mono K7 count is not what
makes 243 hard.** All slots back on the unsoftened seeds from ~12:35Z.

### Difficulty by rung (try ends, every ladder log, ~12:31Z)

| n | 234 | 235 | 236 | 237 | 238 | 239 | 240 | 241 | 242 | 243 |
|---|---|---|---|---|---|---|---|---|---|---|
| tries | 41 | 38 | 38 | 128 | 151 | 50 | 94 | 63 | 175 | 154 |
| min | 1 | 1 | 5 | 10 | 8 | 12 | 11 | 15 | 28 | 44 |
| median | 21 | 19 | 28 | 58 | 85 | 87 | 92 | 88 | 105 | 166 |
| try core-h | 2.9 | 1.7 | 2.1 | 2.3 | 6.0 | 1.4 | 12.5 | 19.1 | 64.1 | 58.0 |

No try has ended at 0 since 233; every rung from 234 up was won in the end-game (polishes, then a sweep at 1–3).

### Polish patience (2026-11-22 ~12:35Z)

The best 243 state, 9 conflicts (`ladder-seeds/st243-9-H1.txt`, md5 4d4453a1, 1 red + 8 blue, from M1 H1-1's
try-n243-1.polish11), came at the **last** polish the cap of 12 allowed, from a chain still falling (31, 23, 21, 20,
20, 20, 12, 12, 10, 9); the ladder then dropped it for a fresh copy. Over every chain on both machines (1,250 tries),
the new lows came after 0 / 1 / 2 / 3 / 4 / 5 / 6 non-improving polishes 185 / 28 / 12 / 4 / 2 / 1 / 3 times (longer
gaps were never seen because of the cap). `repair_ladder.py --polish-patience K` (tests
`test_polish_patience_stops_a_chain_only_after_p_polishes_without_a_new_low`, `..._still_capped_by_polish_tries`; 14
of 14 pass) ends a chain after K polishes in a row with no new low. From ~12:36Z all new ladders run
`--polish-tries 60 --polish-patience 6` (232 of the 235 observed new lows within patience 6). C1-4, C2-4, C3-3 (M4)
and H2-2 (M1) each run their end-game on the 9-state with their own seeds.

### The 9-state, and two more nulls (2026-11-22 ~12:40–14:20Z)

- **Exact descent on the 9-state** (`--descend 10`): still 9 after 4,300 s. No conflict there can be removed by its own
  edges plus one whole row without creating another.
- **The four end-games on the 9-state** (C1-4, C2-4, C3-3, H2-2; drift polishes, patience 6): 9 → 8 in three of them
  within 1–5 polishes, then flat (C1-4 and H2-2: 8 six times in a row; C2-4: 9 six times). 24 polishes, none below 8.
- **Fast climb to 282** (`scratchpad climb282/`: from n242, one `--extend 300` vertex per rung with 60 s of repair,
  keeping the best state whether or not it is 0): the counts run away (243: 80, 250: 6,231, 260: 75,626, 270: 196,935,
  282: 349,963), and at ~350,000 conflicts the engine makes ~200 iterations a second (a flip scans the whole conflict
  list). Stopped. The engine is only useful near 0; a 282 number from it would need a slow climb with long repairs at
  every rung.

### Cremer §3.3 mutations in `repair` (2026-11-22 ~14:00Z; scratch build `bin/repair-20261122mut`, md5 70dc3d84)

From the paper's full text (§3.3): when repair stalls, change a small region and repair again. Cremer's last steps
were section crossovers (6 → 3 → 1 → 0; the last copied 26 donor colours from the same lineage, raising the count to
73) and patches (2 → 1 → 0; four random flips raised it to 140). New options:

- `--patch K` / `--cross DONOR [--cross-pairs 26]` with `[--region 8]`: a region S around a vertex drawn by its number
  of conflicts (it, then its conflicts' vertices, then random ones); patch flips K random pairs inside S, cross copies
  the donor's colour on K random pairs meeting S where it differs. Tests `region_starts_at_a_conflict_vertex_...`,
  `patch_flips_distinct_pairs_inside_the_region_...`, `cross_copies_donor_colours_on_pairs_meeting_the_region_...`.
- `--freeze F`: the mutated pairs may not flip for the first F iterations (no aspiration; preparation and ejection
  wait). Test `frozen_edges_keep_their_colour_for_the_whole_freeze` (orders with no good colouring, so the search runs
  the whole freeze; mutants with the kick or the ejection check removed both fail it). 27 of 27 pass.

On the 9-state: a 4-flip patch makes **159,437** conflicts (a random flip here costs thousands, against tens at
(8,10)), and a 26-pair crossover from an 8-state makes 136. **Without a freeze the repair simply flips them back** (9
again within 20 s). The four pool states (the 9 and three 8s) differ pairwise on only 658–753 edges.

### Why the 243 states stick: one locked cluster (2026-11-22 ~14:40Z)

- **Crossover with a freeze, null.** 3 lanes (`scratchpad mut/mutlane.py`; each run: drift 100,000, `--cross` a
  pool state, 26 pairs, `--freeze 100000`, 600 s), 12 runs from the 8/9-states: 8 six times, then 9, 11, 12, 19, 49,
  51. None below 8.
- **All of them have the same 8 blue K8s** (listed exactly by a scratch lister, `scratchpad listk/`): every one
  contains {44, 137, 224, 242}, and 242 is the rung's copy of 224 (H1-1 try 1, joined blue). The others come from 8
  more vertices (15, 29, 64, 80, 197, 210, 231, 236). The 9-state is these 8 plus one red K8. Polishes and crossovers
  only rearranged the rest of the colouring.
- **Breaking cost** (exact, every edge of the 8 conflicts): the cheapest flip, 15–29, removes 1 and creates 178;
  then 210–242 removes 2 and creates 707, and 210–231 removes 1 and creates 1,182. The 6 edges inside {44, 137, 224, 242}
  each remove all 8 but create 62,561–119,660 red K8s (the four share 120–135 red neighbours).
- **Targeted preparation, null** (`scratchpad preptarget/`: free flips only, so the conflicts never change, inside the
  target's endpoints + their common other-colour neighbourhood, kept if the target's created count does not rise):
  15–29's 178 fell to 144 in 10 s, then 144 for 80 s (120M candidates, 11,700 tie moves). Without ties, one move.
- **Lesson:** a chain whose conflicts all go through the copied vertex and its twin is a dead end. List the
  conflicts before spending end-game time on a state.

### Cap-cut chains at 242, and rescue end-games (2026-11-22 ~14:50Z)

Scan of every chain on both machines (`scratchpad capcut.py`: the last polish allowed by the old cap of 12 was a new
low): at 242, **D3-1 try 6 reached 8** (…, 12, 12, 11, 9, 9, 8) and **D2-2 try 4 reached 12** (…, 15, 15, 14, 12), both cut.
Unlike the 243 trap, they are soft: D3-1's 8 (6 red, 2 blue) share no vertex set, and the cheapest break, 5–49,
removes 1 and creates 4 (D2-2's 12: removes 1, creates 9). Targeted preparation for 180 s did not break either (5–49
stayed at 4). Saved as `ladder-seeds/st242-8-D3.txt` (md5 a703d7c2) and `st242-12-D2.txt` (md5 cf36033e). From
14:53Z, D1-3 and D3-2 run end-games on the 8, and D2-3 on the 12 (patience 6, cap 60).

### Cores back to the hunt (2026-11-22 ~14:53Z)

The ladder cannot reach 283 (each rung costs more: 64 core-h for 242, 58+ for 243), and a K243 is still 38 short of
Paley(281). The hunt for a third rigid island is the line that can. But it had only one refine lane: the lane filler
needs 30 GB free and `df` shows 19 GB, without the ~480 GB of APFS purgeable space. Changes:
`results/coset-families/fill-lanes7.sh` (fill-lanes6 with the floor at 12 GB; watch14 alerts at 10 GB) and
`results/hunt-lanes.txt` 6 → 4 (the refine lane plus 3 two-job lanes: cay301d, Cayley 301–400 run 4, 670 batches).
The M4 ladder slots go from 14 to 8 (A2, C4 at 243; D1–D4, E1, E3 at 242; A1, B1, C1–C3, E2 off).

### Second K242, `n242-b` (2026-11-22 ~19:17Z)

**Slot D3-2** (M4, seed `n241`, 1,800 s tries) found it, but **not** through its end-game. The end-game on
`st242-8-D3` went 8 → 7 → 5 → 4, then six polishes without a new low, so patience ended it. The ladder then ran its
first copy try from `n241`:
- **Copy:** vertex 7, joined blue.
- **Repair:** 68,860 → 17 conflicts in 1,800 s.
- **Polish and sweep chain:** 10 → 2 → sweep 1 → three polishes at 1 → **sweep of polish 4: 0** (77.8 s).
- **Time:** the whole try chain took about 1.7 h.

**Verification:**
- Three counters all agree on 0 monochromatic K8:

  | counter | red | blue |
  |---|---|---|
  | `repair` start line | 0 | 0 |
  | `clique_census` | 0 total | |
  | `repair_seed.py --check` | 0 | 0 |

- Red degrees are 73–175, with 14,535 red edges out of 29,161.
- Saved as `ladder-seeds/n242-b.txt` on both machines (md5 5027d746509d23cad081ff804df45471).

**How it relates to the first K242:**
- It differs from `n242` in 1,304 of 29,161 edges.
- On the first 241 vertices it is 1,153 edges from `n241`; `n242` is 1,096 from it.
- So it is the same K241's second child, **not** an independent lineage. The `n241-b` slots (E1, E3) are the ones
  that could give an independent K242.

**Rescue end-games at the time:** both are still setting new lows, so patience keeps them going.
- D1-3 (the 8-state): 8 → 2 over 14 polishes.
- D2-3 (the 12-state): 10 → 1 over 16 polishes.

**Slot changes (M4):**
- C4 (243 from `n242`, chain stuck at 34) and D4 (plain 242 from `n241`) are off; both chains were stopped.
- **J1** (900 s × 12, base 2400) and **J2** (1,800 s × 8, base 2500) climb to 243 from `n242-b`, from 19:24Z.
- D3-2 itself is climbing to 243 from the same K242.

**M1:** paused at the owner's request from 18:19Z to 06:19Z on Nov 23 (SIGSTOP of the supervisor and all six ladder
process groups). `~/ramsey-sat/results/repair/resume-m1.sh`, run by a wall-clock waiter, resumes it.

### Third K242, `n242-c` (2026-11-23 ~04:38Z)

**Slot D2-3** (M4, seed `n241`, 900 s tries) found it, and again **not** through its end-game.
- **End-game:** the 12-state end-game reached 1 after 16 polishes, then patience ended it after seven more polishes at 1.
- **Copy tries from `n241`:** 153, 51 (polished to 28), 140, 146, then **try 4**:
  - copy of vertex 179, joined blue, 83,647 → 44 conflicts in 900 s;
  - polishes 33 → 16 → 14 → 14 → 13 → 7 → 7 → 6 → sweep 5 → 2 → sweep 1, then three polishes at 1;
  - **polish 12: 0**.

**Verification:**
- Three counters all agree on 0 monochromatic K8.
- Red degrees are 71–179, with 14,529 red edges.
- Saved as `ladder-seeds/n242-c.txt` on both machines (md5 750a5636bd9e4786df476d5e8d067a43).

**Relations to the others:** 1,310 edges from `n242`, 1,400 from `n242-b`, and 1,415 from the 12-state it was
rescuing. Like the others, it is a child of `n241`.

**What won rung 242 twice, and what didn't:**
- **Long polish chains on fresh tries:** both new K242s came from them, under `--polish-tries 60 --polish-patience 6`.
  D2-3's zero came on its **13th** polish (polish 12), so the old 12-polish cap would have stopped the chain one polish
  short.
- **Rescue end-games of old cap-cut states:** none of the three reached 0. They stalled at 4 (D3-2), 1 (D2-3) and
  2 (D1-3).
- **Try counts since the change:** at 242, about 17 tries from `n241` gave 2 zeros, and 17 from `n241-b` gave none
  (best 9). Before the change, rung 242 took about 98 tries for one zero. That is a small sample from different
  chains, so it is suggestive only.

**At 243 so far**, the copy tries from `n242-b` end lower than any of the roughly 100 from `n242`:
- **Best try ends:** 22, 23 and 32 for `n242-b`, against 44 and 48 for `n242`.
- **Lowest polishes:** 14 (D3-2, J2-1) against 16 (A2-4). The 8-state and 9-states from `n242` are the trapped ones.

**Slot changes (M4, 04:42Z):**
- **Off:** D1 (D1-3 stopped).
- **New:** **J3**, 243 from `n242-c` (1,800 s × 8, base 2600).
- **Reseeded:** D2's next chain uses `n242-c` and D3's uses `n242-b`, both at 243.
- **Running:** D2-3 and D3-2 are climbing at 243 from their own K242s.
- **Result:** 243 has A2 (`n242`), J1, J2 and D3 (`n242-b`), and J3 and D2 (`n242-c`). 242 keeps E1 and E3 (`n241-b`),
  which are after an independent K242.

**M1 after its pause (resumed 06:19:39Z on Nov 23, on schedule):**
- **Reseeded at 06:26Z:** G1 → `n242-b`, G2 → `n242-c`, H1 → `n242-c`, H2 → `n242-b`, all at 243.
- **Stopped and restarted:** G2-2 (242, low 27), H1-2 (243 from `n242`, low 32) and H2-3 (243 from `n242`, first try
  100). They are now G2-3, H1-3 and H2-4.
- **Left running:** G1-1 is at 3 at 242. Its next chain will use `n242-b`.
- **Unchanged:** F1 and F2 stay on `n241-b` at 242, to look for an independent K242.
- **243 overall:** 4 slots on `n242-b` and 4 on `n242-c` across the two machines (plus D3 and G1 once their current
  chains end), and 1 on `n242` (A2).
- **A/B note:** slot names no longer imply a seed (C, D, G and H have changed seeds), so `scratchpad softab.py`'s arms
  are stale. Group tries by the `seed` field in `slots-*.log` instead.

### Rung 243 from the new K242s: a 2-state (status 2026-11-25 ~19:50Z)

No new zero at n ≥ 242 since `n242-c`. Tally since 2026-11-22 14:50Z (`scratchpad rungstat.py`, by the seed in
`slots-*.log`; M4 + M1):

| rung | seed | tries | min try end | median | lowest state |
|---|---|---|---|---|---|
| 243 | `n242` | 156 | 39 | ~148 | 8 (the old trap) |
| 243 | `n242-b` | 340 | 22 | ~140 | **2** (J1-4) |
| 243 | `n242-c` | 322 | 34 | ~170 | 8 (D2-9) |
| 242 | `n241-b` | 309 | 22 | ~118 | 4 (E3-13, F1-6) |

**J1-4 (M4, `n242-b`, 900 s tries):**
- **Try 2:** copy of vertex 194, joined blue, 25 conflicts at the end of the try.
- **Polishes:** 21 → 12 → 11 → 9 → 8 → 5 → 4 → 3 → **2** at polish 14. Seven more polishes stayed at 2, then
  patience ended the chain (2026-11-24).
- **Saved** as `ladder-seeds/st243-2-J1.txt` (md5 5629f1b9).

**The two conflicts** are blue K8s that share the blue K7 {15, 64, 80, 137, 197, 221, 242}, plus vertex 6 for one
and 224 for the other. Vertex 242 is the copy of 194.

**Breaking cost (exact):** the cheapest flip, 221–242, removes both conflicts but creates 147. Every other edge
creates 423 or more. So single flips cannot finish it.

**The structure behind it:**
- {15, 64, 80, 137, 197, 224} is a **blue K6 in every seed**, `n241-b` included: every lineage descends from the same
  202-vertex colourings.
- The blue K5 {15, 64, 80, 137, 197} has a common blue neighbourhood of only 5–9 vertices, and that neighbourhood must
  have no blue triangle.
- The 2-state's two K8s are exactly two such triangles, {6, 221, 242} and {221, 224, 242}.
- The old 243 trap from `n242` sits on the same vertices.

**Exact tests (running from 19:50Z, `scratchpad st243-2/`):** for each of the seven shared vertices v, delete v. The
result is a K8-free K242, as all three counters confirm. Then ask `repair --extend 1 --extend-sat 14400` whether a new
vertex fits. That is exactly asking whether v's row can be rebuilt with no conflict, so **SAT on any of the seven is a
K243**.

**Result (2026-11-25 23:48Z): del64 is SAT, a K8-free K243.** The other six (deleting 15, 80, 137, 197, 221, 242)
timed out at 14,400 s.

## K243, `n243` (2026-11-25)

- **How:** the J1-4 2-state with vertex 64 deleted, plus the row CaDiCaL found for a new vertex. The solve took
  11,455 s, on 3.22M clauses.
- **File:** `ladder-seeds/n243.txt`, md5 a28e1ac2. Also copied to the M1.
- **Verified (three counters, all 0):**

  | counter | red K8 | blue K8 |
  |---|---|---|
  | `repair --iters 1` start line | 0 | 0 |
  | `clique_census` "mono 8-cliques" | 0 | 0 |
  | `repair_seed.py --check` | 0 | 0 |

- **Other checks:**
  - The first 242 vertices are exactly del64.
  - Red degrees range from 73 to 177. The new vertex has red degree 166.
- **The new row is a big rewrite:** it differs from vertex 64's old row on 58 of 242 edges (24%). No local repair
  would have found it. The rebuild worked because it was exact and was given hours: the same test on K238's 2-state
  needed 104 s.
- **The blue K6 core survives:** the new vertex is blue to all of {15, 80, 137, 197, 224} (old labels), so it
  replaced vertex 64 inside the K6. In the new labels, the K5 {15, 79, 136, 196, 223} has a common blue neighbourhood
  of 7 vertices, including the new vertex 242.

**Lesson.** On a state whose conflicts all share a vertex v, *delete v and ask for a one-vertex extension* is the
exact row rebuild. Here it needed up to ~3.2 h of CaDiCaL, and the choice of v mattered: 1 of 7 was SAT within 4 h.
The ladder's built-in rebuild is off in every slot spec (`--rebuild-max 0`). When it is on, it gives each row `--rebuild-secs`, 120 s by default, which is far too little at this size.

**What runs now (from 23:51Z):**
- **M4:**
  - A1, A2, B1, D2, D3, E1, E3 and J3 climb to 244 from `n243` (seed bases 4000–4700, no endgames).
  - J1 and J2 stay on `n242-b` at 243, looking for a second K243.
  - Killed by PGID to restart on the new seed: D3-11, D2-12, J3-13, A2-15, E1-10, E3-13. E3-13 was a 4-state at
    242, stuck for 37 polishes.
- **M1:** all six slots on `n243` (seed bases 5000–5500). Specs backed up as `slots-*.json.bak-20261125a`.
- **Direct exact extension of `n243`:** `scratchpad k243/ext-direct.log`, 43,200 s. SAT here is a K244.
- **`scratchpad finisher.py 244 6 4 14400`:** the exact test, automated.
  - Every 5 min it reads both machines' ladder logs.
  - It takes every state at n ≥ 244 with 6 or fewer conflicts that is a new low for its chain/try.
  - It lists the state's K8s with `listk` (the count must equal the log's) and takes their common vertices.
  - For each common vertex v, it runs `--extend 1 --extend-sat 14400` on G − v: fewest conflicts first, at most 4 at
    a time.
  - A SAT row is recounted with all three counters; on a verified zero it prints ZERO and exits.
  - State and work files are in `scratchpad fin/`. The functions were smoke-tested against the 2-state: 2 conflicts,
    the same 7 common vertices, `delete(64)` byte-identical to `del64.txt`, and `verify` giving (0, 0) on the K243.

- **Hunt lanes 4 -> 3 (2026-11-25 ~23:58Z)** (`results/hunt-lanes.txt`, backup `.bak-20261125`). This frees two cores for the 244 climb. The filler drains, so no lane is killed.

### Rung 244, first 15 h (status 2026-11-26 ~15:00Z)

- **Direct exact extension of `n243`:** CaDiCaL ran for 43,200 s and hit the limit with no answer (6.51M clauses).
- **Ladders since 23:51Z** (`scratchpad rungstat.py`):

  | machine | tries | min try end | median try end | lowest state |
  |---|---|---|---|---|
  | M4 | 215 | 23 | 195 | 13 (D2-13) |
  | M1 | 128 | 24 | 219 | 12 (G2-12) |

  The median was ~166 at 243.
- **Second K243 hunt:** J2-10 (`n242-b`) reached a 243 **2-state**. Its conflicts are one red and one blue K8 with no
  common vertex.
- **Conflicts are concentrated at 244 too:**
  - D2-15's 14-state has every conflict through both 209 and 223.
  - D2-13's 13-state has 11 conflicts through each of 35, 79 and 223.
  - The heavy vertices are mostly the blue core: 15, 79, 136, 196, 223 and the new vertex 242, in `n243` labels.
- **Implication:** G − v for such a v is a K8-free K243 *different from* `n243`, and the ladder has made v's row almost
  fit. One exact rebuild of v is a direct K244 test.

**`scratchpad finisher2.py 243 16 6 14400 8 <2026-11-25 12:00Z> 4` (from 15:03Z) replaces `finisher.py`.** It no
longer needs a vertex shared by every conflict.

- **Which states:** new lows per chain/try with 1–16 conflicts.
  - M4: rung ≥ 243, files written after the cutoff.
  - M1: rung ≥ 244.
- **Jobs per state:** up to 8 vertices, those in the most conflicts first, interleaved across conflicts. A job is only
  queued if a successful rebuild would leave 4 or fewer conflicts.
- **What a job does:** delete v, then `--extend 1 --extend-sat 14400`. That is an exact rebuild of v's row with every
  other edge fixed. `--extend` accepts a base that still has conflicts: it keeps them and asserts the totals match.
- **On SAT:** the result is listed again and queued as a new state, and its parent's queued jobs are dropped. This
  makes disjoint conflicts finishable one row at a time, as in J2-10's 2-state.
- **Queue order:** higher rung first, then fewest conflicts left, then fewest now. 6 jobs run at a time.
- **On 0 conflicts:** three counters; it exits on a verified zero.
- **Tests:** the fast `delete()` is byte-identical to the slow one for v = 0, 1, 121, 242 and to `del64.txt`.
- **First queue:** 182 jobs. The first six are D2-15 del 209 and del 223 (these would leave 0 of 14), D2-15's
  15-state del 209, and B1-4 del 79 and del 207 (these would leave 1).
- **Hunt lanes 3 -> 1** to make room.

**SAT solver A/B (running from 15:05Z, `scratchpad kis/`):** the del64 instance, exported as DIMACS (242 vars, 6,150,673
clauses, one per mono K7). The known K243 row satisfies all of them. In-process CaDiCaL (the crate) needed 11,455 s.
Running now: Kissat 4.0.4 default, Kissat `--sat`, and the CaDiCaL command line, each with a 4 h limit. If Kissat is
clearly faster, the finisher switches to exporting CNF and running Kissat.

## Exploration agents, 2026-11-26 ~15:05–15:50Z

Eight parallel agents worked from `scratchpad agents/<name>/`. Seven have reported; soften-extend is still running.

### repair-perf: 1.5–2.1× faster repair, deployed on both machines

**Profile (production binary):**

| function | try (mid phase) | polish | drift |
|---|---|---|---|
| `count()` from `created()` | 91% | 73% | 56% |
| `enumerate()` in `flip()` | 6% | 17% | 38% |

**The patch** (`agents/repair-perf/repair-local-bits.diff`):
- `count_local` / `enumerate_local` renumber the common neighbourhood into one u64 or u128 word, keeping vertex order, so the search tree is unchanged. Each local row is built lazily. Above 128 vertices they fall back to the old code.
- `flip()` skips enumeration when the memo already holds an exact 0.

**Review:** the order is kept, the capped count stops at the same point, and the memo slot of the flipped edge is always reset by `forget_around`, so an exact 0 is current.

**Checks:**
- **Unit tests:** `cargo test --release --bin repair` 27/27, run in a separate target dir. The 14 ladder tests pass, though they use a fake repair binary.
- **Identity (mine), with production prep/eject options and fixed `--iters`:** end line, memo counters and `--out` byte-identical to `bin/repair-20261121memo`:

  | input | user CPU, old → new | speed-up |
  |---|---|---|
  | n243-b `--extend` | 29.5 → 16.9 s | 1.75× |
  | J2-10 2-state `--drift` | 5.0 → 3.1 s | 1.60× |
  | D2-13 13-state | 11.8 → 7.6 s | 1.55× |

  The agent's own A/B was 1.77× mid, 1.55× low and 2.1× drift.
- **The M1 build** (`~/ramsey-sat/repair-crate3`, native, offline) gives the same three end lines and md5s as M4 production, and its tests pass 27/27.

**Deployed ~15:40Z:**
- **M4:** `src/bin/repair.rs` (old copy at `repair.rs.bak-20261126`), pinned as `bin/repair-20261126bits` (md5 52f1ff2f), swapped into `target/release/repair` by `mv`.
- **M1:** `bin/repair-m1-20261126bits` (md5 880bf836), swapped into `~/ramsey-sat/target/release/repair`.

Every new try and polish now runs the faster binary. **Next targets** (each at most 7–16%): cheaper local-row builds, 192/256-bit words, prepare's candidate sort, per-edge conflict lists.

### sat-speed: WalkSAT solves del64 in ~15 s (CaDiCaL: 11,455 s)

- **Tool:** `agents/sat-speed/sls.c`, WalkSAT-SKC (`./sls CNF 2 SEED SECS 200 - - ROWOUT`).
- **del64:** with noise 0.2, 11/11 seeds SAT in 2–22 s, each a different row 13–18 bits from CaDiCaL's.
- **It is incomplete:** where only one isolated row exists (n243 minus a vertex) it stalls at about 65 violated clauses. So a high floor is not an UNSAT signal.
- **Two more K243s:** the 4 h CaDiCaL timeouts del80 and del137 stall at exactly 2 violated clauses. del80's two are blue K7s through {15, 64, 136, 196, 220, 223, 241}.

**Integrated as `scratchpad finisher3.py` (from 15:47Z), replacing finisher2.**
- **Two stages per job:**
  - ws: `scratchpad fin3/fjob.sh DEL OUT LOG 0 V`. It exports the one-row CNF (listk K7 | awk), runs `fin3/sls` with seeds 1 and 2 for 150 s each, and on SAT writes DEL plus the new vertex via `fin3/build.py`.
  - cd: CaDiCaL for 4 h, only if ws fails.
- **Pools:** 3 ws and 6 cd slots, with every ws job of a rung ahead of any cd job.
- **Restart-safe:** on start it re-queues every known state's unfinished jobs from `fin2/state.json` and adopts running cd jobs by their del file.
- **Conflict limit:** raised to 30 (left ≤ 4), so full-coverage states such as A2-16's 18-state qualify.
- **Test:** `fjob.sh` on del64 was SAT via walksat in 19 s, and the output passes all three counters.
- **Known limit:** `sls.c` arrays are fixed at 256 variables; they need enlarging before rung 256.

### ladder-data: what predicts success (M4 logs, 2,025 tries)

- **Seed matters most:**
  - At 243, n242-b gave 11/307 tries ≤30, while n242, n242-c and n242-s together gave 0/444.
  - At 242, n241 gave all 3 zeros (from 114 tries) and n241-b none (from 225).
- **Copies of core vertices** (start < 5k) end low (P(≤45) is 18% vs 3–8%) but stall at 8–30: 0 chains reached ≤2 in 160 core-h.
- **Polish:** all 7 chains that reached ≤2 were at ≤14 after 3 polishes. Patience 6 is cutting chains that still improve: the chance of a new low on the 6th polish is still 0.14.
- **Cost:** core-h per rung grows ×5–6.5 each rung. Estimates: 244 at 0.8k–3.5k core-h (4–12 days), 245 at 4k–20k core-h. The ladder alone almost never reaches 0 now; the finisher is on the critical path.
- **Concentration:** at 243–244 about 88% of conflicts run through the copied vertex or its twin, and the top vertex is in the core in 11 of 11 cases.
- **Acted on:** two 244 states have all conflicts through one vertex, so deleting it gives new K243 seeds (below).
- **Not yet done:** early polish stop (after 3 unless best ≤20–25; est. −31% polish core-h, keeps all 7 successes) and depth-dependent patience.

**New seeds `n243-b` and `n243-c`** (2026-11-26 ~15:30Z), three counters 0/0:
- `ladder-seeds/n243-b.txt`, md5 0e39ebc4: D2-15 try 8 polish2 (14 conflicts, all through 209 and 223) minus 209.
- `ladder-seeds/n243-c.txt`, md5 565112f9: A2-16 try 6 polish13 (18 conflicts, all through 235 and 242) minus 235.
- **Slots:** M4 A1, B1 → n243-c; J1, J2 → n243-b (A1-6 and J2-13 killed to restart; J1 and B1 switch at chain end). M1 F1 → n243-b, F2 → n243-c, at chain end. Specs backed up as `*.bak-20261126a`.
- **Manual exact extensions:** n243-c (= A2-16 del 235) and A2-16 del 242, 4 h each (`scratchpad newseeds/`).

### Null or closed

**lit-scout:**
- No construction beyond Paley(281) anywhere; 2023–2026 computer gains are all off-diagonal (Exoo R(5,6), AlphaEvolve, Coniglio et al., Cremer).
- No general construction reaches 282 for k = 8.
- The (8,9) K328 seed it proposed is already dead here (cut to 282 it leaves 30.6M K8s).
- Ideas not yet tried: Cremer's last-mile moves (risk chains, breaking-cost scoring, block moves) and McKay–Radziszowski interval "feasible cones" for extension rows.

**row-swap:**
- Exact single-row swaps of n243 move only within the slack of a few loose rows. Rows have a median of 3 free flips; the loose ones are 79, 136, 3, 212, 52 and 15, with 34–51.
- They never broke the blue core, and the extendability proxy is unchanged (248–253 vs 244–250).
- Six new verified K243 variants are in `agents/row-swap/g/`.
- Useful trick: flip each variable's polarity so a known row is the solver's default start.

**two-row:**
- `agents/two-row/target/release/two-row G U W` is a joint 2-row rebuild: keep-old-colour variables, lazy K6 (and K7) clauses, full recount at the end.
- It is correct on known-SAT cases, and lazy mode is 3× faster and uses 12× less memory than adding all clauses up front.
- On J2-10's 2-state all 6 pairs timed out (up to 1,110 s). Even the single row of 47 alone (with 47 and 15 deleted) did not resolve in 90 s, so the single rows are the hard part.

**paley-freedom:**
- Paley(281) is locally rigid. Non-Paley extensions of Paley minus k random vertices appear only at k ≥ 120 (none at 110), and those climbs top out around 170.
- A structured 16-vertex deletion plus one flipped edge gives a K8-free K265 (`agents/paley-freedom/h1.seed`, three counters 0). It is still Paley-derived: no extension was found in 451 CPU-s, and near-Paley re-adds are UNSAT up to distance 6.
- Not a route to 282.

**soften-extend (null, reported 15:47Z):**
- Softening n243 cuts mono K7 by about 17% but raises the extendability proxy from 234 to 258–265 (`--extend 1000` row_conflicts).
- Kissat found no answer in 25 min on two softened variants.
- **Mechanism:** n243's lopsided vertices, five of the core plus 212, 3, 156 and 52 (e.g. 79 has 759 blue K7s against 300k+ red), are what an extension row uses. Softening sends about a third of its flips to them and doubles their minority-colour K7s.
- Even targeting 79's blue K7s directly (cheapest copy 759 → 274) left the proxy at about 230.
- **Conclusion:** don't soften seeds by total K7. Files are in `agents/soften-extend/`.

### SAT solver race on del64 (known SAT; heavily loaded M4)

| solver | CPU s | wall s | result |
|---|---|---|---|
| CaDiCaL in-process (`repair --extend-sat`, crate 0.1.16) | – | 11,455 | SAT |
| CaDiCaL CLI (brew) | 1,079 | 2,521 | SAT |
| **Kissat 4.0.4 `--sat`** | **686** | **1,852** | **SAT** |
| Kissat default | 1,707 | 4,094 | SAT (2.5x slower than `--sat`) |
| WalkSAT-SKC (`fin3/sls`, noise 0.2) | ~15 | ~15–60 | SAT, 11/11 seeds |

**Change from 15:50Z:** finisher3's complete stage is `scratchpad fin3/kjob.sh DEL OUT LOG SECS`.
- It runs `kissat -q --sat --time=SECS` on the exported one-row CNF.
- `fin3/kparse.py` reads the model, and `build.py` builds the n+1 graph.
- Checked on the del64 Kissat output: the row (10 bits from WalkSAT's) gives a K243 with all three counters 0. The parser also handles UNKNOWN (timeout) and UNSAT.
- finisher2's six repair-CaDiCaL jobs were adopted and keep running to their 4 h limit. finisher3 now also adopts running fjob/kjob jobs on restart.

### Rung 244 at ~19:30Z; polish gate and deep patience

**Lows so far:** 12 (M1 G2-12), 13 (M4 D2-13), then 14–16 on six more chains. No chain at 244 has reached 10.

**The 4 h complete stage found nothing.** finisher2's six in-process CaDiCaL jobs all hit their 4 h limit at 19:04Z, and so did the two crate runs on A2-16's 18-state (del 235 and del 242). These were 244 tests from states where every conflict passes through one vertex (left 0). Kissat `--sat` took over from 19:04Z (6 jobs, 4 h each). More than 300 jobs are queued behind them.

**WalkSAT tells us nothing about solvability here.** The sat-speed agent's planted instances p0 and p200 are n243 minus one vertex, so the old row is a known solution. On both, WalkSAT stalled at 65–67 violated clauses, 126–128 bits away from that solution. So the 13–21 seen on the 244 tests doesn't mean they are UNSAT. Since 19:29Z finisher3 runs one WalkSAT job at a time instead of three (`finisher3.py 243 30 6 14400 8 1795608000 4 1`), which gives two cores back to the ladders.

**Calibration (started 19:24Z, `scratchpad kcal/`):** Kissat `--sat` with a 4 h limit on p0 and p200. This times how long it takes to find a known, isolated solution at this size, and will set the complete stage's time limit.

**`repair_ladder.py` changes, live for chains started after ~19:28Z on both machines.** Both specs' `common` now carries `--polish-gate 5:30 --polish-deep 15:10`. The scripts are backed up as `.bak-20261126b`, and 18/18 tests pass on both machines.
- **`--polish-gate G:T`:** a chain stops before its polish G, and before every later one, while its lowest state is still above T.
- **`--polish-deep D:K`:** once the chain's lowest state is at D or under, its patience is K instead of `--polish-patience`.

**Replay on ladder-data's 241–244 chains (943 core-h):**

| gate | core-h | chains reaching ≤2 | ≤5 | ≤10 | ≤2 per 100 core-h |
|---|---|---|---|---|---|
| none | 943 | 7 | 11 | 25 | 0.74 |
| 5:30 | 848 | 7 | 11 | 24 | 0.83 (+12%) |
| 6:25 | 809 | 7 | 10 | 23 | 0.86 |
| 3:20 | – | loses B1-4 (14) and J1-8 (3) | | | |

- 5:30 is the most aggressive gate that keeps every chain that reached 5 or fewer.
- **Why deep patience:** after states at 15 or under, new lows came 1–6 polishes after the previous one (counts 53, 32, 10, 10, 9, 3). 38 of the chains that ended at 15 or under stopped at exactly 6 polishes without a new low, which is the patience limit, so some were probably still descending.

**Calibration result, p0 (20:58Z):** Kissat `--sat` returned SAT in 5,630 s of wall time on the loaded M4, where it got about 30–50% of a core. The row it found is exactly the planted one (Hamming distance 0), and repair recounts the K243 with 0 red and 0 blue. So a complete solver finds an isolated row at this size in about 1.5 h of wall time, and a 4 h Kissat job is a real test of a rung-244 row. The in-process CaDiCaL timeouts are weak evidence by comparison: on del64 it was 6–17× slower. p200 is still running.

**Calibration result, p200 (22:05Z):** SAT in 9,683 s (2.7 h) of wall time on the same loaded M4. The row differs from the planted one in 2 positions, so this instance has more than one solution; repair recounts the K243 with 0 red and 0 blue. Both planted rows were found well inside the 4 h limit (1.6 h and 2.7 h), so 4 h is about 1.5× the slower case. SECS stays at 14,400: lowering it would risk losing real solutions that are a little harder than these, and the Kissat stage is not the bottleneck.

**finisher4 (from 21:00Z, `scratchpad finisher4.py 243 30 6 14400 8 1795608000 4 1 2`).** It is finisher3 with two changes:
- **One state per chain:** only each ladder chain's current lowest state gets jobs. A chain is identified by machine, slot, rung and try; a derived state counts as its own chain. A new low in the chain replaces the older state's queued jobs, and running jobs finish.
- **Narrower Kissat stage:** a Kissat job is queued only if it would leave at most 2 conflicts (CDLEFT 2).
- **Effect:** the queue went from 328 jobs to 76 WalkSAT and 40 Kissat jobs. Successive polishes of one chain are near-identical graphs, so the old queue mostly repeated the same test. finisher4 adopted the 6 running Kissat jobs and the 1 running WalkSAT job.

### M4 asleep / in DarkWake, 2026-11-26 20:07Z → 11-27 01:11Z (about 5 h at a fraction of capacity)

- **Trigger:** a storm cut the power at 20:07Z (battery 80%). An earlier cut, 14:59–15:02Z, was short enough that it didn't sleep. The M1 lost power at the same times but stayed awake: its display is on, and coreaudiod holds a no-sleep lock. Its battery setting is `sleep 1`, so it idle-slept a minute later. It was plugged back in at 20:53Z but never fully woke, and stayed in DarkWake: display off, `pmset -g systemstate` showed "CPU Network" only, with sleeps in between.
- **Asleep:** 74% of the 20Z hour, 55% of 22Z, 43% of 23Z. Three of the sleeps were forced "Dark Wake Thermal Emergency" (22:20Z, 22:40Z, 23:08Z).
- **While in DarkWake:**
  - Thermal pressure read 2 (heavy).
  - `kern.sched_recommended_cores` read 1055 or 3135, i.e. 6–8 of 16 cores.
  - Measured CPU use was 5.6 of 16 cores: each repair and Kissat process got about 0.2 of a core, and a fresh busy loop got 20%.
- **Before the trigger:** the power log (from 11-19) has no sleep events, and repair iterations per second are flat for 5 days. So the M4 was running normally before 20:07Z. An earlier note that it had "been at 6 cores for days" was wrong.
- **Fix (01:11Z):** `caffeinate -u -t 5`, a user-activity assertion, brought it to FullWake. Thermal pressure went to 0 and recommended cores to 16. Measured CPU use rose to 15.7 of 16 cores, 0% idle. On AC the sleep setting is 0, so it stays awake while plugged in.
- **Check if the M4 looks slow:** run `pmset -g systemstate` (Graphics should be listed), `sysctl -n kern.sched_recommended_cores` (should be 65535) and `notifyutil -g com.apple.system.thermalpressurelevel` (should be 0).
- **Effect on the measurements:**
  - The p0/p200 wall times (5,630 s and 9,683 s) include this sleep, so they overstate the time to solve.
  - Kissat's `--time` counts CPU seconds: the six adopted jobs had 109.5 CPU-min after 304 wall-min.
  - From 00:11Z finisher4 runs with SECS 7200, so new Kissat jobs get 2 CPU-h. Running jobs keep their 4 CPU-h limit.
- **Guard (from 01:15Z):** `scripts/powerwatch.sh`, started with nohup and logging to `results/powerwatch.log`. Every 2 s, if the M4 is on AC with the lid open and not in FullWake, it runs `caffeinate -u -t 5`, at most once per 30 s. On battery or with the lid closed it does nothing, so a long cut still sleeps and saves charge. It also logs every AC/battery change. Each condition and the `caffeinate -u` wake were checked by hand; the full DarkWake path has not yet been seen live.

### The nightly tmp cleaner deleted scratchpad files (2026-11-27 05:00Z)

- **What:** launchd `com.apple.tmp_cleaner` runs `/usr/libexec/tmp_cleaner` every day at 00:00 local. It deletes every regular file under /tmp whose atime, mtime and ctime are all more than 3 days old. The session scratchpad is under /private/tmp.
- **Lost:**
  - `slots.py`, the M4 ladder supervisor;
  - `zeros.py` and `waitnew.py`, the zero watcher;
  - `watch15.sh`, the hunt watcher, and its task output file.
  All were written on 11-22 and never re-read.
- **Effect:** the running supervisor and watch15 kept working from their open copies. `waitnew.py` shells out to `zeros.py` on every poll, so it exited with code 1 at 05:04Z. An alert from watch15 would have gone into its unlinked output file. No ladder or finisher output was lost: ladder logs and states are in this directory, and finisher4's `fin2/` files are all recent.
- **Missed zeros:** none. `zeros.py` at n ≥ 242 still lists only the three known K242s.
- **Restored at 05:08Z:**
  - `slots.py` and `zeros.py` from this directory's identical copies (`slots.py` md5 53b207cb, also identical on the M1);
  - `waitnew.py` and `watch15.sh` from the session transcript.
  Both watchers were restarted.
- **Guard:** `scripts/tmp-keepalive.sh` (nohup, log `results/tmp-keepalive.log`) runs `touch -a` on every regular file in the scratchpad and task directories every 6 h, so no file looks unused for 3 days. mtimes are kept. The M1 runs nothing from /tmp.

### Rung 244 at ~05:15Z on 11-27: seed yields, a null proxy, 11 new K243 seeds, and a rebalance

**Kissat stage:** 18 of 18 finished `kissat --sat` jobs hit their CPU limit (2 h for new jobs, 4 h for adopted ones), none SAT. Calibration found planted isolated rows in an estimated 0.5–0.8 CPU-h, so these rows are probably UNSAT.

**Rung 244 vs 243** (every try and polish end, `scratchpad rungs.py`):

| rung | machine | records | min | p10 | median |
|---|---|---|---|---|---|
| 243 | M4 | 2,086 | 2 | 10 | 32 |
| 243 | M1 | 712 | 8 | 15 | 34 |
| 244 | M4 | 924 | 13 | 19 | 51 |
| 244 | M1 | 508 | 12 | 18 | 43 |

- **Yield by seed at 244** (`scratchpad seedyield.py`, `seedage.py`, `tryend.py`):
  - **n243:** about 354 core-h. Lowest state 12, and 70 records at 15 or below.
  - **n243-b and n243-c:** about 30 and 36 core-h, with 0 records at 15 or below.
  - **At equal age** (each seed's first ~24 core-h on the M4) the gap is within noise. n243 has 3 records at ≤15 and 16 at ≤20; n243-b has 0 and 24.
  - **Fresh-try ends on the M4:**

    | seed | tries | p10 | share ≤ 60 |
    |---|---|---|---|
    | n243-b | 33 | 59 | 12% |
    | n243 | 357 | 78 | 6.4% |
    | n243-c | 86 | 93 | 2.3% |

    n243-b's 14 M1 tries are poor (p10 105).
  - **No seed stands out the way n242-b did at 243.** There, n242-b had p10 56 against 72–81 for the others, and 11 of 311 tries ended ≤30 against 0 of 356.
- **The extendability proxy is null as a seed screen.** The proxy is `repair --extend 1000 --iters 1`, scored by the K8s through the new vertex (`scratchpad proxy/`, 3 RNG seeds each):

  | seed | proxy | its ladder yield |
  |---|---|---|
  | n241 | 168–201 | good at 242 (all 3 zeros) |
  | n241-b | 191–207 | poor at 242 |
  | n242 | 155–179 | poor at 243 |
  | n242-c | 179–197 | middling at 243 |
  | n242-b | 205–226 | best at 243 |
  | n242-s | 370–462 | none |
  | n243 | 231–236 | |
  | n243-b | 30–61 | |
  | n243-c | 155–251 | |

  The three unsoftened 242 seeds rank in reverse order of yield. On a G − v seed the proxy is trivially low, because v's old row nearly fits. Don't use it to pick seeds.
- **11 new K243 seeds, `ladder-seeds/n243-d` to `n243-n`** (three counters 0/0 each). Each is G − v for a rung-244 state whose conflicts all pass through v: the chain's lowest state with full coverage. The source map is in `ladder-seeds/n243-d-to-n.map.txt`. They are 500–1,800 bits from n243 (the del-242/243 ones). The others are further away, partly from vertex relabelling.
- **Seed rotation (`rotate.py`):** each new seed gets exactly one ladder chain, then the slot returns to n243. The rotator writes only the rotation slots' `seed` field (atomic rename) and keeps its progress in `rotate-m{4,1}.state.json`. A simulation on copies of the spec and log gave one chain per seed, then fallback and exit, with other slots unchanged.
  - **M4:** A1, B1 and J3 take d, i, j, k, l, m.
  - **M1:** F1, F2, I1 and I2 take e, f, g, h, n.
  - The young chains on weak seeds were cut to start sooner: A1-11 and B1-8 (n243-c), and on the M1 F2-14, I1-1 and I2-1. That cost under 2 core-h.
  - **Compare each seed** on its try-end p10 and its polish lows. At 243 the winning seed showed itself within about 30 tries.
- **Rebalance:**
  - **M1:** two new slots, I1 and I2. Its hunt share had finished and it had 1.5 of 8 cores idle; it now runs 8 ladders.
  - **finisher4:** restarted with MAXJOBS 6 → 4 (`finisher4.py 243 30 4 7200 8 1795608000 4 1 2`). It adopted all 6 running Kissat jobs and 1 WalkSAT job.
  - **Hunt:** `hunt-lanes.txt` 1 → 3 (backup `.bak-20261127`). The refine queue and the w3sub lane already counted as 2, so this adds one lane on `g288big`, which started at 05:21Z (4,081 unclaimed batches, order-288 symmetric sub-families).
  - **Why:** the M4 ran about 21 jobs on 16 cores, and the hunt (nice 15–20) got leftovers. A 282 witness is most likely a rigid island that only the exact screen finds, while the ladder's cost grows ×5–6.5 per rung.

## Rung 244 at ~13:20Z on 11-27: n243-i gives a 9, five slots moved to the new seeds

The first chain on each rotated seed (one chain per seed, so small samples) already separates them. Records at rung 244:

| seed | core-h | min | records ≤15 | ≤20 per 100 core-h |
|---|---|---|---|---|
| n243 (M4) | 238 | 13 | 40 | 64 |
| n243 (M1) | 194 | 12 | 41 | 55 |
| n243-b (M4) | 39 | 10 | 8 | 89 |
| **n243-i** (M4, B1-9) | 8 | **9** | 22 | 317 |
| n243-d (M4, A1-12) | 6 | 14 | 13 | 280 |
| n243-j (M4, J3-19) | 7 | 13 | 11 | 193 |
| n243-f (M1) | 6 | 17 | 0 | 160 |
| n243-g (M1) | 4 | 116 | 0 | 0 |

- **The 9 is the best rung-244 state so far** (previous best 12): `ladder/B1-9/try-n244-10.polish21.txt`, 0 red + 9 blue, all 9 conflicts through vertex 243. finisher4 runs the exact Kissat rebuild of row 243 on it (cd job from 12:40Z, 7200 CPU s at ~0.7 core, so it ends ~15:30Z).
- **Moved at 13:22Z** (each takes effect at the slot's next chain): M4 D3, E3 → n243-i and E1 → n243-d; M1 G2, H2 → n243-i. Rotation slots are not touched while the rotators run, because a rotator resets any slot that starts a chain on a non-fallback seed. n243 stays on A1, A2, D2, J3 and the M1's F/G1/H1/I slots as the control.
- Backups: `slots-m4.json.bak-20261127c` (here and in the scratchpad), `~/ramsey-sat/results/repair/slots-m1.json.bak-20261127c` on the M1.

## Rung 244 at ~16:30Z on 11-28: n243-i's 9 was mostly luck; 0 of 70 Kissat, 0 of 360 WalkSAT

- **The 9-state's exact rebuild of vertex 243 timed out** at 7,234 CPU s (11-27 14:41Z). The planted-row calibration solved in roughly 2,000–3,500 CPU s, so this is real evidence that this K243 has no extension.
- **finisher4 since its 11-27 restart:** 70 Kissat (cd) jobs and 360 WalkSAT (ws) jobs, all timeouts. With the 18 before, that's 0 of 88 Kissat jobs.
- **More chains on n243-i pulled its yield back to the pack.** States ≤20 per 100 core-h: n243-i 81 on the M4 (59 core-h) and 93 on the M1 (49 core-h), against n243 at 75 and 73. The best is still 9 (B1-9). n243 also makes 10s: A1-16 reached 10 at 06:18Z on 11-28, D2-24 reached 11. So n243-i is at most slightly better than n243. The five slots moved to n243-i and n243-d stay there, since either seed is about as good as n243.
- **Second look at two small-sample seeds** (16:30Z): M4 J3 → n243-m (251 per 100 core-h over 52 core-h, min 15) and M1 F1 → n243-e (295 over 34 core-h, min 12). Both rotators have exited, so rotation slots can now be edited. Backups `slots-m4.json.bak-20261128a` and the M1's `slots-m1.json.bak-20261128a`.
- **Load:** M4 0% idle in `top`. `busy2.sh` reads low (11.6) when short-lived jobs exit inside its 20 s window, so use `top` idle or longer windows. The M1 is 0% idle too. Disk free: M4 13 GB, M1 16 GB.

### M1 paused for two hours (2026-11-28 17:16:52Z → ~19:17Z, at the owner's request)

- **What was frozen:** every M1 search process got SIGSTOP: the supervisor `slots.py` (50905), 8 `repair_ladder.py` drivers and 8 `repair` tries. Nothing was killed, and state stays in memory.
- **Resume:** a nohup timer on the M1 (`~/ramsey-sat/results/repair/resume-20261128.sh`, pid 55045) sends SIGCONT after 7,200 s, to repair, then the ladders, then the supervisor. The PIDs are in `pause-pids.sh`, and the log is `pause-20261128.log`. A backup check runs from the M4 at about 19:17Z and resumes anything still stopped.
- **Cost:** `repair --secs` budgets are wall-clock, so the 8 tries in progress (`--secs 1800`, 4–26 min in) end soon after resuming and keep their best so far. The drivers and the supervisor have no timeouts, so nothing restarts.
- **Unaffected:** the M4's finisher and watchers keep polling the M1's logs over ssh (light reads only).

**Resumed 2026-11-28 19:16:52Z** (M1 timer). By 19:18Z the supervisor and 7 ladder drivers were running (state S), and G1-21 had ended, so the supervisor started G1-22 at 19:17:52Z. The 8 repair tries frozen mid-run hit their wall-clock `--secs` limit at once, and 8 fresh tries took their place. Load 10.2 and rising. The M4 backup check found nothing still stopped.

## Risk chains (Cremer §3.2), built 2026-11-28

**What the paper fixes:** a risk chain "uses up to three flips", "may temporarily create up to two extra conflicts", and is committed only if the final conflict set is exactly the original one and the target edge's breaking cost has strictly dropped. It does not say how the flips are chosen, and the repo has no search code (re-read 2026-11-28).

**Our choice** (`risk_chain` in `src/bin/repair.rs`):
- The first flip is an edge of one of the cliques the target's flip would create.
- Every later flip is an edge of a temporary conflict.
- No flip may break an original conflict: every conflict through the flipped edge must be temporary. So once no temporary conflict is left, both conflict sets are exactly the original ones.
- The search is depth-first, with a budget of capped `created()` counts.

**Options:**
- `--risk-every R`: risk-chain preparation inside the search (ejection first, then this, then `--prep-every`).
- `--risk-flips 3 --risk-extra 2 --risk-first 64 --risk-budget 4000`.
- Diagnostics: `--risk-scan N` (every conflict edge as the target, on a fresh copy) and `--risk-deep S` (see below).

**Tests** (RED first: the build failed for lack of the functions):
- `risk_chain_keeps_both_conflict_sets_and_strictly_lowers_the_target_cost_or_changes_nothing`: brute-force conflict sets, a direct count of the target's cost, and a memo truth check. 67 kept (13 of them multi-flip), 93 refused.
- `risk_preparation_keeps_both_conflict_sets_and_reports_the_true_delta`.
- `search_with_risk_chains_reaches_zero_and_keeps_the_memo_true`.
- Full repair suite: 30/30 pass.
- `prepare` was refactored into `sample_conflict_edges` / `cheapest` / `would_be_edges` with the same RNG use. Production and new binaries give identical end lines on s10-J1-14 (seed 7, 20,000 iterations, prep 10, eject 25: flips 69, kicks 4, preps 29, ejects 1).
- Built in `target-riskchain/`. The ladders' `target/release/repair` is untouched.

**Benchmark states** (`risk-ab/states/`, the best state of each distinct rung-244 lineage on the M4):
s09-B1-9, s10-A1-16, s10-J1-14, s11-D2-24, s12-A2-25, s13-J3-19, s13-D2-13, s13-J1-19.

**First measurement: our states are far more rigid than Cremer's.**
- In s09-B1-9 the cheapest of the 79 conflict edges creates **239** K8s when flipped; the rest range up to 705. Cremer's R(6,8) breaking costs were 7–100.
- `--risk-scan` on s09: lowest cost each target reached, as best target / median fraction of the starting cost.

| chains allowed | best target | median | secs |
|---|---|---|---|
| default (first 64, budget 4000), ≤8 chains | 239 → 225 | – | 2.8 |
| 1 flip (= free flips only), all first flips, budget 20k, ≤400 chains | 239 → 165 | 0.70 | 22 |
| ≤2 flips, extra 2 | 239 → 99 | 0.53 | 34 |
| ≤3 flips, extra 2 | 239 → 99 | 0.51 | 37 |
| ≤4 flips, extra 2, budget 50k | → 60 | 0.51 | 43 |
| ≤3 flips, extra 4, budget 50k | → 62 | 0.44 | 59 |
| ≤4 flips, extra 4, budget 50k | → 54 | 0.39 | 103 |

**Reading:**
- Risky chains clearly beat free flips (99 vs 165).
- No target reaches 0, which is what an immediate 9 → 8 would need.
- The search accepts an uphill move with probability exp(−δ/T), T ≤ 2.75, so a target costing 50 is still never taken.

### `--risk-deep`: first rung-244 descent below 9 (2026-11-28 ~19:40Z)

**Mode:** `--risk-deep S --risk-targets T --risk-drift D [--risk-scan N]`.
- Optionally, first scan every conflict edge with up to N chains, each on its own copy, and rank targets by cost minus conflicts removed.
- Then, for T targets, S seconds each: risk chains on the target until none is found, then D free random flips (drift), repeated.
- At cost 0 it flips the target, asserts that no conflict is created, recounts from scratch and writes `--out.T`. It also writes the lowest-cost copy (conflicts unchanged) as `--out.T.low`.

**From s09-B1-9** (9 conflicts; 4 cheapest targets, 150 s each, 4 flips, 4 extra, all first flips, budget 50k):

| drift | target (start cost) → lowest | result |
|---|---|---|
| 30 | 15–158 (239) → **0** in 126 s (8,235 chains, 154k drift flips) | **8** |
| 30 | 142–237 (291) → 46 | – |
| 30 | 142–243 (293) → **0** in 122 s | **8** |
| 30 | 15–83 (344) → **0** in 52 s | **8** |
| 5 | 239 → 3, 291 → 106, 293 → 76, 344 → 2 | none in 150 s |

- **Drift matters:** with only 5 free flips between chain rounds, the chains stall a few short of 0.
- **Verified:** all three 8-states read 0 red + 8 blue on every counter (`repair-20261126bits --iters 1`, `clique_census` "mono 8-cliques: 8", `repair_seed.py --check`).
- **Saved** as `risk-ab/st244-8-riskdeep-{a,b,c}.txt`.
- **Caveat:** every descent removed the one conflict outside the core (15 83 142 158 215 220 237 243). The 8 left are the locked core: all contain {44, 79, 136, 242, 243}, and 243 is the rung's copy of 136. That is the same shape as the rung-243 trap above. Next: deep runs on the core itself (`core8-*.jsonl`).

**More single descents** (`--risk-deep 120 --risk-scan 600 --risk-drift 10`, targets ranked by scanned cost minus conflicts removed):
- s10-A1-16 → **9** (97–110: 608 → 0 in 34 s).
- s11-D2-24 → **10** twice (19–196: 899 → 0 in 7 s; 97–139: 460 → 0 in 109 s).
- The ranked targets that missed stalled at cost 1–6 for a single conflict removed.

### `--risk-descend`: chained deep descents (2026-11-28 ~20:00Z)

- **Functions:** `rank_targets` (keeps the scanned copies of only the best T), `deep_target` (chains, then drift, repeated until the target costs less than it removes) and `deep_descent` (the first ranked target that descends is flipped; its input is untouched).
- **Mode:** `--risk-descend TOTAL` repeats `deep_descent` from each new state. Every step is recounted from scratch and written to `--out`.
- **Test:** `deep_descent_returns_a_recounted_state_with_fewer_conflicts_or_none_and_leaves_its_input` (brute force plus memo truth; 16 descents, 3 none). Suite 31/31 on both machines.
- **M1 build:** `~/ramsey-sat/repair-crate4` (the M4's `target-cpu=native` build is not portable), source md5 aab2e1e9.
- **Runs, 3,600 s each:** risk 4/4, all first flips, budget 50k, scan 600, deep 120 s × 4 targets, drift 30.
  - M4 `risk-ab/desc/`: s10-A1-16, s11-D2-24, s12-A2-25, s13-D2-13.
  - M1 `~/ramsey-sat/results/repair/risk-desc/`: F1-12 (11), I2-6 (11), G2-12 (12), F1-13 (12).

**M4 chained descents, results:** each run ended early, once no ranked target descended in 4 × 120 s.

| state | from → to | steps | where it stopped |
|---|---|---|---|
| s13-D2-13 | 13 → **10** (0 red, 10 blue) | 3 (97–136, 219–233, 220–241) | only core conflicts left, cheapest break 1,261 (→ 304–730 after deep chains) |
| s11-D2-24 | 11 → **10** (8 red, 2 blue) | 1 (19–196) | best targets end at cost 1–5 for 1–3 removed |
| s10-A1-16 | 10 → 10 | 0 | 215–226 and 97–110 stuck at cost **1** for 1 removed (the drift-10 run above got 97–110 to 0) |
| s12-A2-25 | 12 → 12 | 0 | best end 16–33 |

**Reading:** deep descent is stochastic (the same target reached 0 in one run and 1 in another). It works through the soft conflicts and stops at the blue core.

### The core breaks: 8 → 4 (2026-11-28 ~20:15Z)

`--risk-deep 300 --risk-targets 6 --risk-scan 600 --risk-drift {30,100,30}` on the three 8-states (`core8-{a,b,c}.jsonl`).
- **Targets:** the ranking put the edges at vertex 6 first. 6–79 and 6–44 each lie in 4 of the 8 core conflicts. Starting costs were 1,373–2,206.
- **Results:**
  - core8-a, 6–79: 1,801 → **0** in 102 s.
  - core8-b, 6–79: 2,206 → **0** in 199 s.
  - core8-c, 6–79: low 1, ended at 21; 6–44: low 10.
  - core8-a, 6–44: 1,373 → **0** in 271 s (about 15k chains, 290k drift flips).
  - Each flip removes 4 conflicts and creates none.
- **Verified:** all three are 0 red + 4 blue on every counter (`repair-20261126bits`, `clique_census` "mono 8-cliques: 4", `repair_seed.py --check`). The 4 left are the core conflicts without vertex 6, all containing {44, 79, 136, 223, 242, 243}:
  - 15 44 79 136 196 223 242 243
  - 15 44 79 136 223 230 242 243
  - 44 79 136 196 223 235 242 243
  - 44 79 136 223 230 235 242 243
- **Saved** as `risk-ab/st244-4-riskdeep-{a,b,c}.txt`.
- **This overturns the rung-243 lesson "the core is a dead end"** (free-flip preparation, 178 → 144). Risk chains plus heavy drift lower even a 2,000-cost core edge to 0.
- **Next:** chained descents on the three 4-states (`desc/c4-*.jsonl`: 300 s per target, 6 targets, 4 retries, up to 7,200 s).

**M1 chained descents** (`~/ramsey-sat/results/repair/risk-desc/`, 4 × 120 s targets, drift 30, no retries):

| state | from → to | steps |
|---|---|---|
| G2-12 try 5 | 12 → **8** (8 red, 0 blue) | 4 (26–31, 31–72, 76–229, 71–243) |
| I2-6 try 1 | 11 → **9** (5 red, 4 blue) | 2 |
| F1-12 try 6 | 11 → 10 (0 red, 10 blue) | 1 |
| F1-13 try 2 | 12 → 12 | 0 |

- **Restarted ~20:20Z** from the reached states (`*.step.txt` → `*.cur2.txt`, `*.r2.jsonl`): 6 targets × 200 s, up to 7,200 s.
- `repair-risk5` (with `--risk-retries`) is rebuilt on the M1, source md5 79d65f44.

### deepfin: automatic deep descent of ladder lows (2026-11-28 20:24Z)

**What it does** (`scratchpad deepfin.py N THRESH M4JOBS M1JOBS DESC_SECS SINCE`; copy in `risk-ab/deepfin.py`):
- Reads both machines' ladder logs.
- Gives each ladder chain's new low (1..THRESH conflicts at rung N) one `repair-risk5 --risk-descend` job on the machine that holds it: 4 retries, 6 targets × 200 s, scan 600, drift 30, risk 4/4.
- Queue: fewest conflicts first. On a verified 0 (three counters) it prints ZERO and exits.
- State is in `risk-ab/deepfin/state.json`. M1 jobs run in `~/ramsey-sat/results/repair/deepfin/`.

**Started** with `244 14 2 2 3600 (now − 48 h)`, 17 states queued. Chains already descended by hand were pre-seeded at their lows (B1-9, A1-16, D2-24, A2-25, D2-13; M1 F1-12, I2-6, G2-12, F1-13).

**Launch bug fixed before the restart:**
- `sh -c "cd D && nohup … > f & echo $!"` backgrounds the whole `cd && nohup` subshell. That subshell holds the caller's stdout pipe, so the launch blocked until the job ended.
- M4 now uses `Popen(start_new_session=True)`, and M1 uses `;` instead of `&&`.
- M4 jobs are reaped through `Popen.poll()`, since a zombie still answers `kill -0`.

### Retried soft-state descents: 10 → **3** (2026-11-28 ~21:20Z)

Runs from the reached states (`risk-ab/desc/r-*.jsonl`) used 6 retries, 4 targets × 120 s, drift **10**, scan 600 and risk 4/4:

| state | from → to | steps | secs |
|---|---|---|---|
| s10 A1-16 | 10 → **3** (0 red, 3 blue) | 6 (97–110, 166–235, 122–196, 109–116, 11–76, 142–231) | 3,890 |
| s11 D2-24 (from step 1) | 10 → 7 (6 red, 1 blue) | 3 | ~3,600 |
| s12 A2-25 | 12 → 12 | 0 | 3,602 |

**The 3-state** (`risk-ab/st244-3-riskdeep-a.txt`, md5 187b3802) was checked with all three counters: repair-20261126bits 3, clique_census mono 8 = 3, repair_seed 0 red / 3 blue. Its three blue K8s are:
- 6 15 79 136 196 220 241 242
- 15 79 136 196 220 223 241 242
- 50 122 136 138 196 223 227 235

They share 136 and 196, plus the blue-core vertices 15, 79 and 223.

**The 4-states stall.** After 2 failed passes each (~3,700 s), the best targets still cost 1,000–5,000 against through ≤ 2. c4-a and c4-b were killed at 21:20Z; c4-c runs on.

**Now running from the 3-state:**
- M4 `risk-ab/desc3/d3-a` (drift 10, 4 × 120 s, seed 41) and `d3-b` (drift 30, 6 × 300 s, seed 42);
- M1 `risk-desc/m1-d3-c` (drift 10, seed 43).

All three have 6 retries and up to 7,200 s.

**deepfin, same hour:**
- J1-14 polish14: 10 → 5 (0 red) in 718 s.
- A1-18 polish7: 12 → 10.
- M1 H2-19: 13 → 11.
- M1 F1-14: 13 → 10.

### `--risk-hops`: deep descent with hops up (built 2026-11-28 ~22:40Z, source md5 2e5c3068)

**Why.** All 6 passes of each run from the 3-state failed (M4 d3-a, M1 m1-d3-c, 3,100 s each). Every ranked target is an edge of the third K8 (50 122 136 138 196 223 227 235), with through 1. The best one, 122–196, reaches cost 5–16 against the 0 a descent needs. The K8s through 15–79–136–196–241–242 have through 2 and cost much more.

**What it does.**
- When `--risk-retries` passes fail in a row, the run takes the best target of those passes from its lowest-cost copy and flips it anyway. That raises the count by `low − through`.
- The flipped edge stays out of the targets for `--risk-tabu` descents, so the next pass cannot simply undo it.
- A hop that would leave the count more than `--risk-hop-max` above the best returns to the best state instead.
- `--risk-hops` caps hops plus returns. `--out` now holds the best state.
- This follows Cremer's R(8,10) end-game, where the count briefly went from 1 up to 73 before repair reached 0.

**Code.**
- `deep_descent` now takes a tabu list. When nothing descends it returns `Err(Some(Hop { delta, target, red }))`.
- The descend loop moved into `descend_run`.
- Tests:
  - `deep_descent_never_targets_a_tabu_edge_and_a_failed_pass_reports_a_true_hop` (with every edge tabu there is neither a descent nor a hop; the hop's copy has the same conflict sets, and its flip changes the count by exactly delta);
  - `descend_run_returns_its_recounted_best_never_above_its_start_and_hops_only_when_asked`.
- A mutation that ignores the tabu list fails the first test.
- Suite: 33 passed and 1 ignored, on both machines.
- Binaries: M4 `risk-ab/repair-risk6`, M1 `risk-desc/repair-risk6`. Source backup: `repair.rs.bak-20261128-prehop`.

**Runs:**
- M4 `risk-ab/desc3/h3-a`: 3-state, 4 × 120 s, drift 10, hop-max 8, tabu 4, 40 hops, 14,400 s.
- M1 `risk-desc/m1-h3-c`: 3-state, 6 × 200 s, drift 30, hop-max 10.
- M1 `m1-hG2-12`: the all-red 8-state.

**Row rebuilds of the 3-state** (`risk-ab/fin3s/`):
- Vertices 136 and 196 lie in all three K8s, so deleting either leaves a K8-free K243.
- WalkSAT failed on both: best 3 for vertex 136, ~210 for vertex 196.
- Kissat `--sat` has up to 14,400 s on each one-row CNF (6.06M and 6.30M K7 clauses).

### Structure of the rung-244 states: a soft core and rigid twins (2026-11-28 ~23:00Z)

**Measured** with scratchpad `twins.py` / `twinconf.py` (copies in `scratch-backup-20261128/`) and `repair --softness --softness-edges F`, a new option that writes every edge as `u v colour created`.

- **Near-twins.**
  - The ladder seeds have 20–26 vertex pairs whose rows differ in only 15–30 of ~242 positions. The median pair differs in ~120.
  - These are the ladder's inserted copies, e.g. 243 ↔ 43, 241 ↔ 193, 240 ↔ 7, 233 ↔ 187.
  - The algebraic and Cremer seeds `c202…c281` have none: their minimum distance is 98–140.
  - The twins survive millions of drift flips. In the A1-16 state before and after its 10 → 3 descent they sit at the same distances (21, 23, 24, …).
- **A core cluster.**
  - About 10–14 vertices each have ≥ 3 others within distance 90, e.g. {3, 15, 44, 57, 79, 136, 156, 201, 212, 223, 230, 242}.
  - It is present from n235 on and persists through every rung, with labels shifted by the vertex deletions.
- **Where the conflicts sit** (19 rung-244 states with 3–14 conflicts, including the 3- and 4-states):
  - Core vertices are 4.6% of the vertices but hold **44%** of conflict-vertex slots, about 10× the base rate.
  - Twin vertices are 19% of the vertices and hold 33%, 1.7×.
  - The A1-18 chain is the exception: its conflicts are on twins (45%) and hardly on the core.
- **Softness by group** (n243 seed / 3-state):

  | rows | free flips per row | median flip cost |
  |---|---|---|
  | core | 29 / 21 | 12 / 14 |
  | twin | 2.8 / 2.1 | ~950 |
  | other | 3.8 / 3.0 | ~1,700 |

  - Twin-separating flips (an edge where both twins agree) are free 0.5–0.6% of the time, against 1.5–2.0% for all edges.
  - The edges joining twin pairs cost 1,000–50,000 to flip.
- **Reading.**
  - The leftover K8s live in a soft cluster of mutually similar vertices, where conflicts are cheap both to remove and to create.
  - The twins form a rigid scaffold that nothing has loosened.
  - Paley(281) has neither feature (every pair is ~140 apart).
  - Open question: do rigid twins cap the ladder? A twin-repelling drift (free flips chosen to separate close pairs) is a cheap test on n243: measure softness and the best one-row extension count before and after.

**Scratchpad loss.** The conflict lister's source (`scratchpad/listk/src`, `Cargo.toml`) was deleted by the macOS tmp cleaner at 00:00 on 11-27, before the keepalive started. Only the binary survives. It is now copied, with the finisher and deepfin scripts and the WalkSAT binary, to `scratch-backup-20261128/`.

### The ladder's own 2-state at 244 (found 23:2xZ by the A1-18 chain)

- `ladder/A1-18/try-n244-10.polish20.txt` came out of the normal polish chain with 3 red conflicts. Its exact sweep (`.sweep.txt`) took it to **2**.
- Copied to `risk-ab/st244-2-ladder-A1-18.txt` (md5 2dce3482).
- Three counters: repair-20261126bits 2, clique_census mono 8 = 2, repair_seed 2 red / 0 blue.
- The two red K8s are **vertex-disjoint**:
  - 7 71 168 187 201 209 228 229
  - 39 58 103 109 143 220 234 241
- Twin members 187, 209, 228, 229, 220 and 241 are all involved.
- **Being worked by:**
  - deepfin and finisher4, which queued it automatically. finisher4's one-row rebuilds can leave only 1 of 2, since no vertex is in both K8s.
  - a spray (64 × 10 s), then a hop run (M4 `desc3/h2`);
  - 128-vertex windows (`win3/w2-128`, 12 tries);
  - an M1 hop run (`risk-desc/m1-h2`, drift 10).

### Evening null results on the 3-state and 4-states

- **Finisher spray:** 64 × 10 s on the 3-state and 32 × 10 s on each 4-state, odd seeds ladder prep/eject and even seeds plus risk chains every 8. All 160 runs ended where they started (3 or 4).
- **Spray on low-breaking-cost copies:** 39 runs on copies from `--risk-deep 300`, where the target 122–196 costs 5. All ended at 3.
- **128-vertex windows on the 3-state:** 10 of 10 UNSAT (8,128 free edges, 4.1–4.6M lazy clauses, 150–220 s each). 176-vertex windows are running (`win3/w176`).
- **Kissat on the 3-state's row CNFs** (vertices 136 and 196): running, up to 14,400 s each.
- **Hops:**
  - M1 `m1-h3-c` went 3 → 10 (hop 50–235, +7) and descended back to 3 by a new route: a lateral move to a new 3-state.
  - M4 `h3-a` hopped 122–196 (+4).
  - M4 `h7` hopped 161–233 (+3), then made a zero-cost hop.

### G-space (two-graph doubling, research 07): first tests (2026-11-29 ~00:30Z, `gspace/`)

- **Family.** From an N-vertex graph A, `gspace/double.py` builds D = (A Ā; Ā A) on 2N vertices. The (v,0)(v,1) edges lie in no K8.
- **Calibration.** D(Paley(109)+∞) on 220 vertices has **0 mono K8** by all three counters. This is Mathon-type doubling without the 3 extra vertices.
- **Exact one-vertex extension in G-space** (`gspace/gext.py`).
  - A new A-vertex z with row r adds (z,0) and (z,1), and their D-rows are r and ¬r.
  - The CNF has N variables and one clause per mono K7 of D: red Q gives OR(¬x for x on side 0, x for x on side 1); blue gives the reverse.
  - From Paley(109)+∞ that is 110 variables and 863,280 clauses.
  - Kissat `--sat`: **UNKNOWN after 3,600 s**.
- **The `fin3/sls` bug.** fin3's WalkSAT keeps **one sign per clause** (fine for one-row CNFs, where clauses are all positive or all negative). On this mixed CNF it reported a false SAT. `gspace/sls2.c` keeps a sign per literal.
- **Corrected WalkSAT:** best row 5,225 violated clauses after 120 s. Its D(222) has exactly **10,450 = 2 × 5,225** mono K8s, so the CNF is exact.
- **Reading.** Like Paley(281) at 282, the Paley(109) two-graph is rigid: its best one-point extension leaves ~10⁴ K8s. A G-space ladder therefore needs G-space *repair* from ~10⁴, comparable to the plain ladder's copy starts of ~10⁵. Exact extension alone won't do.
- **What G-space repair needs:** linked flips, where one A-flip toggles 4 D-edges. No K8 contains two of those 4 edges, so a linked flip's delta is the sum of the 4 single-edge deltas.
- **Open question:** a G-space ladder to N = 122 would equal the current 244 rung, and N = 141 is the target.

### **1 conflict at 244** (2026-11-29 00:54Z, M1 hop run from the 2-state)

- **Run:** `risk-desc/m1-h2` = `repair-risk6 st244-2-ladder-A1-18.txt --risk-descend 14400 --risk-retries 1 --risk-hops 40 --risk-hop-max 8 --risk-tabu 4 --risk-deep 120 --risk-targets 4 --risk-drift 10`, seed 82.
- **Path:** 2 → (hops and descents, 18 steps) → **1**. The last steps were 29–79 (cost 1, through 2), 79–94, 138–241 (through 2), then 188–242 (cost 0).
- **State:** `risk-ab/st244-1-m1h2.txt`, md5 a60777a1.
- **Three counters:** repair-20261126bits 1, clique_census mono 8 = 1, repair_seed 1 red / 0 blue.
- **Its one red K8 is 7 71 168 187 201 209 228 229,** one of the 2-state's two original conflicts; the other was resolved.
- **Eight new K8-free K243s:** deleting any vertex of that K8 gives one (`one/s1.del{v}.txt`, 0 K8 each).
- **Finishers started 00:57Z:**
  - M4 `one/`: an exact row sweep (`--window-sweep 1`, 120 s per row), 128-vertex windows (20 tries), a hop run (h1, seed 93), and a spray (96 × 10 s);
  - M4 `one/`: WalkSAT one-row rebuilds for all 8 vertices (`rows.sh`), with Kissat to follow for the best;
  - M1: `m1-h2` keeps going, plus `m1-h1b` (drift 30, 6 × 200 s).
- **Freed for this:** the 3-state and 7-state hop runs, 176-vertex windows, and the two 3-state Kissat row jobs (both timed out at ~12,460 s).

## **K244: the first K8-free 2-colouring of K244** (found 2026-11-29 01:29Z on the M1, verified 15:13Z)

**The file:** `ladder-seeds/n244.txt`, md5 **a17edacb999b3309c7eb537a28e82e8a**, also on the M1. The original is `risk-ab/zero244-m1h1b.txt` (M1 `risk-desc/m1-h1b.best.txt`).

**Three counters** (M4, after copying):
- `bin/repair-20261126bits`: recount 0 red, 0 blue;
- `target/release/clique_census`: mono 8-cliques 0;
- `scripts/repair_seed.py --check`: 0 red K8, 0 blue K8.
The conflict lister also lists 0.

**Sanity:**
- 244 vertices, 29,646 bits;
- 14,748 red and 14,898 blue edges;
- red degrees 70–175, median 121;
- it differs from its parent 1-state in 609 edges.

**How it was found:**
- **The ladder (A1-18 chain):** n243 → 244 try 10 → polish 20 (3 red) → exact sweep → **2** (`st244-2-ladder-A1-18.txt`).
- **M1 hop run m1-h2** (`--risk-hops`, drift 10): 2 → 1 (`st244-1-m1h2.txt`).
- **M1 hop run m1-h1b** from the 1-state: `repair-risk6 st244-1-m1h2.txt 8 8 --risk-descend 14400 --risk-retries 1 --risk-hops 60 --risk-hop-max 10 --risk-tabu 4 --risk-deep 200 --risk-targets 6 --risk-scan 600 --risk-drift 30 --risk-flips 4 --risk-extra 4 --risk-first 100000 --risk-budget 50000 --seed 94`.
  - Its first pass failed. The run returned to the best state (1 reset) and started a second pass.
  - In that second pass, target 168–201 started at cost 240 against a through of 1. Risk chains plus drift brought it to **0** after 116.8 s (2,529 chains, 180,120 drift flips), and it was flipped.
- The M4's own 1-state finishers were all null on this state: 20 of 20 128-windows UNSAT, 96 of 96 sprays at 1, and the WalkSAT row rebuilds' best was vertex 201 at 1 violated clause.
- The M1 slept at 1% battery shortly after the find. Its monitor stopped charging it when the display slept. It woke on wall power at 15:11Z with every process intact.

**What did it:** `--risk-hops` and deep risk chains with drift 30 (built 2026-11-28). The descent chain 10 → 3, the ladder's 2, then 2 → 1 → 0 all came from deep descent. The ladder's normal polish stops at 9–20.

**Rung 245 (from 15:14Z):**
- M4 slots A2, B1, D2, D3, J1, J2 and J3 moved to n244 (seed bases 9000–9600), now A2-32 … J3-29.
- M1 slots F2, G1, G2, H1 and I1 moved too (9700–10100).
- A1, E1 and E3 and the M1's F1, H2 and I2 stay at 244, for sibling K244s.
- The current 244 chains on the moved slots were stopped.
- Backups: `slots-m4.json.bak-20261129` (here and in the scratchpad); M1 `slots-m1.json.bak-20261129`.

**deepfin:**
- 244 restarted with 1+1 jobs.
- New `deepfin245.py` (state `risk-ab/deepfin245/`) for rung 245, THRESH 20, 2+1 jobs.
- Both now run `repair-risk6` with hops (`--risk-retries 1 --risk-hops 40 --risk-hop-max 10 --risk-tabu 4`).
- finisher4 already takes rung ≥ 243.

**Still on the 1-state, for a sibling K244:** M4 Kissat on vertex 201's row (28,800 s), WalkSAT 6 × 900 s on it, and hop run `one/h1b` (hop-max 60); M1 `m1-h2`.

**G-space circulant screen (`gspace/circ_cegar.py`), status:**
- The calibration on Z_37+∞ at k = 6 passes: it finds Paley(37) in 40 iterations, ~5 s, confirmed by three counters.
- The k = 8 calibration on Z_109+∞ did **not finish in 14.8 h** (stopped at 15:16Z for rung 245). Its CNF had grown to 55 MB.
  - Most likely bottleneck: the Python clique finder on 220-vertex candidates. The scratch lister can't serve here: it prints nothing on very dense colourings, and its source is lost.
  - Before the 141-point screen it needs a Rust finder (or perm-sat-up with sign-flipped orbit literals).
- `cal109.sol.txt` from the first run was false: the lister returned nothing for A = complete, so it looked like a solution. Renamed to `.FALSE-from-buggy-lister-run`. The loop now accepts a candidate only on a clique_census count of 0.

## **K245** via the Mathon ∞ pair (found 2026-11-29 21:17Z on the M4)

**The file:** `ladder-seeds/n245.txt`, md5 **39fd5563bfb1098c60a82ab346e51d35**, also on the M1. The original is
`gspace/inf/dd245a.best.txt` (copy `risk-ab/zero245-inf-dd245a.txt`).

**Four counters, all 0:**
- `bin/repair-20261126bits`: recount 0 red, 0 blue;
- `target/release/clique_census`: mono 8-cliques 0;
- `scripts/repair_seed.py --check`: 0 red K8, 0 blue K8;
- `gspace/inf/lk` (new C lister, below): 0.

It has 245 vertices and 29,890 bits (14,879 red, 15,011 blue), with red degrees 73–174.

### What every ladder win turned out to be

`gspace/proj244/project.py` pairs vertices at row distance ≥ 200 and tests whether the pairs form an exact double.
- Every K240–K244 seed contains an exact (or within 3 entries) copy of the ladder seed **c202 = Mathon's double of
  Paley(101)**, (7,7)-good, as an induced sub-colouring: 101 anti-twin pairs.
  - In n243, n243-i and n244 the copy is exact. Its mono-K6 count is 2,327,040, the same as c202_1's, and it has 0 mono K7.
  - The labels are scrambled, so the pairs are not (i, i+101).
- **All 42 rungs since 202 went into the rows of the extra vertices.** The ladder never changed the core.
- Each extra started as a twin copy, and a twin of core vertex x carries ~69k mono K7s with the core, so twins are
  stiff.

### The ∞ pair

- Mathon's construction adds a G-point ∞ to Paley(101) (the regular two-graph on 102 points), giving the (7,7)-record
  colouring on 204 vertices. Its two vertices ∞0 and ∞1 are anti-twins on the core.
- **They are the only two rows over the core with no mono K7.** `freerows.py` (SAT over 202 untied variables, one
  clause per core K6) finds exactly two solutions, complements of each other.
- **`gspace/inf/infins.py KN PREFIX`:**
  - pairs the core;
  - solves for ∞'s A-row: Kissat, 101 variables, 2.3M clauses, ~1 s;
  - builds the weighted CNF for ∞0 and ∞1's 84 edges to the extras plus the ∞0∞1 edge, from every mono K7 of K_n
    (and K6s among the extras);
  - solves it exactly by ILP (HiGHS, seconds). The optimum is the mono-K8 count of K_{n+2} = K_n + ∞0 + ∞1.
  - It also gives the optimum with each extra deleted (a K_{n+1}).
- **Exact minima:**

| from | K_{n+2} | best K_{n+1} (extra deleted) |
|---|---|---|
| n244 | K246: **37** (no zero: the CNF is UNSAT) | K245: **25** (delete 207) |
| n243 | 35 | 18 |
| n243-b | 28 | 19 |
| n243-c | 31 | 16 |
| n243-d | **20** | 11 |
| n243-e | 24 | 11 |
| n243-f | 27 | 19 |
| n243-g | 36 | 16 |
| n243-h | 36 | 18 |

### K245 from the 25-state

- `st245-25.txt` (md5 7a185615…) is n244 − vertex 207 + ∞0 + ∞1 with the ILP's edges: 15 red + 10 blue K8, by three
  counters.
- `repair-risk6 st245-25.txt 8 8 --risk-descend 14400 --risk-retries 1 --risk-hops 40 --risk-hop-max 10 --risk-tabu 4 --risk-deep 200 --risk-targets 6 --risk-scan 600 --risk-drift 30 --risk-flips 4 --risk-extra 4 --risk-first 100000 --risk-budget 50000 --seed 24501`
  went 25 → 20 → 16 → 13 → 10 → 8 → 6 → 5 → 4 → 3 → 2 → 1 → **0** in 12 steps and **792 s**, with no hop and no reset.
- For comparison, the twin-copy ladder's best at rung 245 after 6 h was 43, and rung 244 took 3.1 days.
- A plain 600 s polish of the same state ended at 5.
- **The ∞-lifted states are soft.** The K246 37-state also fell to 10 in 14 minutes (M1). The 20-state
  (n243-d + ∞) fell to 2 in 4.5 minutes.

### Files

`gspace/inf/`: `lk.c` (k-clique lister; matches clique_census on 6,705,115 K7s of n244), `infins.py`, `build246w.py`,
`make246.py`, `delsweep.py`, `solve_del.py`, `delv.py`, `freerows.py`, `pchain.py` (polish chain), states
`st246-37.txt`, `st245-25.txt`, `st245-20d.txt`, runs `dd245a/dd245d` (M4), `dd246a/pc246a` (M1, `~/ramsey-sat/results/repair/gspace-inf/`).

### Second K245, `n245-b` (21:27Z): n243-d + ∞, no deletion

- **The file:** `ladder-seeds/n245-b.txt`, md5 **904ccc57f01c382febe1c1a55396c236**, also on the M1. The original is
  `gspace/inf/dd245d.best.txt`.
- Three counters, all 0.
- **Path:** `st245-20d.txt` is n243-d + ∞0 + ∞1 with the ILP's edges (12 red + 8 blue, three counters).
  `repair-risk6 --risk-descend` (same flags, seed 24521) took it 20 → 0 in 10 steps and **652 s**.
- **This is K243 → K245 in one move.** The two K245s come from different K243 lineages.

### Nulls the same evening: the ∞ trick does not repeat

- **Only two K7-free rows exist over the core**: ∞0 and ∞1 (`freerows.py`, exhaustive by blocking clauses). After
  the lift, the 204-vertex core (c202 + ∞) has 0 mono K7 and is the R(7,7) ≥ 205 record colouring.
- **A twin of ∞0 or ∞1 is not soft.** `addv.py` (z copies X on the c202 core and the ILP chooses the rest) gives
  K246 minima of **1,122** (twin of ∞0) and **1,081** (twin of ∞1). The z–∞ edge carries the ~72k K6s through ∞ in
  its colour.
- **Smart copies of every vertex of n245** (`sweep_addv.py`): z copies X on the c204 core, with exact ILP on the other
  43 edges. Over the first 23 vertices the best start is **665** (an extra), against 25–37 for the ∞ lifts and
  ~1,265 for the ladder's best plain copies.
- **Re-adding the deleted extra 207 to n245** (its old core row, ILP on the rest): **289**. The descent re-tuned the
  extras, so its old row no longer fits.
- **So the lift is a one-time +2 per c202-core zero.** Any K_n that still holds the exact c202 core gives a
  K_{n+2} candidate at 20–40 that deep descent clears in minutes. The n244 ladders (rung 245) and the K244
  sibling ladders keep c202 cores, so their zeros are the feed for K246 and K247. A K245 from n245 or n245-b has the
  c204 core and cannot be lifted again.

### Running (21:30Z)

- **K246:** three `--risk-descend` runs on `st246-37.txt` (n244 + ∞, 37 conflicts): M1 dd246a at 9 after 23 min;
  M4 dd246m4-24611/24612. M1 polish chain pc246a: 37 → 17 → 13.
- **Rung 246 twin ladders:** M4 J1–J3 moved to `n245.txt` (seed bases 11000–11200; backups `slots-m4.json.bak-20261129-k245`).
- Every other slot is unchanged: rung 245 on n244 (c202 core) and the K244 sibling hunts.
- **Lent cores:** finisher4 stopped; hunt lanes 3 → 2 (`results/hunt-lanes.txt`, backup `.bak-20261129`).

## **K246** (found 2026-11-29 22:39Z on the M4)

- **The file:** `ladder-seeds/n246.txt`, md5 **84dfa9f32907ff8d889d81746c4d210f**. The original is
  `gspace/inf/dd246m4-24612.best.txt` (copy `risk-ab/zero246-inf-dd246m4-24612.txt`).
- **Four counters, all 0:** repair recount 0/0, clique_census 0, repair_seed.py 0/0, lk 0.
- **Sanity:** 246 vertices, 30,135 bits (15,004 red, 15,131 blue); red degrees 75–180.
- **Its core:** `project.py` finds 102 exact anti-twin pairs (c204, 0 entries off) and 42 extras.
- **Path:** `gspace/inf/st246-37.txt` is n244 + ∞0 + ∞1 with the ILP's 85 edges, 37 conflicts.
  `repair-risk6 st246-37.txt 8 8 --risk-descend 14400 --risk-retries 1 --risk-hops 40 --risk-hop-max 10 --risk-tabu 4 --risk-deep 200 --risk-targets 6 --risk-scan 600 --risk-drift 30 --risk-flips 4 --risk-extra 4 --risk-first 100000 --risk-budget 50000 --seed 24612`
  took it to 0 in 27 descent steps and 2 hops, in 4,463 s.
- Seed 24611 (M4) and the M1's dd246a (paused at 8) were still running at the find.
- **Three rungs fell in 85 minutes via the lift (21:17Z → 22:39Z):** K245, K245-b and K246.
