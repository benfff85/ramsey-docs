# Ruling out families by a smaller family inside them (from 2026-12-23)

> **Live page** · 2026-12-23 · [Wave 3: the main search at 282–286](README.md) · [Home](../../README.md)
>
> **In short:** An empty smaller family rules out every larger one that contains it. 17 open families at 282-286 fell at once, and one tree of 1 CPU-hour ruled out 10 more. Case trees on 56 smaller families are running.

**In short.** Each open family is made of several circles of points that turn together. If it had a K8-free colouring, deleting one circle would leave a K8-free colouring of a
smaller family. So one proof that a smaller family is empty rules out every larger family that contains it. The smaller families are still hard to solve whole, but they
fall to case trees that start with a deep split. The open families at 282 mostly do not.

## Results so far

| Smaller family | Points | Parts | Outcome | CPU-hours | Open families ruled out (at 282) |
|---|---:|---:|---|---:|---:|
| 12 already settled in the [test below 282](../below-282.md) | 140–182 | 57–81 | Empty; solved again with proofs, all checked | under 1 | 18 (2) |
| `y200_200_a149` | 200 | 63 | Empty; every proof checked | 1.0 | 12 (4) |
| `y280_140-56_a69` | 196 | 87 | Empty; 5% of the proofs checked | 44.3 | 6 (2), as certified (5% sample) |
| `y200_200_a151` | 200 | 64 | Empty; every proof checked | 3.4 | 12 (4) |
| `y420_140-60_a349` | 200 | 85 | Empty; every proof checked | 4.8 | 10 (4) |
| `y200_200_a101` | 200 | 75 | Empty; every proof checked (6.4 hours on 6 jobs) | 33.2 | 19 (7) |
| `y220_220_a131` | 220 | 68 | Empty; 5% of the proofs checked | 20.2 | 23 (5), as certified (5% sample) |
| `y420_140-60_a71` | 200 | 88 | Empty; 5% of the proofs checked | 16.6 | 6 (2), as certified (5% sample) |
| `y240_240_a169` | 240 | 68 | Empty; 5% of the proofs checked | 31.9 | 12 (4), as certified (5% sample) |
| `y220_220_a199` | 220 | 65 | Empty; 5% of the proofs checked | 21.2 | 16 (3), as certified (5% sample) |
| `y240_240_a199` | 240 | 71 | Empty; 5% of the proofs checked | 63.9 | 12 (4), as certified (5% sample) |
| `y240_240_a209` | 240 | 71 | Empty; 5% of the proofs checked | 40.5 | 12 (4), as certified (5% sample) |
| `y196_196_f1_a97` | 197 | 75 | Empty; 5% of the proofs checked. The same circle *without* the fixed point has a colouring | 10.6 | 24 (8), as certified (5% sample) |
| `y420_140-60_a211` | 200 | 91 | Empty; 5% of the proofs checked | 19.9 | 6 (2), as certified (5% sample) |
| `y175_175-35_a76` | 210 | 82 | Empty; every proof checked | 0.6 | 3 (1) |
| `y175_175-35_a99` | 210 | 83 | Empty; every proof checked | 0.6 | 3 (1) |
| `y240_120-80_a89` | 200 | 87 | Empty; 5% of the proofs checked | 15.9 | 1 (1), as certified (5% sample) |
| `y240_120-80_a209` | 200 | 89 | Empty; 5% of the proofs checked | 18.4 | 2 (1), as certified (5% sample) |
| `y180_180-20_a89` | 200 | 88 | Empty; 5% of the proofs checked | 10.3 | 2 (1), as certified (5% sample) |
| `y420_140-60_a209` | 200 | 88 | Empty; every proof checked | 6.2 | 9 (4) |
| `y372_124-93_a61` | 217 | 94 | Empty; 5% of the proofs checked | 13.8 | 2 (1), as certified (5% sample) |
| `y280_140-56_a71` | 196 | 93 | Empty; 5% of the proofs checked | 31.2 | 6 (2), as certified (5% sample) |
| `y240_240_a151` | 240 | 69 | Empty; 5% of the proofs checked | 65.8 | 9 (3), as certified (5% sample) |
| `y360_180-40_a269` | 220 | 93 | Empty; 5% of the proofs checked | 17.0 | 3 (1), as certified (5% sample) |
| `y240_240_a191` | 240 | 74 | Empty; 5% of the proofs checked | 65.3 | 9 (3), as certified (5% sample) |
| `y210_210_a169` | 210 | 71 | Empty; 5% of the proofs checked | 22.9 | 5 (1), as certified (5% sample) |
| `y217_217_a92` | 217 | 63 | Empty; 5% of the proofs checked | 21.8 | 2 (1), as certified (5% sample) |
| `y220_220_f1_a109` | 221 | 84 | Empty; every proof checked. The same circle *without* the fixed point has a colouring | 55.9, after 174.2 on the bare circle | 26 (9) |
| `y210_210_f1_a139` | 211 | 72 | Empty; every proof checked | 7.3, after 43.6 on the bare circle | 9 (3) |
| `y235_235_a189` | 235 | 71 | Empty; 5% of the proofs checked | 118.0 | 10 (2), as certified (5% sample) |
| `y248_248_f1_a187` | 249 | 79 | Empty; 5% of the proofs checked | 15.2, after 4.9 on the bare circle | 2 (1), as certified (5% sample) |
| `y240_240_f1_a161` | 241 | 82 | Empty; 5% of the proofs checked | 60.0 | 12 (4), as certified (5% sample) |
| `y280_140-56_a211` | 196 | 92 | Empty; 5% of the proofs checked | 50.2 | 6 (2), as certified (5% sample) |
| `y245_245_f1_a146` | 246 | 75 | Empty; 5% of the proofs checked | 40.1, after 7.2 on the bare circle | 6 (2), as certified (5% sample) |
| `y224_224_f1_a111` | 225 | 85 | Empty; 5% of the proofs checked | 78.5, after 4.9 on the bare circle | 9 (3), as certified (5% sample) |
| `y280_140-56_f1_a209` | 197 | 90 | Empty; 5% of the proofs checked | 71.2 | 3 (1), as certified (5% sample) |
| `y252_252_f1_a197` | 253 | 75 | Empty; 5% of the proofs checked | 21.6, after 7.1 on the bare circle | 6 (2), as certified (5% sample) |
| `y252_252_f1_a181` | 253 | 76 | Empty; 5% of the proofs checked | 31.9, after 6.6 on the bare circle | 6 (2), as certified (5% sample) |
| `y260_260_f1_a181` | 261 | 77 | Empty; 5% of the proofs checked | 41.3 | 6 (2), as certified (5% sample) |
| `y840_140-120_f1_a139` | 261 | 119 | Empty; every proof checked | 6.9 | 3 (1) |
| `y560_140-112_f1_a489` | 253 | 104 | Empty; 5% of the proofs checked | 25.2 | 3 (1), as certified (5% sample) |
| `y248_248_f1_a63` | 249 | 80 | Empty; 5% of the proofs checked | 21.0 | 3 (1), as certified (5% sample) |
| `y840_140-120_f1_a559` | 261 | 124 | Empty; 5% of the proofs checked | 17.5 | 3 (1), as certified (5% sample) |
| `y336_168-112_f1_a281` | 281 | 157 | Empty; every proof checked | 8.8 | 3 (1) |
| `y560_140-112_f1_a209` | 253 | 106 | Empty; 5% of the proofs checked | 32.5 | 3 (1), as certified (5% sample) |
| `y480_160-60_f1_a401` | 221 | 103 | Empty; 5% of the proofs checked | 79.1 | 3 (1), as certified (5% sample) |
| `y240_240_f1_a119` | 241 | 91 | Empty; 5% of the proofs checked | 348.4 | 12 (4), as certified (5% sample) |
| `y260_260_f1_a209` | 261 | 81 | Empty; 5% of the proofs checked | 29.9 | 6 (2), as certified (5% sample) |
| `y186_186-93_f1_a61` | 280 | 144 | Empty; 5% of the proofs checked | 21.9 | 2 (1), as certified (5% sample) |
| `y420_140-60_f1_a139` | 201 | 104 | Empty; 5% of the proofs checked | 126.3 | 6 (2), as certified (5% sample) |
| `y372_124-93_f1_a185` | 218 | 111 | Empty; 5% of the proofs checked | 55.0 | 1 (1), as certified (5% sample) |
| `y336_168-112_f1_a85` | 281 | 135 | Empty; 5% of the proofs checked | 40.4 | 3 (1), as certified (5% sample) |
| `y360_180-40_f1_a91` | 221 | 98 | Empty; 5% of the proofs checked | 153.4 | 3 (1), as certified (5% sample) |
| `y420_140-105-35_f1_a139` | 281 | 179 | Empty; 5% of the proofs checked | 221.6 | 3 (1), as certified (5% sample) |
| `y280_140-56_f1_a139` | 197 | 108 | Empty; 5% of the proofs checked | 53.6 | 6 (2), as certified (5% sample) |
| `y360_180-40_f1_a271` | 221 | 99 | Empty; 5% of the proofs checked | 169.4 | 3 (1), as certified (5% sample) |
| `y188_188-47_a93` | 235 | 118 | Empty; 5% of the proofs checked | 17.9 | 3 (1), as certified (5% sample) |
| `y480_160-120_f1_a79` | 281 | 124 | Empty; 5% of the proofs checked | 49.5 | 3 (1), as certified (5% sample) |
| `y560_140-112_f1_a279` | 253 | 129 | Empty; 5% of the proofs checked | 53.6 | 3 (1), as certified (5% sample) |
| `y840_140-120_f1_a701` | 261 | 128 | Empty; 5% of the proofs checked | 49.1 | 3 (1), as certified (5% sample) |
| `y525_175-105_f1_a449` | 281 | 105 | Empty; 5% of the proofs checked | 85.2 | 3 (1), as certified (5% sample) |
| `y336_112-84_f1_a223` | 197 | 102 | Empty; 5% of the proofs checked | 40.8 | 1 (1), as certified (5% sample) |
| `y525_175-105_f1_a76` | 281 | 104 | Empty; 5% of the proofs checked | 107.9 | 3 (1), as certified (5% sample) |
| `y248_248_f1_a123` | 249 | 94 | Empty; 5% of the proofs checked | 235.9 | 4 (2), as certified (5% sample) |
| `y480_160-60_f1_a319` | 221 | 114 | Empty; 5% of the proofs checked | 353.7 | 3 (1), as certified (5% sample) |
| `y840_140-84-56_f1_a559` | 281 | 175 | Empty; 5% of the proofs checked | 308.7 | 3 (1), as certified (5% sample) |
| `y525_175-105_f1_a274` | 281 | 106 | Empty; 5% of the proofs checked | 98.1 | 3 (1), as certified (5% sample) |
| `y372_124-93_f1_a247` | 218 | 111 | Empty; 5% of the proofs checked | 188 | 1 (1), as certified (5% sample) |
| `y282_141-94_a187` | 235 | 118 | Empty; 5% of the proofs checked | 191 | 1 (1), as certified (5% sample) |
| `y720_180-80_f1_a361` | 261 | 142 | Empty; 5% of the proofs checked | 156 | 1 (1), as certified (5% sample) |
| `y196_196_a97` | 196 | 74 | **Has a K8-free colouring** (recounted) | 7.8 | none |
| `y220_220_a109` | 220 | 83 | **Has a K8-free colouring** (counted by two programs) | 174.2 | none |

