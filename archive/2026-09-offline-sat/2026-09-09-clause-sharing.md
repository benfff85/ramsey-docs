# Candidate next experiment: share clauses across rebuilt vertices

> **Finished** · 2026-09-09 · [September 2026: offline SAT around the 25,439 record](README.md) · [Home](../../README.md)
>
> **In short:** Prototype transports sampled clique clauses across interchangeable boundary vertices; exhaustive small-graph tests and a 282-vertex audit passed. Frozen replays gave 47,627 and 87,528 mono-K8 proposals, neither better.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

Status: validated standalone transport prototype and frozen-CNF replay, **not integrated into
the live search or boundary-repair trial binary**. No improvement or new Ramsey lower bound
is claimed.

## Why this applies

In the current experiment the boundary is B={0,1,281}; all edges incident to B are free, while
the induced graph on the other 279 vertices is fixed. Although the input graph gives these
three vertices different rows, the **feasibility problem** gives them identical roles. Any
permutation of B that fixes the core is a symmetry of the full zero-monochromatic-K8 problem.

The current lazy loop learns a sampled clique clause only for the particular boundary vertices
that participated in the observed violation. A single observed fixed-core K7 therefore teaches
one row something that is equally necessary for the other two rows.

## Exact clause transport

Take an observed monochromatic clique of color c with fixed-core vertex set S and boundary
vertex set T. Let r=|T|. For **every** r-element subset T' of B, add the clause forbidding a
color-c clique on S union T'. All edges within S are unchanged and already have color c;
every remaining edge is free by construction. Therefore every true Ramsey witness satisfies
each transported clause.

With three boundary vertices, a clique involving one or two boundary vertices gives at most
three clauses (including itself); one involving all three gives one. Internal permutations
within T' do not add distinct clauses, since a clique contains all its vertex pairs.

Variables are relative flips, not absolute colors. For a target free edge e with seed color b_e,
its literal is positive if b_e=c, and negative otherwise: the clause demands
`b_e XOR flip_e != c` for at least one free edge. **Copying the original literal signs to
different edges is not sound when their seed colors differ.**

These transported clauses need not follow from the *current sampled CNF alone*. They follow
from the full Ramsey constraints. The closure is a stronger relaxation, with exactly the same
full witness set, not necessarily the same SAT verdict as the old finite relaxation. If the
closure is UNSAT and each clause is independently validated, it excludes this fixed-core
subspace only. A timeout remains UNKNOWN.

## Validation before a solver change

1. Exhaustively enumerate the small five-/six-vertex fixtures. Every triangle-free assignment
   must satisfy the transported clauses. Check variable coverage and both literal signs
   against the direct graph definition, independently of a transport implementation.
2. On saved 282-vertex trial clauses, reconstruct each target clique from raw edge strings.
   Verify its fixed edges and the complete set/polarity of all free-edge literals. Deduplicate
   and report actual growth; the theoretical factor of three is not a measured gain.
3. Replay a frozen original CNF and its closure under equal finite solver budgets. Treat this
   only as a feasibility/replay check, not an end-to-end improvement. Before an integrated
   option, retain the exact full-clique checks and compare completed trials with the same
   baseline graph, boundaries, sampling seed, and requested wall budget.

More constraints might help propagation or simply increase solve cost. The experiment should
test that question, not assume a benefit.

### Initial production-clause audit

A separate JavaScript pass over `results/backend-sep09-a1/learned.cnf` and its raw input/mapping
transported 27,000 source clauses into **80,980 checked clauses**, **80,932 distinct**. Each
target clause was decoded back to its forbidden edge colors and checked for complete free-edge
coverage and unchanged fixed-core colors. All passed. This validates the proposed transport
on that saved data; it is not an integrated implementation or speedup.

### Standalone prototype and exhaustive tests

`scripts/boundary_clause_closure.mjs` implements transport only, restricted to at most three
boundary vertices and n<=288, k<=8. It validates each source clause as exactly the free edges of
a real forbidden clique, including its fixed-core colors, then deduplicates transported clauses.
The routine has no database, fleet, or search-default side effects.

```sh
node --test scripts/boundary_clause_closure.test.mjs
```

Three tests pass, including independent direct-triangle checks on **all 4,256 assignments**
of four-, five-, and six-vertex fixtures (32+128+4,096). The transport constraints accept exactly
the triangle-free assignments. A deliberate mutation copying source literal signs onto target
edges produced `[-4,5]` instead of `[4,-5]`; the explicit sign test failed. The original five-/six-
vertex fixtures did not catch that particular mutation, so a four-vertex fixture was added:
its independent oracle caught a valid assignment being wrongly excluded. The restored code
passes both checks. This is why a mutation test matters in addition to nominal exhaustive tests.

### Frozen replay result

Saved in `results/clause-sharing-replay-sep09/`, with immutable input, original/closed CNFs,
source hashes, raw solver outputs, complete reconstructed proposals, and model-check summaries.
Both used CaDiCaL 3.0.1, seed 42, a 15-second solver limit and a 17-second parent timeout.

| Relaxation | Clauses | Solver result | Clauses checked | Core / added-row flips | Full mono-K8 recount |
|---|---:|---|---:|---:|---:|
| Original A1 | 27,000 | SAT | 27,000 | 6 / 158 | 47,627 |
| Boundary closure | 80,932 | SAT | 80,932 | 95 / 165 | 87,528 |

Both models explicitly assign all 840 variables. They were checked against every corresponding
clause before reconstruction, then recounted by the separate `clique_census` implementation.
The user's original set-based notebook counter independently verified the closure proposal:
**43,265 red + 44,263 blue = 87,528**, in 38.913 seconds with a 120-second alarm. Only the
existing adjacency/counting function cell was executed; no notebook installation, database,
or other top-level cells were run.
The stronger relaxation's proposal is worse, and neither improves 25,439. **No integrated
benefit is established.** A feasibility solver does not minimize the number of remaining
violations, so this one-shot result neither proves the method useful nor rules it out.
Recorded elapsed times were 0.296 and 0.621 seconds respectively; no speedup claim is made from
one invocation of each different CNF.

Prototype SHA-256: `154f12745404b43353ee624644a5c24d5fb5efc68c9d53b8879e787fc46eb525`.
Original CNF SHA-256: `201292b1a653bef89e38e0c747741aec4f4226600e9c5c587f4114630026a31d`.
Closed CNF SHA-256: `1164f10d4cc52136e0c5f1b45ec410fb62e0699426dbb309f878d0c9afbc2ef4`.

## Interpreting core changes carefully

The new `core_flips` diagnostic is labeled Hamming distance outside vertex 281's row. It proves
that an assignment changes those labeled edges, **not** that it creates a non-isomorphic
construction or escapes every Paley-derived basin. In particular, exchanging the roles of
the three free vertices can produce many labeled core flips without a new unlabeled graph.
Future structural claims need at least boundary-permutation checks, and potentially a more
general isomorphism check. A lower full clique count is meaningful regardless of labeling,
but none of the completed initial backend trials has improved 25,439.
