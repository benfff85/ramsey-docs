# Tabu and clique-guided search retirement

> **Finished** · 2026-05-04 to 2026-05-06 · [Working notes, 2026](README.md) · [Home](../../README.md)
>
> **In short:** Tabu plus clique-guided search was retired after about 48.5 hours and 6.75M iterations on the 282-vertex campaign with zero improvements; balanced-pair moves do not escape basins.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

**Tabu + clique-guided mutation was retired 2026-05-06** — the third and final narrow-trajectory method to fail at the campaign-2 operating point (282v, ~790K cliques), after [[VDS Retired]] and [[project_sa_decision]].

**The decisive run (2026-05-04 → 2026-05-06, ~48.5h):** 4 tabu workers + 10 exhaustive. 1,351 completed trajectories, ~6.75M iterations, 6,755 diversification cycles → **0 improvements, 0 negative deltas**. Every run ended `delta_from_initial=0`. Exhaustive concurrently dropped 1,430 cliques — 100% of progress. Retune tenure 200→30 (most defensible fix per smoke tests) changed nothing.

**Why:** Balanced-pair tabu at pool≤10, iter≤10K, tenure 30–200 does not escape basins at this graph density. Exoo's tabu wins at smaller n do not transfer to n=282 @ ~790K cliques with balanced-pair moves.

**Explicitly NOT foreclosed by the retirement doc:** other neighborhood shapes (3/4-flip), single-edge flips on unbalanced relaxation, full-graph methods, MaxSAT, ML-guided search.

**Code state:** `src/tabu.rs` (615 lines, 11 tests) kept in repo; compose service `scale: 0` on image tag `:tabu-test` which exists ONLY on the local MacBook daemon (never pushed to Docker Hub — a redeploy that pulls will fail). Known bug for any re-run: top-N submission gate fires unconditionally, re-submitting unchanged base graphs.

**How to apply:** Do not recommend SA/VDS/tabu re-runs in their tried configurations. The combined evidence says the bottleneck is the *move space* (balanced pair flips), not the trajectory policy over it. Full record: `ramsey-mw/docs/investigations/tabu-search-investigation.md`.