**So far (January 2, 12:01 UTC), 446 families at 282–286 rest on a smaller one: 127 with every proof checked, 319 certified on a 5% sample.** At 282 it is 147: 41 and 106. That leaves 81 open at 282, from 217 on December 22.

**In the first day, 70 open families at 282–286 were ruled out this way: 47 with every proof checked, 23 certified on a 5% sample.** At 282 it was 16: 9 and 7. The 23 rested on two trees,
`y280_140-56_a69` and `y200_200_a101` (since checked in full). That left 201 open at 282. Five more at 282, already certified on a sample of their own trees, now have a full proof through a smaller family. The trees took about 95 CPU-hours of solving, the one that found a colouring included: 1.8 for each of the 53 families they ruled out, or 6.3 for each of the 15 at 282. Checking the proofs is extra. ([Ledger](../../ledgers/implied-fixedpoint-all.tsv))

**What is left.** Families at 282 that smaller ones on 190 points or more could still cover, as of the morning of 12-23 (greedy cover of the 216 then open):

| Largest size allowed (parts) | Smaller families needed | Open families covered |
|---:|---:|---:|
| 90 | 26 | 82 |
| 110 | 53 | 132 |
| 130 | 90 | 175 |
| 150 | 111 | 198 |

The first list, up to 95 parts, had 56 smaller families that reached 108 open families at 282. Both home machines work through it, and since December 25 two rented GB10s as well. Every family left on it was priced on 20 random cases (`price.tsv`), and the
cheapest per open family goes first. On December 24 the 28 then left were priced at about 2,200 CPU-hours in all: a few for the cheapest, over 100 for each family ruled out by the dearest.

