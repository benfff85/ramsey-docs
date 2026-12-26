# Closed approaches: do not repeat these

[Home](../README.md) · [Plan](../PLAN.md) · [Every approach in detail](../journal/02-approaches.md) · [Open questions](../journal/06-open-questions.md)

Each line says what was tried, what came out, and what would have to change to justify trying it again. “Closed” means the result
is settled or the return is too poor. “Paused” means it could be picked up.

## Local search on 282 vertices (March to November 2026)

| Approach | What came out | Try again only if… |
|---|---|---|
| Flipping pairs of lines, exhaustively, from a random extension of Paley(281) | 817,828 → 775,642 one-colour K8 in two months, then stuck. A 5-minute construction gives 27,401 | Never from an unstructured start |
| Simulated annealing, tabu search, variable-depth search | No improvement in 45,000, 6.75 million and 51,994 tries ([report](../archive/fleet-era/retired-trajectory-methods.md)) | The move set is new, not the schedule |
| Re-optimising one vertex's whole row, or two rows together | No improvement at any of 282 vertices, or in 214 pairs | – |
| Trying lines in order of how many cliques they sit in | No signal in 4,637 past improvements | – |
| Descent from Paley(281) plus one vertex, seven seeds and hundreds of random kicks | Floors of 25,840 to 26,821. Kicks reached 25,439. The best, 24,927, came from a symmetric row | **Never as a route to zero:** Paley(281) minus a vertex completes only to Paley(281) ([why](../experiments/paley-281/README.md)) |
| Forcing the search away from the Paley core | Repairs always walked back to the core; best 25,904 ([September closeout](../archive/2026-09-offline-sat/README.md)) | The new core is a different K8-free colouring |

## Exact search near Paley(281) (June to October 2026)

| Approach | What came out | Try again only if… |
|---|---|---|
| Solving windows of up to 128 lines exactly | No improvement in about 1.1 million windows ([June closeout](../archive/2026-06-windowed-maxsat/README.md)) | Windows can be thousands of lines wide |
| Boundary repair, clause sharing, week-long window searches | About 180,000 solves, all without result | – |
| Extending Paley(281) by one vertex | Ruled out by computer in all 1,182 cases ([report](../experiments/paley-281/2026-10-10-completion-uniqueness.md)) | A checked proof of the general case is wanted, nothing else |
| Deleting a few vertices of Paley(281) and extending | Hopeless at the smaller prime 101 up to seven deleted vertices; out of reach at 281 beyond one | A much stronger solver |
| Encoding all of K282 as one SAT problem | About 10^14 clauses | – |

## Symmetric families (October to December 2026)

| Approach | What came out | Try again only if… |
|---|---|---|
| Families with few parts: Cayley, primitive, almost simple, SL(2,q), field and circulant colourings | Ruled out, about 4.47 million families in all ([list](../RESULTS.md#structured-families-at-282-vertices-and-above)) | – |
| Complete cyclic families at 282 | Out of reach: Paley(281) was not found in its own family in 6 hours | The method first finds Paley(281) in the complete family on 281 |
| GF(17²) and GF(19²) field families | Timeouts after days. Their best members are only 4 to 9 times better than random | Only to complete the record |
| Cayley sum graphs | 0.7 to 3.4 million one-colour K8 | – |
| Regular two-graphs, twisted doubles at 282–286 | Proved impossible | At 288 only, for twisted doubles |
| Larger Mathon doubles as seeds | 1.65 million one-colour K8 or more | – |
| Runs of 8 to 24 hours on one hard family | 2 of 15 closed at 8 hours, none at 24. Case trees are cheaper | – |
| Complete cyclic “base” families, to close all their members at once | They fall apart into too many cases | A better split rule |
| **Paused:** case trees directly on the open families at 282 | Over 100 CPU-hours per family. On the last night, 20 of 20 stalled. [Smaller families inside them](../experiments/wave-3/orbit-restriction.md) are far cheaper | Families that no smaller one reaches |
| Solving the smaller families whole | No answer in 106 tries of 5 minutes and 34 of an hour. Deep case trees settle them | – |
| **Paused:** second passes at 287–300 | Not started | Spare capacity |

## The repair ladder (November to December 2026)

| Approach | What came out | Try again only if… |
|---|---|---|
| Growing Mathon's 204-vertex colouring vertex by vertex | 246 vertices with no one-colour K8. Each kind of added vertex runs out at 35 to 40, and 282 would need 78 ([report](../experiments/ladder-k246/README.md)) | There is a new kind of added vertex, or a different core |
| Polishing states with very few conflicts left | 85% were dead ends held by one rigid clique ([report](../experiments/ladder-k246/dead-basin.md)) | The search is stopped from completing such cliques |
| Breakout weights, colourings as hints for the solver | No gain | – |
| More copies of the point at infinity | No gain | – |
| Loosening the 220-point circle colouring of December 25, to add points | Frozen, or with 660 of its edges free, it never takes another point. With all its edges free it does: a colouring on 221 points, 463 old edges changed. 65 attempts at 222 points all failed, the best with 3 one-colour K8 left (December 26) | A better start, or a better search |

## Solver and machines

| Approach | What came out |
|---|---|
| Other solver settings, warm starts, more clauses per conflict above 4 | No useful gain ([solver tests](../experiments/solver-and-machines/README.md)) |
| One proof for several cases of a tree | It works, and saves nothing: the extra cases it settles had cost almost no time. Tested on five smaller families, 31 expensive cases (December 26) |
| Random seeds when *looking for* a colouring | They make the solver miss known ones. Relabel the family instead. Seeds do help to *refute* a stalled case |
| GPUs for the solver | Its checks are too small and too sequential: a trip to the GPU costs more than the check |
| Large rented servers | Most lack the memory channels: past about 24 workers per channel they collapse. Small modern desktops and the GB10 give the best value |
| More than 18 solver jobs on the M4 Max | No extra work done |

## Proposed but never tried

None of these is evidence, so none should be assumed closed: distance (Toeplitz) colourings at full size (built, waiting),
block-circulant colourings, near-miss mining inside the exact screens, local search over a family's parts, and searching for
a K8-free 281-vertex base other than Paley(281).
