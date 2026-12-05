# Windowed Complete-MaxSAT Move-Finder — Design Spec

**Date:** 2026-06-25 · **Status:** Approved (design), pending spec review · **Author:** the owner + Claude
**Location:** `single-flip-check/` research crate (NOT a git repo — never committed; do not touch any app repo).

---

## 1. Motivation

The R(8,8) search is stuck at a **25,840 mono-8-clique floor** (graph 8644), and every method tried so far — the production engine, SA, tabu, VDS, single-vertex row-opt, and 2-vertex joint re-opt — is **incomplete local search**: it can find an improving move but can never *prove* none exists, and it stalls in local minima. The literature scan (`reference_r88_literature` memory; Radziszowski DS1.16) confirms Paley(281) is the ~50-year world-record 2-color base and that local search + known constructions are exhausted here.

A **complete** MaxSAT solver is the qualitatively different tool we have not used: on a bounded sub-problem it returns a **proven optimum** — it either finds an improving move local search missed, or *certifies* that none exists in that sub-problem. The analog/complete-MaxSAT literature (arXiv 1801.06620) confirms complete solvers are tractable exactly at the small-window scale this design uses (they solved the R(5,5) / K₄₃ region).

**Stance (project directive 2026-06-25):** giving up is not an option. This tool is built for the long game — correct, anchor-validated, solver-agnostic, and **scalable with compute** (window size is the knob) — so it is ready to find R(8,8) ≥ 283 (a 282-vertex 2-coloring with zero mono-8) as more compute becomes available.

## 2. Goal (phased)

- **Phase 1 — minimize mono-8 on the best 282-graph.** Exact windowed MaxSAT on graph 8644 (25,840): find a sub-25,840 move, or certify the window is locked. Simplest encoding (all-soft); results are checkable against the known "locked" findings. Validates the engine.
- **Phase 2 — hunt a better-than-Paley 281-base (toward zero).** Same engine on a mono-8-*free* 281-base: keep mono-8 = 0 (hard) while minimizing mono-7 (soft), seeking a base below Paley(281)'s 5,979,680 mono-7s — a strictly better seed toward R(8,8) ≥ 283.

Non-goal: a *global* optimality proof. Windowed completeness proves optimality **within a window**, escaping local minima that single/pair/row moves cannot; it does not prove a global minimum. The path to 0 is repeated/growing windowed solves (block-coordinate exact descent), scaling with compute.

## 3. Core approach — small free-edge windows

A complete solver cannot absorb the ~33M soft clauses `joint_pilot` built for a 2-vertex *row* window. Completeness therefore **requires small windows**, which is the design's point:

> **Window = a small set `F` of "free" edges** (default |F| ≈ 24–40). Decision variables = the |F| edge-colors; every other edge stays fixed at its current color. **Soft clauses = every potential monochromatic K₈ that uses ≥1 edge of `F`** (cliques avoiding `F` are constant → ignored). At ~25,840 mono-8s this is ≈ 10⁴–10⁵ soft clauses per window — squarely in complete-MaxSAT range.

Solve each window to a **proven optimum** → an improving re-coloring, or a window-level lock certificate. **|F| is the scale knob:** larger F = larger reach = more cost; grow it as solvers/compute improve.

**Rejected alternative:** whole k-vertex rows (à la `joint_pilot`) with a complete solver — the clause count (tens of millions) makes complete solving intractable, collapsing the completeness guarantee into time-limits. We keep `joint_pilot` (incomplete, big-window) as the complementary tool; this design is the complete, small-window counterpart.

## 4. Encoding (exact)

Let `G` be the current graph, `F` the free-edge set. Edge color: 1 = red (adjacent), 0 = blue. Variable `x_e ∈ {0,1}` per `e ∈ F`.

**Clause enumeration (per color `c ∈ {red, blue}`):**
1. Build the **optimistic graph** `G_c^opt`: all edges at their fixed color, but every free edge in `F` set to color `c`.
2. Enumerate all K₈s in color `c` of `G_c^opt` (Bron–Kerbosch, reusing `algorithm.rs`) that contain **≥1 free edge**.
3. Each such 8-set `S` → a clause over its free edges `F_S = F ∩ E(S)`: **"¬(all `x_e (e∈F_S)` = c)"**. The clause is violated ⟺ `S` is monochromatic-`c` under the assignment.