**A colouring on 220 points (December 25).** One circle of 220 points with multiplier 109 has a K8-free colouring, in which every distance around the circle has one colour (file).
It says nothing new about R(8,8), because Paley(281) is larger, and it is not a piece of Paley(281): all but the largest eigenvalue of any piece lie between −8.9 and 7.9, in either colour, and here they reach −25.4 and 24.4. The seven families open at 282 that contain this circle stay open. But the colouring itself extends to
none of the 31 open families at 282–286 around it: each was refuted in under a second. So was the whole tree case it sat in, in all seven at 282, in about 20 seconds each. These quick answers were not checked as proofs and close nothing.

**What we did with it: one more fixed point.** All seven also have fixed points, so the circle *with* one fixed point is inside them too, and it may be empty where the bare circle is not.
- The 15,596 finished cases were carried over to that family (`moveup.py`). A proof of a case is a list of 8-point sets, and it says the same thing with a point added.
- Nothing about this is taken on trust. The new tree is an ordinary one: its proofs are checked against the new family's own file, parts and symmetries, like any other. 200 random carried proofs passed before the tree was used,
  and damaged proofs, or the case with the colouring passed off as finished, are refused (`test_moveup.py`).
- The 5% check draws at least 5% from the carried proofs and at least 5% from the new ones (`supplement.py`). As with every sampled tree, a bad proof outside the sample would not be seen.
- The case that held the colouring is empty there, with a checked proof, in 8 seconds.
- **The whole family is empty** (December 25, 23:04 UTC). It took 56 more CPU-hours and ruled out 24 open families, 7 of them at 282. As the first tree built on carried-over cases, it then had every proof checked: all 43,528 passed, in 13 hours on 7 workers (December 26). Two more families at 282, until then certified on a sample of their own trees, got a full proof this way.

