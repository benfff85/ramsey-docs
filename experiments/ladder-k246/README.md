# The repair ladder: a K8-free K246

[Experiments](../README.md) · [The colouring](../../data/k246.txt) · [Results and evidence](../../RESULTS.md)

**The question.** Paley(281) cannot be extended. Can a *different* K8-free colouring be grown to 282 points?

**The idea.** Start from Mathon's colouring of 204 points, which does not even contain a one-colour K7. Copy one of its points, and
repair the few one-colour K8s this creates by recolouring lines. Repeat.

**The answer.** It works up to **246 points**, and then the construction is full.

| Points | Reached | |
|---:|---|---|
| 202 to 241 | by November 21, 2026 | One point at a time |
| 242, 243, 244 | November 22, 25 and 29 | Each step took 5 to 6 times longer than the last |
| **246** | November 29 | Two points at once: Mathon's special opposite pair |
| 245 (next attempt) | Stalled at 9 one-colour K8 | |
| 247 | Stalled at 14 | |

We know of no larger K8-free colouring that is not a piece of Paley(281). It is not a new bound, since Paley(281) is larger.

## Why it cannot reach 282

Every added point is of one of a few kinds, and each kind runs out: points that lean strongly to one colour must be joined to each other
in the other colour, so at most seven of each fit. Together the kinds allow about 35 to 40 added points. Reaching 282 needs 78.
A new kind of point, or another starting colouring, would be needed.

## What we learned

- **The lowest counts were traps.** 85% of the late attempts, and every one below about 100 conflicts, was held by one rigid
  clique that no cheap change could break ([the dead basin](dead-basin.md)).
- **Judge a state by what its conflicts would cost to remove,** not by how many it has.
- **Good starting points matter more than long searches,** by a factor of 5 to 10.

Retired on 2026-12-18. The best counts had not moved since December 5.

## Reports

| Page | Dates | In short |
|---|---|---|
| [Ladder colourings as hints for the SAT solver](colourings-as-hints.md) | 2026‑11‑12 | Ladder colourings as SAT hints at orders 198-206 found nothing: every probe was refuted or timed out at 60-600 s. Relabellings and order-196 sources remain untried. |
| [Ladder notebook, November 2026](notebook-2026-11.md) | 2026‑11‑21<br>to 2026‑11‑29 | Full dated notebook of the repair engine and ladders, climbing from K202 to K246 colourings. Records the K244 zero (11-29 01:29Z) and K246 zero (22:39Z), each checked by several counters. |
| [Repair ladder: results, method and tools](repair-ladder.md) | 2026‑11‑21<br>to 2026‑12‑18 | The full report on the ladder. K246 has no one-colour K8; K245 stalled at 9 and K247 at 14 in later attempts. The last searches were retired on 2026-12-18. |
| [Breakout weights on ladder states: no transfer](breakout-weights-on-ladder-states.md) | 2026‑11‑30 | Breakout-weight search (symcw) on ordinary ladder states: no transfer. It ends 2-3x higher than repair's tries from the same starts, e.g. 341 versus 173, and stalls where deep descent reaches 0. |
| [The dead basin: why low counts were traps](dead-basin.md) | 2026‑11‑30<br>to 2026‑12‑05 | Rung-245 states under ~100 conflicts were trapped by a full blue K7 class; guards and polishing cut the viable frontier from 104 to 48. |
| [What if the ladder were forced to 282?](growth-to-282.md) | 2026‑11‑30 | Conflicts grew super-linearly, 255 at 247 to 2,874 at 251; extrapolated to 282 they land far above Paley(281)+1's 24,927 mono K8, so not a better fleet seed. |
| [Adding symmetric groups of vertices](symmetric-extras.md) | 2026‑11‑30 | Symmetric orbit extras on the c204 core: single large orbits stall far from zero. An order-3 weighted orbit ladder reached K234 with 30 extras, versus the plain ladder's 42 extras. |
| [Breakout weights: no gain](breakout-weights.md) | 2026‑12‑04<br>to 2026‑12‑05 | Breakout weights gave no gain on three viable plateaus at 9, 10 and 48 conflicts across three settings; exact SAT found no zero differing only inside any 120-vertex window. |
| [Speeding up the repair engine](repair-speedups.md) | 2026‑12‑04 | Branch-free compress and a guard index sped up repair.rs 1.09-1.22x with byte-identical output on six recorded oracle runs; deployed to M4 and M1 on 2026-12-04. |
