# M4 Max worker trial, December 17, 2026

Can fewer workers finish more of the 282-vertex search in a day? The M4 has 16 cores.
The solver uses elapsed time for its 30-second limit. When workers compete for cores,
a case can reach that limit and split after much less than 30 seconds of computation.
Fewer simultaneous cases could reduce splitting, but they could also reduce throughput.

| Work on the M4 | Before | Trial target |
|---|---:|---:|
| Exact search at 282 | 18 | 14 |
| Historical proof recovery | 4 | 4 |
| Extension and repair | 4 | 2 |
| Total configured workers | 26 | 20 |

These counts exclude controllers and short-lived helpers. The M1 continues unchanged.

## Transition

The exact search resumed at 19:56 UTC on December 17 with 3, 3, 4 and 4 lanes.
Three runners checkpointed. All 1,856 previously completed nodes on those trees
matched their saved records, including 701 closed leaves and 1,155 splits.
The solver retried the 14 interrupted cases. The fourth runner continued on four lanes.
The solver binary, the 30-second limit, the tree budgets and proof checks stayed the same.

Repair slots A2 and K1 finish their existing ladders before retiring. B1 continues at
245 vertices and J1 at 247. The 24-hour comparison starts when both retiring ladders
have exited, all four tree widths match and the proof queue has four active jobs
with no failures. A minute-by-minute log records the transition and any interruptions.
The original configuration returns after the measurement, subject to safety checks.
Active trees keep their current width until their next launch. The December 20
review will consider any permanent change to the repair allocation.

## Baseline and comparison

Both windows end at 19:56 UTC on December 17. The last 16 hours use the same
exact-search binary as the trial. The full day includes the earlier binary and
the rollout. Solver experiments also shared the machine during parts of the baseline.

| M4 measure | Previous 24 hours | Last 16 hours |
|---|---:|---:|
| Completed depth-10 subtrees | 29,309 | 20,552 |
| Subtrees per elapsed hour | 1,221.21 | 1,284.50 |
| Subtrees per solver CPU-hour | 117.63 | 124.37 |
| Median CPU-seconds per timeout | 18.31 | 18.15 |
| Cases that split | 33.62% | 31.54% |
| Families passing partition and 5% sample checks | 16 | 12 |
| Trees parked | 24 | 16 |
| Proof archives recovered | 268 | 189 |
| Repair ladders started | 22 | 14 |

Count a depth-10 subtree once its last descendant closes, including a direct
closure at depth 10. This avoids rewarding a strategy just for creating more
leaves. Count logged CPU time on both successful and timed-out cases.
Family and parking events use the runner log's minute timestamps. A sampled
tree still needs every leaf checked for a full certification. Recovered archives
belong to a separate replay.

Compare subtrees per elapsed hour first, then cost per subtree, completed families,
parking, recovery and repair activity. Different trees vary in difficulty. A larger
CPU allowance per timeout alone cannot establish a speedup. This trial changes
two worker counts together and cannot isolate their individual effects.