**A fixed point makes the cases easier.** In five families, 20 random cases each, 63 of 100 closed with one fixed point, against 38 without, and the estimated cost fell 1.5 to 2.5 times. A second one did not help further. So the list now takes one along wherever every open
family at 282 around it has one, which cuts the estimate for the rest of the list from about 1,800 to 1,200 CPU-hours.

**What it has cost.** By December 25, every attempt counted, including trees that found a colouring and unfinished ones: about 960 CPU-hours of solving for 64 families newly ruled out at 282, 15 each (`costs.py`, plus the M1's running
tree). The first six trees came to 6 each. Checking the proofs is extra.

## The argument

Let A be a family on n points, with symmetry group G, and let S be a union of its circles. A K8-free colouring in A, looked at only on S, still has no one-colour K8, and is still unchanged
by G. So it belongs to the family B of colourings of S with that symmetry. If B has no K8-free colouring, neither has A. Until now this was used only for single fixed points.

## Why case trees work here, and whole solves do not

- **Whole solves:** no answer in 106 tries of 300 CPU-seconds, and none in 34 tries of an hour.
- **Case trees split 14 levels deep at once.** Twenty random cases of each family, 30 seconds each (`price.py`):

| Family | Points | Parts | Cases closed, of 20 |
|---|---:|---:|---:|
| `y200_200_a149` | 200 | 63 | 20 |
| `y220_220_a199` | 220 | 65 | 20 |
| `y420_140-60_a349` | 200 | 85 | 20 |
| `y240_240_a169` | 240 | 68 | 17 |
| `y260_260_a181` | 260 | 76 | 15 |
| `y420_140-105_a71` | 245 | 118 | 1 |
| Four open families at 282 | 282 | 119–147 | 4, 0, 4, 0 |

