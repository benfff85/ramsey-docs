# Plan

[Home](README.md) · [Status](STATUS.md) · [Results](RESULTS.md) · [Closed approaches](docs/closed-approaches.md)

**In force from 2026-12-22 to 2027-01-16.** This page holds only what applies now. The next review comes as soon as the
test below 282 ends. The [full plan of December 18](archive/plans/2026-12-18-30-day-plan.md), with its review comments and log,
is in the archive, and new log entries go in the [timeline](journal/01-timeline.md).

**The goal has not changed:** a colouring of K282 with no one-colour K8, which would prove R(8,8) ≥ 283.

## Why the plan changed on December 21

The cheap refutations ran out. At 282 vertices, solving whole families cost 1.6, then 4.3, then 73 CPU-hours per family ruled
out as the time limit rose, and the case trees passed 100. Nothing has found a zero. We
then tested whether colourings of this kind exist on fewer points at all. That gave half an answer, and a new way to rule families out.

## Now

**The aim: rule out every open family at 282, through smaller families inside them** (from December 23).
- **The idea.** If a family has a K8-free colouring, deleting one of its circles leaves a colouring of a smaller family. So an empty smaller family rules out every larger one that contains it.
- **It works.** Since December 23, 446 families at 282–286 fell this way: 127 with every proof checked, and 319 on a 5% sample. At 282 it was 147, and 81 are still open. One proof that took a single CPU-hour ruled out ten. The old case trees cost over 100 CPU-hours for one family, and in the last night they ruled out none.
- **How it runs.** Both home machines, and a rented GB10 whenever one is cheap enough, run case trees on the smaller families, those that rule out the most for the least work first. Proofs are checked at home only. The trees on the 282 families themselves are paused.
- **What to expect.** The current list has 9 smaller families left. They can reach 9 of the 81 open at 282, at a cost we are measuring again: since December 29 a new order of searches needs between a fifth and nine tenths of the CPU, depending on the family. Larger ones reach most of the rest, at a cost we do not know yet. A few
  open families contain no smaller one that we can hope to solve.
- [Report, results and safety checks](experiments/wave-3/orbit-restriction.md)

**Finished in December**
- [The test below 282](experiments/below-282.md) (December 23): with at most 100 parts, the largest colouring found has 196 vertices, and 2,048 of 49,206 families above that size had no answer. Larger families, like those open at 282, are only half answered.
- [The last pass at 283–286](experiments/wave-3/whole-family-passes.md) (December 22): one CPU-hour each for 864 families, 32 ruled out, no colourings.

[Live counts](STATUS.md#running-now)

## Next

- **The smaller families of 95 to 150 parts:** eight were chosen on December 29 from prices on 32 random cases each, about 467 CPU-hours together. Each is the way to one more family at 282.
  By January 2 seven are empty (5% sample), and the last one is next on the M4. Six of them took 525 CPU-hours on the M4 and rented machines, against prices of 323. The seventh took 156 on the M1, where the same cases need about 1.7 times the CPU. That is about 90 on the M4's scale, against a price of 84.
  Since December 31 each tree starts with a random sample of its cases, which prices the whole tree for a few percent of the work, and the order follows those prices.
- **17 more families had rough prices of 56 to 245 CPU-hours, and each got a sample of up to 1,000 cases.** Four were cheap enough to run in full. Two of those are empty, one is running on the M1 and one is queued. Most of the others would take 250 to 680 CPU-hours each, or could not be priced at all.
- **The other 72 open families at 282 are beyond the current list.** 39 of them have the multiplier −1, the kind whose samples came out most expensive. For the other 33, ten new samples come next, each on the way to a different family.
- **For the open families that contain no useful smaller one:** a better way to split cases, or case trees of their own.
- **If a smaller family has a colouring,** it rules nothing out. Its finished cases are carried over to the same circles with one more fixed point, which may be empty.

**How much a timeout tells us:** little. In families of 120 or more parts, the solver missed all nine known colourings we tested. Its refutations are not affected.

## Waiting

| Work | State | What would start it |
|---|---|---|
| Case trees at 282 | Paused since December 23, for the smaller families. A rented machine takes a parked tree only when no smaller family is free | What the smaller families leave open |
| [Distance (Toeplitz) colourings](experiments/toeplitz.md): colour depends only on \|i − j\| | Solver, checker and runner built and tested on small cases. Nothing launched | A decision, and two free workers |
| A better choice of where to split a stalled case (test P1) | Designed, not run | Families that no smaller one reaches |
| A checked proof that Paley(281) has no one-vertex extension | Paused in the backlog. About 260 CPU-hours of solving again, plus a 5% check. It would back up a result the search already uses | A decision |
| Second passes at 287–300 | Not started | Spare capacity |

## Rules in force

**What counts**
- A family is ruled out only by a proof that a separate checker has verified, at home.
- A case tree is certified on a random 5% sample of its proofs, together with a full check that its cases cover everything.
  We always write “certified (5% sample)”. One exception: small trees on the smaller families, up to 10 CPU-hours, get every proof checked, because each can rule out many families.
- A proof that is unexpectedly rejected stops its queue until we understand why.

**If a zero turns up**
- **On 282 or more vertices:** stop everything, save the files, recount with four independent programs, and tell the owner.
  Nothing is made public until it is verified.
- **On fewer than 282, outside a control run:** save it, recount it, record it. The work goes on.
- **Before calling a distance colouring new:** recount it, rule out pieces of Paley(281) and their colour swaps, and rule out
  sequences already tested.

**Money and machines**
- Rented machines cost at most $0.03 an hour each, all included, and $9 in total. Credit is never topped up. Proof checks run
  at home only.
- Heavy temporary files go to the external drive, never to the M4's internal disk.
- The M4 runs 16 solver jobs. More brings nothing: 14, 18 and 22 deliver the same work.
- Speed is measured in CPU time, with the alternatives run in turns and the baseline measured again alongside.

**Working**
- Experiments never touch the application code.
- A running script is never edited.
- Before a new screen, remove families that are copies of others, and those that follow by restriction from a solved one.

## Decisions so far

| Date | Decision |
|---|---|
| 2026-12-25 | Rented machines: total raised from $5 to $9, the rest of the credit, price ceiling unchanged. They work on the smaller families, and may lose about 5 minutes of work at most when one disappears |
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
