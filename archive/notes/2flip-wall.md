# Campaign 2 hits the balanced-2-flip wall

> **Finished** · 2026-05-24 to 2026-06-12 · [Working notes, 2026](README.md) · [Home](../../README.md)
>
> **In short:** Campaign 2 stopped at 775,842 cliques after a balanced-2-flip wall. A single-flip census found four blue-to-red improvers hidden by balance; both-colour singles shipped June 12.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

**Campaign 2 converged to a balanced-2-flip local minimum in late May 2026.** Search stopped 2026-05-25 at stage 8319, 775,842 cliques.

**The data (daily, from MySQL stage/graph join with LAG over stage_id):**
- Apr 21–23: ~1,400–1,900 cliques dropped/day, zero exhaustion-advances
- May 7–13: ~600–1,200/day
- May 17–23: ~110–890/day, exhaustion-advances appearing (up to 9/day)
- **May 24: 0 cliques dropped; 6 of 6 stage advances were zero-improvement (full ~392M-pair sweeps found nothing)**
- May 25: 24 dropped across 7 advances, then stopped

Best 2-flip in stage 8319's top-50 at shutdown: **+6** (worsens). All top entries share red edge (53,167) — a hot edge. Basin wall ≥6 cliques in the balanced-pair direction.

**Crucial structural fact:** the engine has only ever searched red×blue pairs (`totalPairs = redCount × blueCount` in QM's StageProgressionMonitor; worker enumerators return one red + one blue). Therefore **never searched: ~196M red-red pairs, ~196M blue-blue pairs, all 39,621 single flips** — half the 2-flip neighborhood plus the whole 1-flip neighborhood. "2-flip local minimum" currently only certifies the balanced-pair subspace. Balance (|R−B| ∈ {0,1}) is a heuristic prior, not a problem constraint.

**How to apply:** Restarting the fleet as-is yields ~24 cliques/day plateau-walking (~2/advance via exhaustion fallback) — near-pointless. Recommendations should target new move spaces: complete the 2-flip neighborhood (same-color pairs, single flips), vertex-row re-optimization, windowed MaxSAT (`sat-solver-investigation.md` Tier 2), guided 3-flips. See [[tabu-retired]] for why trajectory-policy changes don't help.

**UPDATE 2026-06-12 (later) — both-colors singles SHIPPED; zigzag limitation FIXED.** Worker PR #65 + QM PR #70: singles = ALL R+B edges (red block then blue, each cardinality-desc); `totalPairs = R+B+R×B` (392,495,531 at current balance). The guard worked perfectly in production during the transition: new workers refused the stale majority-only config (392,475,721) until the QM re-seeded. **Harvest was immediate: stage 8322 created 30 seconds after re-seed, 775,838 → 775,835 via a single blue flip.** Trajectory 2026-06-12: 775,842 → 775,838 → (zigzag oscillation 8320→8321 same count, confirming the majority-only flaw live) → 775,835. Balance now drifts ±2 per single win, self-policed by the objective.

**UPDATE 2026-06-12 — single-flip strategy SHIPPED and first win banked.** `DUAL_EDGE_CARDINALITY_WITH_SINGLES` live in production (worker PR #64, mw #154/#155/#156, qm #69): majority-color singles at indices [0,S) before the pair sweep; QM and Rust compute totalPairs in lockstep (worker hard-fails on mismatch). Stage 8319 → 8320: flip (17,170) blue→red, **775,842 → 775,838**, balance now 19,811R/19,810B. **LIMITATION discovered: majority-only singles + sign-flip means after a blue win, red is majority and the remaining blue improvers ((193,222) −4, (234,279) −3, (162,238) −2) are NOT enumerable; pair flips preserve R−B, so blues stay locked out until a red single improver appears (8320's best red singles are +4). Fix proposal: enumerate BOTH colors' singles (singles = R+B, drop majority rule — objective self-polices balance); small lockstep change in QM computeTotalWorkUnits + Rust enumerator, guard protects the transition.**

**Ops lesson (2026-06-12):** deleting + re-seeding `stage_config:{id}`/`stage_work_index:{id}` while the fleet runs is RACY — workers cache config in-memory keyed by stage_id and only invalidate when the key is ABSENT at a cycle boundary (~50s); a delete+recreate inside one cycle is invisible, and a stale-cached worker claimed the fresh counter's first batch, consuming the singles region under the old pair mapping. Recovery: restart all workers, THEN reset the counter. Any future manual re-seed must restart workers.

**UPDATE 2026-06-10 — single-flip census PROVED the wall is a move-shape artifact.** One-off tool `single-flip-check/` (workspace root, path-dep on worker crate, NOT in any repo) swept all 39,621 single flips of graph 8319 in **13.7s** (census loop alone 13.0s, comprehensive BK pass only 0.3s — per-edge eval ~0.33ms). Result: **4 improving flips, all BLUE→RED** (each keeps |R−B|=1): (17,170) −4, (193,222) −4, (234,279) −3, (162,238) −2; zero neutral; median worsening +594. Triple-validated: invariant sum(destroyed)=21,723,576=28×base exact; best-flip full recount 775,838 confirmed; and stage 8319's Redis top-50 pairs decompose exactly as improving-blue + cheapest-red(+10, edge (53,167)) = the +6/+7/+8 pairs the engine found. **The balanced-pair shape taxes every improving blue flip by the cheapest red flip (+10), hiding all four.** Census is fast enough (~14s) to iterate as a descent loop (apply best → re-census). Artifacts: `single-flip-check/results/` (CSV + summary + exported bitstring).