- **Judge a tree by random cases, not by its first ones.** Trees take their cases in a fixed order, and the first ones can be a hard corner: `y240_240_a199` closed only 17% of its cases at one point,
  yet finished in 64 CPU-hours. In a random sample 14 of 20 had closed. `y220_220_a109` and `y210_210_a139` closed 10 and 9 of 20 at that depth, and all 20 four levels deeper. They were set aside until the GB10s joined.
- **A shallow first split hides this.** At depth 10, all 34 real cases tried in two pilot trees had to be split again, just as in the big families.
- **Some smaller families do have a colouring,** and then they rule nothing out. We found them in single circles of 170, 171, 175, 176 and 196 points. A single circle can go higher: K8-free ones are known on
  [217 and 218 points](../symmetry-screens/multiplier-circulants.md), and Paley(281) is one. The known one on 217 points does not have the symmetry of the 217-point family in our list.

## How a closure is made safe

Nothing is closed by hand. `scripts/orbit_closures.py` runs in the bookkeeping, and refuses anything that fails one of these:
- **Files, not names.** The large family is read from the input of the first pass, the small one from the exact file its proof was checked against, tied to it by SHA-256.
- **Two checks must agree.** Every symmetry of the small family must be matched, point by point, by one of the large family. And every part of the small one must lie inside one part of the large one.
- **Evidence.** A checked proof of the whole family, or a tree with *every* proof checked, closes a family. A tree with 5% of its proofs checked gives “certified (5% sample)” and nothing more.
- **Multipliers a and −a on a single circle,** with or without fixed points, give the same family. Two separate programs must find identical parts before that is used.

**How the method itself was tested**
- **Against real colourings.** All 2,199 K8-free colourings we have found (2,198 at the first run of this test, before the 196-point one) were cut down in every possible way, which gives 14,615 smaller families. 2,157 of those were already known to have a
  colouring, 7 had timed out, and the rest had not been tried. None was a family we call empty. 300 of the cut-down colourings were built and recounted: all valid.
- **Against brute force,** on small cases where every colouring can be listed.
- **By breaking it.** Wrong pairs, altered files, and unclean or sampled proofs are refused. Deliberate faults in the program were caught by its tests, or by a second check behind the first.
- **Without symmetry breaking.** 9 of the first 12 smaller families were proved empty again with that shortcut switched off. The other 3 ran out of time.

## Files

- `restrict.py`: lists every smaller family inside each open one, and what is known about it (`restrictions.tsv`).
- `treedrive.py`: runs the case trees on the M4 and hands trees to the rented GB10s, one machine per tree. A GB10's tree is checked at home like any other before it counts. `trees.tsv` has the outcomes. `finisher.py` copies finished trees home, checks them and updates the ledger. Up to 10 CPU-hours, every proof is checked.
- `consistency.py`, `check_restrict.py`, `scripts/test_orbit_closures.py`: the tests above.
- `drive.py`, `solve.py`, `price.py`, `nolex.py`: the whole solves, the pricing, and the runs without symmetry breaking.

## Old proofs removed from the M1 (2026-12-29)

With the owner's OK, the proofs of the 12 finished M1 families were deleted there (245,656 files, 23.1 GB). Before that, the SHA-256 of every proof's contents matched its copy on the NVMe, and every closed case has its proof.
**The NVMe now holds the only copy.** The hashes are on the NVMe in `ramsey-scratch.noindex/orbit-restriction-20261223/m1-proof-hashes-20261229.txt.gz`. The trees themselves (`ytree14m-*`) are still on the M1, and so are the proofs of
the running `y360_180-40_f1_a271` and of the unfinished `y210_210_a139`.

**2026-12-30:** the same check and removal for `y360_180-40_f1_a271` (32,784 files, 5.4 GB) and for 2,637 files of `y210_210_a139`. The other 6 files of that family differ from the NVMe and stay on the M1. Hashes: `m1-proof-hashes-20261230.txt.gz`, same folder.
**Standing rule (the owner, 12-30):** anything on the M1 may be cleared once it is on the NVMe. Compare the contents first (SHA-256 of every file), never only the counts.

