---
name: participation-ordering-rejected
description: "Participation-ordered enumeration rejected 2026-06-12 by campaign 1 backtest — winners are uniform in participation rank; static metrics don't predict improving flips"
metadata: 
  node_type: memory
  type: project
  originSessionId: 9c9b44e8-f36c-479b-a1bb-290af6df0760
---

**Participation-ordered enumeration was empirically REJECTED on 2026-06-12.** Do not re-propose ordering work-unit enumeration by clique participation.

**The backtest:** all 4,637 improving (delta<0) balanced-pair transitions of campaign 1 (288v, 5,073 stages). For each, the winning flip pair's work-unit index was reconstructed under the production cardinality ordering vs participation ordering (exact participation from full enumeration; production tie-breaks reproduced). Tool: `single-flip-check/src/bin/campaign1_ordering_backtest.rs`; CSV in `single-flip-check/results/`; full write-up in `ramsey-mw/docs/investigations/engine-optimization-review.md`.

**Result:** winners sit at median **53.1%** of a participation-ordered sweep — statistically uniform, i.e. zero signal — vs 21.8% under production order (partly selection bias). Participation ranked the winner earlier in only 27.1% of transitions. Confirms the 2026-06-10 census observation: improving edges are mid-participation; high-participation edges destroy many cliques but create many — net delta is invisible to static popularity metrics.

**How to apply:** keep DUAL_EDGE_CARDINALITY ordering. The only credible ordering upgrade is a *learned* ranker on actual deltas (requires enabling the Tier 3.0 result logging — still off as of 2026-06-12). The backtest CSV doubles as a first labeled dataset. Bonus validation: all 4,637 base-graph enumerations matched stored clique_counts exactly.
