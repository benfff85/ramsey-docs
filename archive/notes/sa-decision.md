# Simulated annealing investigation and shutdown decision

> **Finished** · 2026-04-02 · [Working notes, 2026](README.md) · [Home](../../README.md)
>
> **In short:** Simulated annealing on the local-search campaign graph was shut down 2026-04-02 after 45,000+ iterations produced zero improvements; the energy landscape is too rugged.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

SA was implemented, tested across three phases, and concluded to be not worth pursuing at the current campaign depth. Decision made 2026-04-02.

**Why:** The ~980K-clique graph has no 2-pair improvement reachable in its direct neighborhood. Across 45,000+ iterations across all SA configurations, zero mutations produced `new_cliques < initial_cliques`. The energy landscape is too rugged — every 2-pair flip produces Δ +1,500–8,000 cliques (a cliff, not a slope). SA climbs to ~1.03–1.05M in the hot phase and gets permanently stranded with no path back.

**How to apply:** Don't suggest revisiting SA unless the campaign resets or transitions to a significantly less-optimized graph (Option E from the investigation doc). The exhaustive approach is proven; SA produced zero value at this depth.

## What Was Built
- `ramsey-worker-rust/src/sa.rs` — SA algorithm with geometric cooling, weighted edge sampling, balanced pair mutations
- Branch: `feature/simulated-annealing` in both `ramsey-worker-rust` and `ramsey-mw`
- SA requires `SIMULATED_ANNEALING` added to `Client.Type` Java enum and MySQL ENUM column

## What Was Fixed Along the Way
- `SIMULATED_ANNEALING` added to MW enum + DDL on all 3 DB schemas
- Stuck-stage bug: `TOP_RESULTS_COUNT` raised from 10 → 50 so queue manager always has unprocessed candidates
- Multiple SA workers spawning: `WORKER_COUNT=1` added to compose

## Final SA Config (now at scale 0)
```
WORKER_MODE: SIMULATED_ANNEALING
SA_MAX_ITERATIONS: 15000
SA_INITIAL_TEMP: 1000.0
SA_COOLING_RATE: 0.999
SA_MIN_PAIRS: 2 / SA_MAX_PAIRS: 2
```

## Full Investigation Doc
`ramsey-worker-rust/docs/sa-investigation.md`
