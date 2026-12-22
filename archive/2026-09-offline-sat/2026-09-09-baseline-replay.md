# Verified baseline and fresh-solver replay — September 9, 2026

> **Finished** · 2026-09-09 · [September 2026: offline SAT around the 25,439 record](README.md) · [Home](../../README.md)
>
> **In short:** Verifies campaign 10's retained record as 25,439 monochromatic K8s (graph 3334326) by independent recount. Fresh CaDiCaL and Z3 replays returned SAT, but neither improved it; no new bound found.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

## Result

Campaign 10's retained record is **25,439**, not the 25,604 reference used by the first
boundary-repair pilots. This was a pre-existing fleet result, not a new result found by today's
offline experiment. **No new Ramsey lower bound or zero-K8 witness was found.**

- Graph 3334326; stage 3319575; 282 vertices; forbidden clique size 8.
- Stored timestamp: `2026-09-07 19:04:48` (database timestamp; timezone not inferred).
- Stage details: `source: EXHAUSTIVE`.
- Export: `results/g3334326-sep09.txt`, 39,621 binary edge characters.
- SHA-256: `6b81f8b0023e9ca876eac675abd258ba7e3344032892068e7316de9caf488cad`.
- Separate `clique_census` recount: **25,439**.
- The original set-based, no-pivot notebook functions independently returned
  **12,223 red + 13,216 blue = 25,439**, in 33.480 seconds.

The notebook was `~/Documents/Jupyter/Notebooks/ramsey/ramsey-clique-check.ipynb`.
Only its existing adjacency/counting function cell was executed; no notebook package-install,
database-fetch, or other top-level cells were run. The check had a 120-second alarm.

The record improves on the older reference by 165 violations (0.6444%). Comparing raw labeled
edge strings: **all 39,340 edges of the 281-vertex core are still exactly Paley(281)**, while
84 incident edges of vertex 281 differ from graph 276750. Thus this result improves the added row,
but is not evidence of escape from the frozen core. It also makes older claims that 25,604 was
the campaign incumbent obsolete; the original pilot results themselves are unchanged.

## Fresh-solver replay

Replayed the same saved 840-variable, 35,000-clause relaxation:
`results/boundary-repair-282-sep09-s42/learned.cnf`.

Commands, with five-second solver limits:

```sh
cadical -q -t 5 results/boundary-repair-282-sep09-s42/learned.cnf
z3 -dimacs -T:5 results/boundary-repair-282-sep09-s42/learned.cnf
```

Both returned SAT. No end-to-end speedup is claimed: these are one-shot replays, not the full
constraint-generation loop, and the Z3 DIMACS invocation changes its frontend/tactic as well as
starting with fresh state. Timing was not instrumented as a controlled benchmark.

Each assignment was checked against **all 35,000 clauses**, reconstructed against that trial's
original graph 276750 using its saved variable-to-edge mapping, then fully recounted:

| Solver | Clauses satisfied | Core edges flipped | Added-row edges flipped | Full mono-K8 count |
|---|---:|---:|---:|---:|
| Fresh CaDiCaL | 35,000 / 35,000 | 551 | 198 | 108,789 |
| Fresh Z3, DIMACS | 35,000 / 35,000 | 45 | 151 | 66,696 |

Neither candidate improves either reference. Both genuinely modify the old Paley core, but SAT
of a sampled constraint set is only a proposal: the unenumerated constraints still matter.
The saved replay models and reconstructed graphs are in `results/fresh-solver-replay-sep09/`.

Z3's DIMACS model omitted variables 27 and 192 even though they occur in the CNF. For this replay,
both were completed as false and the resulting **complete assignment** was explicitly verified
against every clause. This is a checked satisfying completion, not an assumption that arbitrary
values always work for omitted literals. A production-quality backend must verify completions or
request complete Boolean values through the SMT interface; it must not blindly accept a partial
model as a fully checked graph.

## Next bounded change

The next proposed offline change remains a fresh-solver option in `boundary_repair`, preserving
all learned constraints between rounds and feeding each candidate back through the exact clique
checker. A clean first comparison is fresh versus incremental Z3 using the **same** Boolean
frontend; a CaDiCaL backend is a separate factor. Use graph 3334326 as the verified baseline,
record core versus added-row changes, enforce subprocess/wall limits, and test SAT, UNSAT,
UNKNOWN, malformed/partial models, and no-overwrite output handling before longer trials.

No solver-backend code was modified in this pass. The user's five-hour usage window was 98%
consumed when checked, so this pass stayed with completed, bounded validation and replay work.
All notebook/replay processes finished. Production services were unchanged, and M1/M4 fleets
remain paused on campaign 10. No reset credit was consumed and no automatic resumption was
scheduled. The mathematical goal remains unachieved.
