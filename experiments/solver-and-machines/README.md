# The solver and the machines

[Experiments](../README.md) · [Known traps](../../docs/known-traps.md) · [Tools](../../journal/05-tools.md)

**The question.** What makes an exact search faster or cheaper without weakening its answers? Every change here had to give identical
answers on families whose result is known.

## What helped

| Change | Effect |
|---|---|
| Checking for one-colour K8s *inside* the solver, on partial colourings ([the solver](solver.md)) | About 10 times faster |
| Symmetry breaking in every case | Families of 70 to 200 parts became solvable at all |
| Adding every symmetry of the family, not only the obvious ones | Up to 3 times faster on hard cases |
| [One retry with a new seed](../wave-3/parked-tree-tests.md) before splitting a stalled case | 48% and 24% less CPU on two whole trees |
| A faster clique test (December 17) | 24.5% less CPU |
| Up to four conflict rules at a time ([tests 1](clauses-per-conflict-1.md) [to 4](clauses-per-conflict-4.md)), in the older solver | About 1.4 times faster, up to 7.7 on some families |

## What did not

| Change | Result |
|---|---|
| [Other CaDiCaL settings](solver-settings-ab.md) for refuting | At best 15% faster, and the preset for unsolvable problems lost the control colouring |
| [Starting from an earlier run's rules](warm-starts.md) | 4%, within the noise |
| More than 14 to 18 solver processes on the M4 Max ([lane sweep](lane-sweep.md)) | Same total work |
| The GB10's graphics processor ([benchmarks](rented-compute-benchmarks.md)) | Each check is too short to be worth sending over |

## Renting

- **Small modern machines win.** An NVIDIA GB10 at $0.03 to $0.08 an hour does the work of about 16 M4 Max cores. Desktop Ryzens come next.
- **Large servers often disappoint.** Without enough memory channels they collapse beyond about 100 processes.
- **Benchmark scores do not predict this solver.** We time the same 16 small cases on every new machine.
- Nothing computed on a rented machine is trusted. Its proofs are checked at home.

## Reports

| Page | Dates | In short |
|---|---|---|
| [Clauses per conflict, test 1: 1, 4 and 16](clauses-per-conflict-1.md) | 2026‑10‑30 | A/B of perm_sat_multi at K=1, 4, 16 on 20 Cayley families, 300 s. K=4 ran 1.41x and K=16 1.52x faster on the 10 that completed; no timeout finished at any K. |
| [Clauses per conflict, test 2: 1 against 4](clauses-per-conflict-2.md) | 2026‑10‑30 | K=1 vs K=4 on 30 m=83 timeouts: K=4 completed 11 to 6, median 7.7x faster where both finished. Five K=4 certificates, all zero-free, included one K=1 cannot finish. |
| [Clauses per conflict, test 3: 4, 8 and 16](clauses-per-conflict-3.md) | 2026‑10‑30 | K=4 against K=8 and K=16 on 30 m=85 families. K=8 ran 0.89x and K=16 0.78x of K=4's speed where both finished; K=16 lost one family. K=4 stays. |
| [Clauses per conflict, test 4: 2, 3, 4 and 6](clauses-per-conflict-4.md) | 2026‑10‑30 | K=2, 3, 4, 6 on 30 m=83 families to place the optimum. Certificates per core-hour were 4.51, 5.66, 5.81 and 4.48. K=4 stays. |
| [How long a limit pays: 40 stalled families](time-limit-probe.md) | 2026‑10‑31 | K=4 probe on 40 families that timed out at K=1: 8 of 40 (20%) completed, all by 292 s, none after. This sets a 300 s limit for the K=4 pass over 13,536 families. |
| [The solver: perm_sat_up](solver.md) | 2026‑11‑11<br>to 2026‑12‑17 | perm_sat_up puts clique checks inside the CaDiCaL search, about 10x faster than perm_sat_multi on completing families. Adds lex symmetry breaking and a 12-17 CPU cut of 24.5%. |
| [Solver settings compared](solver-settings-ab.md) | 2026‑12‑07<br>to 2026‑12‑08 | Solver A/B on lex families: no setting reached 1.3x faster, so base kept. len16 0.85x CPU, one closure lost; unsat 1.12x slower, nine lost; labelling shifts CPU up to 6.4x. |
| [Warm starts from an earlier run’s clauses](warm-starts.md) | 2026‑12‑07 | Preloading a certificate saved about 4% CPU, within noise, so the 24 h tier starts from scratch. The PERM_UP_PRELOAD option stays available, tested and certifying. |
| [Renting desktop CPUs: the $1 trial](rented-pc-trial.md) | 2026‑12‑11<br>to 2026‑12‑12 | Vast.ai SSH trial, $1.00 total: seven parked cube trees closed, each passing a 5% sample check at home. Per-lane speed, not benchmark score, decided value; big hosts are capped by memory channels. |
| [Rented machines compared](rented-compute-benchmarks.md) | 2026‑12‑16<br>to 2026‑12‑17 | The same 16 solves timed on two Macs and three kinds of rented machine, plus CPU and GPU tests on the NVIDIA GB10. A GB10 does the work of about 16 M4 Max cores for about $0.08 an hour; its GPU does not help the solver. |
| [Worker count on the M4: 18 against 14](worker-count-trial.md) | 2026‑12‑17<br>to 2026‑12‑18 | M4 trial of fewer exact-search workers. After 11.9 h, 20 workers were kept permanently: subtrees per hour rose 23% to 1,469 and CPU per timeout rose to 23.7 s. |
| [The rented GB10 queue](gb10-queue.md) **(live)** | 2026‑12‑18<br>to 2026‑12‑22 | The controller that rents GB10 machines at no more than $0.03 an hour each and $5 in total, for stalled trees and whole-family passes. Every result is checked at home. |
| [Lane sweep on the M4: 14, 18 and 22](lane-sweep.md) | 2026‑12‑20 | ABCCBA sweep on identical cubes: 14, 18 and 22 solver lanes deliver 21.8, 22.2 and 21.8 M4 lanes of work, flat within about 4%, so the M4 stays at 18. |
