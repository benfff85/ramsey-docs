---
name: vertex-rowopt-investigation
description: "Vertex-row re-opt RESOLVED 2026-06-13: full 282-star sweep on current best graph 8348 (775,642) found 0 improvements — graph is ROW-LOCKED. Single-vertex move class exhausted; next move space must be multi-vertex (windowed MaxSAT / 2-vertex joint re-opt). Tool validated and reusable."
metadata: 
  node_type: memory
  type: project
  originSessionId: 9c9b44e8-f36c-479b-a1bb-290af6df0760
---

**Vertex-row re-optimization: pilot COMPLETE 2026-06-12. Machinery fully validated; merit readout honest-mixed. Tool: `single-flip-check/src/bin/rowopt_pilot.rs` (modes: `paley17` | `known <tsv> <stage> [s]` | `vertex <bits> <n> <k> <v,..> [s]`).**

**Formulation (validated exact):** mono 8-cliques through v = mono 7-cliques in G−v fully colored clause-color by v's row. Static clause DB per vertex (8.65M clauses at 282v, builds in 1.1s); f(row) = violated clauses; total = const + f. Incremental match-counters + make/break per vertex; greedy descent then SATLike (WalkSAT + additive clause weighting, WP=0.15). ~1K moves/s, ~420MB/vertex.

**Pilot results:**
1. **Paley(17) anchor: PASS** — clause reduction exact vs brute force (150 random-row cross-checks), search reaches exhaustive 2^16 optimum.
2. **Known-answer recovery: 3/3 PASS** — 3273→3274 (v204, −213), 1639→1640 (v229, −181), 146→147 (v2, −178) all reproduced exactly by counters and rediscovered by search, recounts exact. Key: **1639 had ALL singles worsening (best +5) yet SATLike found the −181 depth-2 move** — capability through singles-locked landscapes proven. Also: 3273/146 winners were greedy-reachable in 2 chained singles — campaign 1's within-star pair wins were largely chained singles (campaign 1 never searched singles).
3. **Stage 8319 merit scan (10 stars × 120s): no depth>1 value found.** All 8 census singles rediscovered exactly from both endpoints (−4/−4/−3/−2; recounts hit 775,838/839/840 exactly — 775,838 = stage 8320's actual production value). v53/v167 (hot edge, all singles ≥+10): nothing found, distance 0. ~125K moves/vertex.

**Interpretation:** the 25× star enrichment in campaign 1 (see scan, still valid) is largely explained by chained singles + balanced within-star pairs — **both already covered by production's DUAL_EDGE_CARDINALITY_WITH_SINGLES**. Row-opt's UNIQUE space = same-color within-star pairs + depth ≥3; on 8319's 10 tested stars that space held nothing within budget. NOT yet tested: the other 272 stars, longer budgets, and the CURRENT best graph (engine has descended ~200 below 8319 since).

**RESOLVED — full sweep run 2026-06-13 (write-up: `ramsey-mw/docs/investigations/vertex-row-sweep-2026-06-13.md`).** Swept all 282 vertices of graph 8348 (campaign 2 current best, 775,642 cliques, the re-formed wall) at 120s/vertex, ~9.4h serial. **Result: 0/282 improved — graph is ROW-LOCKED.** Validation held: base=775,642 (matches MySQL); sum of per-vertex incumbent counts = 6,205,136 = exactly 8×775,642 (independently confirms all 282 clause DBs). Depth of basin: NOT ONE vertex has even a neutral single bit (best single-bit delta min +2, median +48); ~134K SATLike moves/vertex (2.5× the 52,800 that cracked the hardest pilot positive at 1639) found nothing at any depth. Closest/most-marginal stars: v159, v179, v187, v29 (best single +2).

**Implication:** the single-vertex-star move class (all singles, all within-star pairs incl. same-color, all-depth single-row rewrites) is EXHAUSTED on this lineage — consistent with the live engine advancing only +2/exhaustion (stages 8349–8351). Row-opt = the 1-vertex window of local MaxSAT (`sat-solver-investigation.md` Tier 2); the clean sweep says **widen the window**. Next move space = genuinely multi-vertex: **2-vertex joint re-optimization** (~561 row vars, seed from the marginal vertices above) → windowed MaxSAT. The validated `rowopt_pilot.rs` tooling generalizes to it. Caveat: local search, not optimality proof; but uniform across 282 + calibrated budget + convergent with stuck engine = operationally row-locked. Tool is reusable for future best graphs (re-run when a deeper wall forms).
