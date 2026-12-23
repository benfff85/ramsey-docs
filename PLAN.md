# Plan

[Home](README.md) · [Status](STATUS.md) · [Results](RESULTS.md) · [Closed approaches](docs/closed-approaches.md)

**In force from 2026-12-22 to 2027-01-16.** This page holds only what applies now. The next review comes as soon as the
test below 282 ends. The [full plan of December 18](archive/plans/2026-12-18-30-day-plan.md), with its review comments and log,
is in the archive, and new log entries go in the [timeline](journal/01-timeline.md).

**The goal has not changed:** a colouring of K282 with no one-colour K8, which would prove R(8,8) ≥ 283.

## Why the plan changed on December 21

The cheap refutations ran out. At 282 vertices, solving whole families cost 1.6, then 4.3, then 73 CPU-hours per family ruled
out as the time limit rose, and the case trees passed 100. Nothing has found a zero. So before spending more on the 217
families still open at 282, we ask whether colourings of this kind can exist there at all.

## Now

**The test below 282 is finished** (December 23). [Results](experiments/below-282.md)
- **Families with at most 100 parts:** colourings stop at 196 vertices. 2,181 of 60,839 families have one. From 200 vertices up, 46,144 are proved to have none and 1,935 ran out of time.
- **Larger families, like the open ones at 282:** only half answered. In a sample of 3,644, seven have a colouring, the largest on 187 vertices, and 56% ran out of time.

**Ruling out the open families at 282 through smaller ones** (from December 23). If a family has a K8-free colouring, deleting one of its circles leaves a colouring of a smaller family. So an
empty smaller family rules out every larger one that contains it. 17 families fell this way at once, one of them at 282. About 110 smaller families would cover 198 of the other 216. Solving them
whole fails, but deep case trees work: the first took one CPU-hour and ruled out ten families. The M4 runs these trees, the smallest first. [Report](experiments/wave-3/orbit-restriction.md)

The M1 goes on with case trees at 282. The M4's trees are paused.

The last pass at 283–286 ended on December 22: one CPU-hour each for 864 families, 32 ruled out, no colourings.
[Report](experiments/wave-3/whole-family-passes.md)

[Live counts](STATUS.md#running-now)

## Next: the review

The test has ended, and the review is due on December 23. It decides whether a trial with a longer time limit makes sense. This is a
proposal for how to read them, not a decision:

| If the test shows | Then |
|---|---|
| A colouring near 270–281 that is not a piece of Paley(281) | Try at once to extend it to 282 |
| Colourings that stop well below 282 | Stop the 282 trees, and publish the list of open families as the result |
| Something in between, or mostly timeouts | Consider a trial with much longer limits, a better way to split stalled trees, or distance colourings, before any more work on the 282 trees |

**How much a timeout tells us:** little. In families of 120 or more parts, the solver missed all nine known colourings
we tested, and 185 of the 217 open families at 282 are that large. Its refutations are not affected.

## Waiting

| Work | State | What would start it |
|---|---|---|
| Case trees at 282 | Paused on the M4 since December 23, for the smaller families. The M1 goes on | What the smaller families leave open |
| [Distance (Toeplitz) colourings](experiments/toeplitz.md): colour depends only on \|i − j\| | Solver, checker and runner built and tested on small cases. Nothing launched | A decision, and two free workers |
| A better choice of where to split a stalled case (test P1) | Designed, not run | The review |
| A checked proof that Paley(281) has no one-vertex extension | Paused in the backlog. About 260 CPU-hours of solving again, plus a 5% check. It would back up a result the search already uses | A decision |
| Second passes at 287–300 | Not started | Spare capacity |

## Rules in force

**What counts**
- A family is ruled out only by a proof that a separate checker has verified, at home.
- A case tree is certified on a random 5% sample of its proofs, together with a full check that its cases cover everything.
  We always write “certified (5% sample)”. No more full checks of trees are planned.
- A proof that is unexpectedly rejected stops its queue until we understand why.

**If a zero turns up**
- **On 282 or more vertices:** stop everything, save the files, recount with four independent programs, and tell the owner.
  Nothing is made public until it is verified.
- **On fewer than 282, outside a control run:** save it, recount it, record it. The work goes on.
- **Before calling a distance colouring new:** recount it, rule out pieces of Paley(281) and their colour swaps, and rule out
  sequences already tested.

**Money and machines**
- Rented machines cost at most $0.03 an hour each, all included, and $5 in total. Credit is never topped up. Proof checks run
  at home only.
- Heavy temporary files go to the external drive, never to the M4's internal disk.
- The M4 runs 18 solver jobs. More brings nothing: 14, 18 and 22 deliver the same work.
- Speed is measured in CPU time, with the alternatives run in turns and the baseline measured again alongside.

**Working**
- Experiments never touch the application code.
- A running script is never edited.
- Before a new screen, remove families that are copies of others, and those that follow by restriction from a solved one.

## Decisions so far

| Date | Decision |
|---|---|
| 2026-12-23 | The aim is to rule out every open family at 282. The smaller families inside them come first, and the trees wait |
| 2026-12-22 | After the test below 282, idle machines work on the 282 families until the review: 58 without a tree, then the parked ones |
| 2026-12-22 | The pass at 283–286 is finished before the rest of the test below 282. The M4 does it alone, and the rented machines get the short solves, because they come and go |
| 2026-12-22 | 300 CPU-seconds for every family in the test below 282. Then look at the results before any longer trial |
| 2026-12-21 | After the last pass, all machines go to families below 282. The M1 started at once |
| 2026-12-21 | A 5% sample of proofs is enough. The remaining full checks and the replay of November's proofs are dropped |
| 2026-12-21 | The certificate for the unrestricted Paley case stays in the backlog, paused |
| 2026-12-21 | Rented machines: total raised from $3 to $5, price ceiling unchanged at $0.03 an hour |
| 2026-12-20 | Whole-family solves come before case trees for every open family |
| 2026-12-19 | A stalled case is retried once with a new seed before it is split. This cut the CPU of two test trees by 48% and 24% |
| 2026-12-18 | The repair ladder is retired. It cannot reach 282 |
| 2026-12-18 | The plan was adopted, replacing [plan v5](archive/plans/2026-12-07-plan-v5.md) |

## Not in this plan

- Complete cyclic families (every colouring invariant under one rotation) at 282 and above. Even Paley(281) was not found in its
  own complete family within 6 hours.
- The field families on GF(17²) and GF(19²), which would take thousands of core-hours and look hopeless.
- New features for the ladder or for the old local-search application.