Width = |F_S| (variable; 1 when the clique has a single free edge, matching `joint_pilot`'s U/V/J clause types as the special case F = edges of {u,v}). A vertex-set with all 28 edges free legitimately yields both a red and a blue clause; otherwise red/blue enumerations are disjoint (a set's fixed edges can't be all-red and all-blue).

- **Phase 1:** every such clause is **soft, weight 1**. Objective = minimize violated = minimize live mono-8s. True total = solver objective + constant (mono-8s avoiding `F`).
- **Phase 2:** mono-8 clauses (as above) become **hard** (stay K₈-free); add **soft, weight 1** clauses for every potential mono-**7** through `F` (same optimistic-enumeration at clique size 7). Objective = minimize mono-7 subject to mono-8 = 0.

## 5. Components & CLI

New binary `single-flip-check/src/bin/wmaxsat_pilot.rs`, reusing the worker crate's `Graph`/`BitMatrix`/Bron–Kerbosch and `clique_census` counting.

1. **Window builder** — selects `F`. Default strategy: seed from the edges of a current mono-8-clique (or a near-miss mono-7), pad with random incident edges to |F|; plus pure-random windows. Deterministic per (seed, shard).
2. **Encoder** — runs the optimistic enumeration, emits **WCNF** (DIMACS weighted partial MaxSAT) and/or SMT-LIB2 `assert-soft`.
3. **Solver shim** — shells out to **z3** (installed; complete). WCNF keeps it swappable for a dedicated MaxSAT solver (EvalMaxSAT / RC2) later; solver chosen via `SOLVER` env / arg.
4. **Applier + verifier** — splices the optimal assignment into `G`, runs a **full `clique_census` recount** to confirm the delta; writes the improved bitstring on a hit (`WMAXSAT_SAVE=<path>`, mirroring `ROWOPT_SAVE`).
5. **Sweep driver** — shards random window-seeds (niced), aggregates, reports best; later structured into block-coordinate exact descent (chain non-overlapping improving windows).

**Modes (initial):**
```
wmaxsat_pilot anchor                                              # Paley(17) validation
wmaxsat_pilot window <bits_file> <n> <k> <F-spec> [solver]        # Phase 1, one window
wmaxsat_pilot sweep  <bits_file> <n> <k> <win_size> <count> <seed> <shard> <shards> [budget_s]
```
Phase-2 modes (`base-window`, `base-sweep`, with hard mono-8 = 0) added after Phase 1 validates.

## 6. Validation discipline (non-negotiable — matches the other pilots)

1. **Paley(17) anchor:** on small windows where the optimum is brute-forceable, assert the solver's optimum == exhaustive optimum, and clause-count == independent recount.
2. **`f₀` cross-check:** the number of violated soft clauses at the incumbent assignment == an independent count of mono-8s through `F` (reuse `clique_census`/`joint_pilot` counting).
3. **Recount every hit:** before believing any improvement, splice and run a full `clique_census` (Phase 2 also re-asserts mono-8 == 0).
4. **Save-on-improvement:** verified hits written to `results/` for reseeding.

## 7. Scale & ops

- **Knob:** window size |F| grows with compute. Default ~24–40; raise as the complete solver allows.
- **Sharding:** random window-seeds across shards (disjoint coverage), run niced (`nice -n 15`, few cores) so the live grind isn't starved; designed to fan out to Vast.ai burst (parallel shards across instances).
- **Solver:** z3 first; swap to a dedicated MaxSAT solver via WCNF if z3 becomes the bottleneck at larger |F|.

## 8. Milestones

1. `anchor` mode green (encoder + solver shim + Paley(17) exactness).
2. `window` mode on graph 8644: reproduce a known result and the `f₀` cross-check.
3. `sweep` mode: sharded Phase-1 run on 8644 — first "improve or certify-locked-at-|F|" verdict.
4. Phase-2 (`base-*`) on Paley(281): seek a mono-8-free base with < 5.98M mono-7s.
5. (Later) block-coordinate exact descent driver; dedicated-solver swap; Vast.ai fan-out.

## 9. Open questions / future

- Best window-selection heuristic (mono-8-clique-seeded vs. coupling-seeded vs. random) — measure in the `sweep`.
- Phase-2 hard-constraint scale: mono-7-through-F soft-clause counts are larger; confirm |F| budget keeps it tractable.
- Whether a dedicated MaxSAT solver (EvalMaxSAT/RC2) materially beats z3 at |F| ≳ 50.
- Eventual block-coordinate descent: overlap policy, restart/diversification, convergence tracking.
