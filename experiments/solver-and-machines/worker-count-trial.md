# M4 Max worker trial, December 17, 2026

> **Finished** · 2026-12-17 to 2026-12-18 · [The solver and the machines](README.md) · [Home](../../README.md)
>
> **In short:** M4 trial of fewer exact-search workers. After 11.9 h, 20 workers were kept permanently: subtrees per hour rose 23% to 1,469 and CPU per timeout rose to 23.7 s.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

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

## Change on December 18: no second baseline

The trial now ends at its planned end, 22:21 UTC on December 18, with no 24-hour return to 26 workers. The owner made
this call after the first 5.6 hours, which looked decisive.

**Decision rule at the end.** `monitor_end.py` measures the full trial day with `compare.window()`:
- **At least 1,520 completed subtrees per elapsed hour:** the trial settings stay. 1,520 is above every 4-hour
  window in the two baseline days.
- **Below that:** the original settings are restored, exactly as `monitor.py` would have done.

The verdict and both measurements go to `decision.json`.

**Evidence when the change was made (04:00 UTC):**

| Measure | Trial, first 5.65 h | 4-hour windows, Dec 15 19:56 → Dec 17 19:56 |
|---|---:|---:|
| Subtrees per elapsed hour | 1,597.9 | 849 to 1,522.5 (mean 1,190) |
| Solver CPU going to the search | the same, about 10.4 cores | |
| Median CPU-seconds per timeout | 23.7 | 18.3 |
| Cases that split | 27% | about 35% |

**How the observers changed hands:**
- The original observer, `monitor.py record` (pid 70345), was stopped at 04:00:51 UTC.
- `monitor_end.py` took over the same lock, pid file, samples and log.
- While it runs it holds `monitor.lock`. If `launch.py` restarts `monitor.py`, the restart fails at the lock instead
  of restoring the settings after the window.
- Stop `monitor_end.py` only after the permanent worker count is configured.

**What this changes in the analysis:**
- Without a second baseline, the comparison rests on the earlier baseline alone.
- Later trees tend to be harder, and that bias works against the trial.

## Decided early on December 18: 20 workers kept

At 10:18 UTC (5:18 AM ET) the owner ended the trial 11.9 hours in and kept the 20-worker setting permanently. Claude
concurred. The 1,520-per-hour rule above was dropped before it fired, because it compared the trial against easier
work.

**Why the rule had to go.** The queue hands out the easiest families first:
- families started in the 48 h baseline needed a median 26.2 CPU-h by triage estimate (range 22.2–29.4);
- families started during the trial needed a median 30.8 (range 29.7–32.1), and the newest were the hardest.

Two hard hours (893 and 381 subtrees) pulled the running rate to 1,506 per hour at 09:26 UTC. The solver kept
10.6–10.7 cores busy throughout, so the slowdown was the work, not a fault. At 22:21 UTC the rule would probably
have restored 26 workers on that biased comparison.

**Measured over 22:21:34 → 10:17:47 UTC (`decision.json` has every hour):**

| Measure | Trial, 11.9 h | Baseline (48 h before 12-17 19:56) |
|---|---:|---:|
| Subtrees per elapsed hour | 1,469 (+23%) | 1,190 (4-h windows 849–1,522) |
| Solver CPU | 10.5 cores | 10.4 cores |
| Median CPU-seconds per timeout | 23.7 (every hour 23.5–24.0) | 18.5 |
| Cases that split | 25% (single hours 17–36%) | 34% |
| Families finished / parked per day | about 24 / 15 | 14 / 22 |

CPU per timeout is the mechanism the trial set out to change: the 30 s limit is wall-clock time, so fewer workers
give each piece more CPU before it splits. It held every hour regardless of the work mix. The size of the
throughput gain is not pinned down; about +25–40% fits the data once the harder work is allowed for.

**What was done:**
- `monitor_end.py` (pid 42832) stopped at 10:18 UTC, so nothing acts at 22:21 UTC.
- The settings stay as they are: the flag `a3/M4-20-TRIAL` (widths 3/3/4/4), `slots.trial` (A2 and K1 off) and
  `launcher.trial`.
- The flag now ends with a `PERMANENT` line. `setup.restore()` checks the flag's last line and refuses it, so a
  restarted `monitor.py` (through `launch.py`) cannot restore 26 workers either.
- To revert, do it by hand: remove the flag and put back `slots.before` and `launcher.before`.
- `decision.json` holds the record.

**Lesson for later A/B tests on this queue:** a fixed rate bar against earlier days is biased whenever the queue is
ordered by difficulty. Compare within triage bands, or alternate settings on the same trees.
