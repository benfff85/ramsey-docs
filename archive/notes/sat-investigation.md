# SAT solver investigation for R(8,8) search

> **Finished** · 2026-04-04 · [Working notes, 2026](README.md) · [Home](../../README.md)
>
> **In short:** Direct SAT encoding of R(8,8) on 288 vertices is infeasible (about 480 trillion clauses); local MaxSAT and clique-guided mutation are proposed as viable alternatives.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

SAT solvers were investigated as a potential complement to exhaustive search. Analysis completed 2026-04-04. Full doc at `ramsey-mw/docs/sat-solver-investigation.md`.

**Why:** A colleague suggested SAT might help. Direct encoding of R(8,8) on 288 vertices requires ~C(288,8) ≈ 2.4×10¹⁴ clauses — completely infeasible for any SAT solver. The variable count (41K edges) is fine; the clause count is the killer.

**How to apply:** Don't suggest direct SAT encoding for R(8,8). The viable SAT-adjacent ideas are listed below; reference the full doc for implementation details.

## Key Findings

1. **Direct SAT: infeasible.** ~480 trillion clauses. Not now, not with foreseeable hardware.
2. **Local MaxSAT (Approach 1, most promising SAT technique):** Fix most edges, free 100-200 high-participation edges, use MaxSAT to find optimal flip combination within that window. Searches 2²⁰⁰ combinations efficiently. Effort: 3-5 days. Needs pysat (Python) or varisat (Rust).
3. **Clique-guided mutation (WalkSAT-inspired, no solver needed):** Pick a random remaining clique, evaluate flipping each of its 28 edges, take the best. Cheap, implementable with existing CliqueCollection. Effort: ~1 day.
4. **Clique overlap analysis (diagnostic):** How interconnected are the 980K cliques? Tells you whether local search can work or problem is structurally too far from satisfiable.
5. **Better starting graphs (Paley/circulant):** Identified as the most likely path to a breakthrough — not a SAT problem, but a number theory one. Algebraic constructions may start with far fewer cliques.

## What NOT to suggest
- Full WalkSAT on CNF (same clause-count problem)
- SAT-based symmetry breaking (use nauty/Traces instead)
- Any approach requiring enumeration of all C(288,8) subsets