## Next family for the M1 (2026-12-30)
`y720_180-80_f1_a361`, one of the eight approved ones, is claimed for the M1 and last in its `assign6.txt`. `orbit/next8.sh` there runs the list again when the current family is done.
Its small GB10 start (134 cases, 0.7 CPU-hours) is in `set-aside/` and, for the proofs, in `set-aside-y720_180-80_f1_a361-gb10-20261230` on the NVMe. It had to go first: `finisher.py` does not copy an M1 tree while `trees/t-NAME/nodes.json` exists, and would have sampled the partial one.

## Random order and samples (2026-12-31; Codex's advice, the owner: "do both")
**The order.** Every tree now takes its first cases in a random order, each followed to the bottom before the next (`cube_tree.py --random-roots 1`; M4, M1 and the GB10 kit). Cases, splits, proofs and checks are as before; only the order differs.
- The first cases done are a random sample, so their mean whole cost gives the tree's (`whole_estimate`; `progress.py` prints it from 100 cases on). On six finished or stopped trees, 384 cases came within about 25% of the real total in 9 of 10 draws, for about 2% of the work. A rare very hard case can still be missed.
- From 384 cases on, `treedrive.py` ranks a family by this estimate and not by its price.

**Samples.** `pilots.txt` (NAME CASES CPU-HOURS) lists families of which only that many first cases run, ahead of the queue. They then wait, unless they are in `tier2.txt` or have at most 95 parts. Over the CPU-hours a sample ends with a lower bound.
Tests: `scripts/test_cube_tree.py --slow` (59) and `test_failures.py` (49).

**First results**

| Family | Spent | Whole tree, by its sample |
|---|---|---|
| `y840_140-120_f1_a281` | 71 | 104, give or take 16 |
| `y372_124-93_f1_a247` | 84 | 93, give or take 25. Corrected below: about 170 |
| `y200_200_f1_a1` (= `a199`), the 200-point circle | 3 | No price: 16 of the first 52 cases split, then 16 of 18, then all 144 tried below. One case alone grew to 493. Stopped, no colouring seen |

**How exact a sample is (06:50Z 12-31, all 33 finished trees of 30 CPU-h or more).** With the order in use, 384 cases came within 25% of the real total for 27 of 33 (worst: 38% too high), 1,000 cases for all 33.
The range printed with an estimate is too narrow where a few cases hold much of the cost: `y420_140-105-35_f1_a139` spent 53% of its total on 1% of its cases, and 384-case samples of it can be off by −47% to +85%.
`y372_124-93_f1_a247` and `y840_140-120_f1_a281` are like that: one case (number 977 in the order, in both) cost 2.8 and 1.1 CPU-h. From about 1,000 cases they come to about 170 and 150 CPU-h, not the 93 and 104 of their first 384.
Which cases are hard is only partly shared between families (rank correlation mostly 0 to 0.5; 0.9 for the same circles), so one common order is no blind spot.

**M1 disk (08:30Z 12-31).** `y840_140-84-56_f1_a559` alone had 35 GB of proofs, uncompressed until its end, and `lowdisk.sh` paused the M1 at 05:16Z, 07:12Z and 08:12Z.
- `orbit/squeeze.py` (copy in `m1-tools/`) now applies macOS's own file compression to the proofs of closed cases: 25.2 GB became 9.7. Each file is replaced only after its compressed copy has the same SHA-256. Programs read the same bytes, so the solver, the checker, gzip and tar need no change (tested).
- `orbit/squeeze_loop.sh` repeats it every 30 min while a tree runs (`orbit/squeeze.log`). It does not survive a restart of the M1: start it again with `lowdisk.sh`.
- `orbit/certs` is now a link to `orbit/certs.noindex`, so that Spotlight would skip it: its index held all 34,034 proofs and `mds_stores` ran at about 100% CPU. At 08:30Z it was still adding new ones, so this has not worked yet. Whether Spotlight causes the 15–20 GB swings in free space is not proven.

