# VDS (variable depth search) retirement

> **Finished** · 2026-05-03 · [Working notes, 2026](README.md) · [Home](../../README.md)
>
> **In short:** Variable Depth Search (Lin-Kernighan style) was retired 2026-05-03 after 51,994 attempts at Phase 3 settings produced zero improvements; do not reactivate.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

**VDS (Variable Depth Search, Lin-Kernighan-style) was retired 2026-05-03.**

**The decisive experiment (2026-05-03, ~3 hours):**
- 8 VDS workers at literature-recommended Phase 3 settings: max_depth=12, top_first_edges=80, branching_factor=12, worsening_tolerance=500
- 51,994 total VDS attempts produced **0 improvements, 0 top-50 adds**
- During the same 3 hours, 6 exhaustive workers drove all 8 stage advances on campaign 2 (drop of 176 cliques)

**Why VDS is structurally a poor fit:** The Ramsey landscape at our scale doesn't have the chain-of-compensating-moves structure Lin-Kernighan exploits in TSP. Improvements come from finding different basins, not from deeper traversals within the current basin. VDS optimizes for the latter.

**Compose status:** `ramsey-worker-rust-vds` set back to `scale: 0`; exhaustive returned to scale 14. VDS code remains in the repo but is mothballed.

**How to apply:** Do not recommend reactivating VDS without new structural evidence (different problem regime, different algorithm in the VDS chassis, published Ramsey VDS success). The full Phase 3 evaluation with Exoo-comparable settings was conducted and produced nothing. This is now confirmed empirical evidence, not the speculative "scale: 0 might just mean unvouched" framing from earlier in the day.

**Investigation doc with full data:** `ramsey-mw/docs/investigations/vds-enhancements.md` (updated 2026-05-03 with retirement section).