**Queue (20:40Z 12-31; the owner: "use your best judgement, keep the m4 busy, don't let it go idle").** A GB10 had taken all four families left on the list.
- 17 families priced at 56–245 CPU-h now each get a sample of 1,000 first cases (at most 15 CPU-h) in `pilots.txt`. Nine of them are in `tier2.txt` too and run on afterwards, the cheapest per target first.
- The other eight have multiplier −1 on every circle and are the likeliest to have a colouring, which would rule out nothing: sample only, then a decision.
- `price.tsv` got the prices from `price2.jsonl` for them. Its older rows are lower bounds (cases capped at 30 s): by them `y260_260_f1_a129` costs 70 CPU-h, by the later ones 633.
- `health_check.py` reports an idle M4: driver up, no solver and no checker in two looks 75 s apart.

**Overlapping routes and hard first cases (21:50Z 12-31, both from Codex's 21:20Z message).**
- *Two routes to one target.* `treedrive.py` ordered families by name only, so it could start a second route to a target already being worked on: `y420_140-84_f1_a139` reaches just the target of the M1's `y840_140-84-56_f1_a559`, and `y420_140-105_f1_a209` and `y420_140-105-35_f1_a209` reach the same one. It now values a family by the open targets that no running tree can reach (`live()`: every locked tree and the first unfinished claim of the M1). A second route goes to the end of the list, for when nothing else is left.
- *One hard first case.* Case 315, the seventh in the order, took 10.6 of the 11.5 CPU-h of `y217_217_f1_a216`'s sample, as it had on the 200-point circle. A sample now sets a first case aside after 2 CPU-h (fourth figure in `pilots.txt`, `cube_tree.py --pilot-root-cpu`) and goes on. A full run takes it up again, before anything else.
- *What a sample reports:* cases done, set aside (and how many are open below them), the share of the dearest one, and the cost so far projected to the tree, "no bound on the whole tree". `progress.py` gives no total under 384 cases.
- *Ranking:* from 384 first cases on, done or set aside, the sample counts and not the price. From 20 on it can raise a price, never lower it.
Tests: `scripts/test_cube_tree.py --slow` (64) and `test_failures.py` (63).

**The M1 no longer gzips a finished family (07:33Z 01-01).** `m1trees.py` gzipped every proof file after the 5% check and only then started the next family. For `y840_140-84-56_f1_a559` (54,892 files) all six lanes stood idle for 24 minutes with 40% done. It also renamed files while the finisher copied them, which explains the one failed copy each of `y480_160-60_f1_a401`, `y360_180-40_f1_a91` and `_a271`. Stopped by hand: the one half-written `.gz` was removed, its original matches the NVMe copy by SHA-256. The step is gone from the runner (backup `m1trees.py.bak-20270101`); `squeeze_loop.sh` already packs the files in place. The runner was restarted at 08:22Z, so the old step is gone from memory too.

**M1 restart for macOS 27.3.1 (01-01).** Stopped about 19:05Z by the reboot, resumed 19:19Z from `nodes.json` at 66 CPU-h; only the cases that were running start again. To start by hand after a reboot, in `~/ramsey-sat/lexkit`: `m1trees.py` (the command is in `lowdisk.sh`), then `lowdisk.sh`, `orbit/squeeze_loop.sh`, `orbit/next8.sh` (starts families added to the list later), `diskguard.sh` and `suggestd_reaper.sh`, each with `nohup sh`.
- **Spotlight on the M1 (19:32Z 01-01):** the owner added `ramsey-sat` and `IdeaProjects` to Search Privacy. Checked: a new test file in `ramsey-sat` is not found and one in `Documents` is; the six solvers were back at 99–100% CPU each. This settles what `certs.noindex` had not.
- **Next on the M1 (02:50Z 01-02):** `y420_140-105_f1_a209`, 143 CPU-h by its sample, claimed in `claims.tsv` and added to `assign6.txt`. It starts fresh there, at the loss of the 8.7 CPU-h of its sample. `next8.sh` starts it when `y720_180-80_f1_a361` is done.
- **M1 cleared (12:25Z 01-02, standing rule):** the proofs of `y720_180-80_f1_a361` (32,456 files) and `y840_140-84-56_f1_a559` (54,892), 44 GB. All were identical to the NVMe by SHA-256 of the contents (`hashdir.py DIR` on both sides), and every closed case has its proof there. Hashes: `m1-proof-hashes-20270102.txt.gz` on the NVMe. 72 GB free after it.
- **Prices for the M1.** Estimates from M4 samples are in M4 CPU-hours. On the 467 first cases of `y420_140-105_f1_a209` that both machines finished, the M1 used 1.73 times the CPU (6.2 against 3.6). So 143 CPU-h is about 220–250 there, at about 5.75 per hour.

**Bringing an M1 run home (rebuilt 13:20Z 01-02, after Codex's 12:53Z message).** The M4's sample of `y420_140-105_f1_a209` (1,000 first cases, 8.7 CPU-h) was in the places where the M1's run of the same family has to land. The two number their cases differently: of 1,099 numbers finished in both, 620 mean different cases.
- *What would have happened:* `finisher.py` would have skipped the copy and failed on the sample's log in every round, before any bookkeeping. A run of up to 10 CPU-h would have been checked in full against the sample's files, which looks like a rejection and stops the queue.
- *Done by hand:* the sample is whole in `set-aside/y420_140-105_f1_a209-m4-pilot-20270101/`, its proofs in `set-aside-y420_140-105_f1_a209-m4-pilot-20270101` on the NVMe.
- *`fullcheck.py --from-m1` (`bring_home`):* a run from the M1 is copied beside its place first (`in-NAME`). Looked over there: every case closed or split, the closed cases partition the family (the checker's own function), the same family file as here, a proof for every closed case, the log's end line and its number of leaves. Only then is it moved into place, the tree last with a `SOURCE.json` (run ID). Another run found there goes to `set-aside/` whole. A family being worked on here is left alone.
- *`finisher.py`:* a log without its end line is a failure to retry, and a tree that fails no longer keeps the others waiting.
- The 5% check of an M1 run is the one the M1 made. It is not repeated on the M4.
- Tests: `test_failures.py` (80; 17 new). Rehearsed on `y360_180-40_f1_a91` (30,696 cases) with the sample above in its place.

**The 72 open families at 282 that no listed smaller family reaches (13:20Z 01-02, Codex's question).**
- 39 have multiplier −1. The samples of that kind came to 313–678 CPU-h or gave no total (circles of 200, 217, 235 and 245).
- 33 have another multiplier. For about 20 of them the best smaller family is the family itself less a fixed point or two, 3 to 7 parts fewer. So it costs about what the direct tree costs, and those trees have had 0–28 CPU-h. None of them is a shortcut.
- Next samples, in this order, when `y525_175-105_f1_a251` is running: `y260_260_f1_a129`, `y260_260_f1_a131`, `y336_168-112_f1_a41`, `_a209`, `_a295`, `_a55`, `y465_155-93_f1_a154`, `y840_140-120_f1_a421`, `y525_175-105_f1_a349`, `y480_160-120_f1_a401` (99 to 143 parts, 10 different targets; `1000 15 2` each).

**Finished proofs take less than half the room (14:00–15:56Z 01-02, the owner: yes).** `scripts/nvme_squeeze.py` gives them macOS's own file compression. The name, date, size and bytes stay the same for every program, so nothing that reads `.cert` files had to change.
- *Done:* 2,106,059 proofs, 1,522 -> 629 GB. The drive went from 48.8% to 26.6% full (2.93 TB free). Left plain: files under 16 KB, trees that are not finished, and the old `.cert.gz`.
- *Safety:* this drive holds the only copy. Each compressed copy is written out to the drive, dropped from memory, read back from the drive and compared (SHA-256). Then one rename puts it in place. The first difference stops everything.
- *Checked afterwards:* all 2,106,059 were read from the drive once more and were the same. For `y720_180-80_f1_a361` and `y840_140-84-56_f1_a559`, 70,042 proofs have the hash that the M1 had computed for its own copies. The checker gave the same result on a 1% sample of `y188_188-47_a93` (167 proofs) before and after.
- *From now on:* `finisher.py` runs `nvme_squeeze.py finished` after each bookkeeping pass. A failure there changes no verdict and is logged as a PROBLEM, which the health check reports.
- *Hashes:* `ramsey-scratch.noindex/proof-hashes/`, one list per folder. `nvme_squeeze.py verify [FOLDER]` reads the proofs again and compares them (16 min for all).
- Tests: `scripts/test_nvme_squeeze.py` (20) and `test_failures.py` (84). It ran at 260 MB/s with four jobs, and the M4's tree slowed to about two thirds meanwhile.
