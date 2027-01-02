# Timeline

[Journal](README.md) · [Status](../STATUS.md) · [Plan](../PLAN.md) · [April to 17 December 2026](01-timeline-to-2026-12-17.md)

The log since 2026-12-18, newest day first. Inside a day, entries run in order. Times are UTC.

## The year in one table

| When | What happened |
|---|---|
| Before April | The distributed local search is built: a Java middleware, a Redis queue and Rust workers |
| April and May | It runs from a random extension of Paley(281), from 817,828 one-colour K8 to a wall at 775,842. Annealing, tabu and variable-depth search give nothing |
| June | Keeping Paley(281) fixed and optimising one added point gives 27,401 in five minutes. The search restarts from there and reaches 25,840 |
| July and August | Seven starting points, all with the same floor. Random kicks lower it a little. The program gets about 15 times faster |
| September | 25,439. Four weeks of offline SAT around it find nothing |
| October | Paley(281) has no one-point extension, so that search can never reach zero. A symmetric point gives the record, 24,927. The first exact screens of symmetric families |
| November | Millions of families ruled out. The repair ladder grows a K8-free colouring to 246 points (November 29) |
| December 1–17 | Symmetry breaking opens families of 70 to 200 parts. Case trees close the first families at 282, among them all one-orbit doubled ones |
| Since December 18 | This page |

## 2027-01-02

- **12:00Z: two more families at 282 fall, one by each Mac.** Both smaller families are empty, and every proof in their 5% samples passed (1,422 each). **Open at 282: 81.**
  - A 235-point family (circles of 141 and 94) on the M4, 191 CPU-hours against a first price of 138.
  - A 261-point family (circles of 180 and 80 and a fixed point) on the M1, 156 CPU-hours against a first price of 84.
- **13:20Z: bringing home a run from the M1 is safer.** A stopped sample on the M4 was in the way of the run that the M1 is making of the same family, and the two number their cases differently. Codex found it before the run ended, so no result was affected. A run from the M1 is now checked beside its place before it is moved in, and anything already there is set aside whole.
- **15:56Z: the finished proofs now take less than half the space.** 2.1 million proof files went from 1,522 to 629 GB with the Mac's built-in file compression, which changes nothing for the programs that read them. Each compressed copy was read back from the drive and compared before it took the original's place. Afterwards all of them were read once more, and every one was the same.

## 2027-01-01

- **08:01Z: a 281-point family (circles of 140, 84 and 56 and a fixed point) is empty.** It took 309 CPU-hours; its random sample had predicted about 300. All 2,264 proofs in its 5% sample passed. It rules out 3 larger families, 1 of them at 282. **Open at 282: 85.**
- **08:20Z: 13 of the 17 samples queued on December 31 are in.** Four families look worth a full run, at about 87, 116, 143 and 185 CPU-hours. Six would cost roughly 250 to 600, mostly two to five times their first prices. The other three, each a single circle (217, 235 and 245 points) with multiplier −1, are out of reach for now, like the circle of 200 points: several of their first few dozen cases were still open after 2 CPU-hours each. No colouring turned up in any of them.
- **16:59Z: another 281-point family (circles of 175 and 105 and a fixed point, multiplier 274) is empty.** It took 98 CPU-hours; its random sample had predicted 87, give or take 11. All 1,098 proofs in its 5% sample passed. It rules out 3 larger families, 1 of them at 282. **Open at 282: 84.**
- **23:22Z: a 218-point family (circles of 124 and 93 and a fixed point) is empty.** It took 188 CPU-hours against a first price of 70, in turns on rented machines and the M4. All 1,639 proofs in its 5% sample passed. It rules out 1 larger family, at 282. **Open at 282: 83.**

## 2026-12-31

- **02:00Z: a 281-point family (circles of 175 and 105 and a fixed point) is empty,** the fifth of the eight. It took 108 CPU-hours against a price of 55. All 1,109 proofs in its 5% sample passed. It rules out 3 larger families, 1 of them at 282. **Open at 282: 89.**
- **04:10Z: every case tree now takes its first cases in a random order, each to the bottom.** The cases done so far are then a random sample, and 384 of them predict the cost of a tree to within about 25% in most families, for about 2% of the work. Where a few cases hold much of the cost the error can be far larger; about 1,000 cases were enough for all 33 large finished trees.
  The first samples say that the circle of 200 points, which could rule out six families at 282 at once, is far too hard for us now.
- **17:17Z: a 249-point family (one circle of 248 and a fixed point) is empty.** It took 236 CPU-hours; its random sample had predicted 271, give or take 33. All 2,008 proofs in its 5% sample passed. It rules out 4 larger families, 2 of them at 282. **Open at 282: 87.**
- **20:40Z: 17 more smaller families are queued,** with rough prices of 56 to 245 CPU-hours. Each first gets a random sample of 1,000 cases. Nine then run in full, the cheapest first. The other eight are the likeliest to have a colouring, which would rule out nothing, so they wait for their samples.
- **21:19Z: a 221-point family (circles of 160 and 60 and a fixed point) is empty.** It took 354 CPU-hours, twice its first price. All 2,024 proofs in its 5% sample passed. It rules out 3 larger families, 1 of them at 282. **Open at 282: 86.**

## 2026-12-30

- **00:23Z: a 235-point family (circles of 188 and 47) is empty,** after 18 CPU-hours, close to its price of 15. All 831 proofs in its 5% sample passed. It rules out 3 larger families, 1 of them at 282. **Open at 282: 95.**
- **03:13Z: a 281-point family (circles of 160 and 120 and a fixed point) is empty,** after 50 CPU-hours. All 899 proofs in its 5% sample passed. It rules out 3 larger families, 1 of them at 282. **Open at 282: 94.** Eight more families of this kind,
  priced at about 467 CPU-hours together, are now queued on the M4. Each is the way to one more open family at 282.
- **06:50Z: a 253-point family (circles of 140 and 112 and a fixed point) is empty,** the first of the eight queued on the M4. It took 54 CPU-hours against a price of 29. All 960 proofs in its 5% sample passed. It rules out 3 larger families, 1 of them at 282. **Open at 282: 93.**
- **10:10Z: a 261-point family (circles of 140 and 120 and a fixed point) is empty,** the second of the eight. It took 49 CPU-hours against a price of 44. All 906 proofs in its 5% sample passed. It rules out 3 larger families, 1 of them at 282. **Open at 282: 92.**
- **16:01Z: a 281-point family (circles of 175 and 105 and a fixed point) is empty,** the third of the eight. It took 85 CPU-hours against a price of 70. All 1,035 proofs in its 5% sample passed. It rules out 3 larger families, 1 of them at 282. **Open at 282: 91.**
- **16:29Z: queue order corrected.** A tree with a few hard first cases was ranked behind far dearer ones. Until a quarter of the first level is answered, the price from random cases now counts. This changes only which family runs first, not any result.
- **16:58Z: a 197-point family (circles of 112 and 84 and a fixed point) is empty,** the fourth of the eight. It took 41 CPU-hours against a price of 55. All 906 proofs in its 5% sample passed. It rules out 1 larger family, at 282. **Open at 282: 90.**
- **20:19Z: one of the eight (circles of 124 and 93 and a fixed point) is set aside** after 83 CPU-hours: a quarter of its cases still split at the third level. Its progress is kept.

## 2026-12-29

- **10:40Z: two case trees have a hard core that a longer time limit does not cure.** In `y420_140-105-35_f1_a139` and `y480_160-60_f1_a319`, a quarter to a third of the deep cases split again, so each level is as big as the last. Cases that had timed out at 30 CPU-seconds were rerun with about 360: 5 of 16 closed in the first family and 1 of 12 in the second. Splitting remains the cheaper way. The choice of which circles to split on is the next thing to test.
- **12:30Z: a circle of 188 points has a K8-free colouring,** found in 34 seconds and confirmed by two counters. So it can rule nothing out.
- **12:55Z: the order of work now counts the cases a tree still has waiting.** A family priced at 55 CPU-hours had used 273 and would still have come first.
- **13:00Z: the search for colourings on single circles fails its control.** It missed a known colouring of 203 points in 3 of 3 runs of 15 minutes. So finding nothing on five other circles of 196 to 220 points means nothing, and the larger families that hang on them stay on hold.
- **15:12Z: cases are now searched at random from the start, which costs less CPU.** Until today each case ran the solver's fixed search first and one random search after it. On 56 untried cases, two random searches cost 0.36 of the CPU, and 0.30 with another
  pair of seeds. On a fourth family, where the fixed search already did well, it was 0.83 and 0.86. The checker accepted all 112 proofs tested, and the random ones were cheaper to check. Both home machines switched within minutes. This came out of a test of split rules, which was stopped undecided. ([`../../results/r7-20261226/D/README.md`](../experiments/unfiled/r7-20261226-D.md))
- **18:01Z: a 281-point family (circles of 140, 105 and 35 and a fixed point) is empty,** after 222 CPU-hours, the second dearest so far. Its hard core gave way below 22 levels. **Open at 282: 99.**
- **18:40Z: four of the circles we hold back can have no colouring with further symmetry.** With a fixed point, every further symmetry is ruled out on circles of 196, 200, 217 and 220 points, and on 235, 240 and 245. That removes the easy places for a colouring and proves nothing about the rest.
  Circles of this kind are the only way we know to 50 of the open families at 282, so we are pricing them now. ([`../../results/r7-20261226/E/README.md`](../experiments/unfiled/r7-20261226-E.md))
- **22:48Z: a 197-point family (circles of 140 and 56 and a fixed point) is empty,** after 54 CPU-hours. All 924 proofs in its 5% sample passed. It rules out 6 larger families, 2 of them at 282. **Open at 282: 97.**
- **23:49Z: a 221-point family (circles of 180 and 40 and a fixed point) is empty,** after 169 CPU-hours on the M1. All 1,435 proofs in its 5% sample passed. It rules out 3 larger families, 1 of them at 282. **Open at 282: 96.**

## 2026-12-28

- **05:00Z: a 280-point family (circles of 186 and 93 and a fixed point) is empty,** after 22 CPU-hours, all of it on GB10s. **Open at 282: 105.**
- **05:33Z: a 201-point family (circles of 140 and 60 and a fixed point) is empty,** after 126 CPU-hours. It rules out 2. **Open at 282: 103.**
- **08:53Z: a 218-point family (circles of 124 and 93 and a fixed point) is empty,** after 55 CPU-hours, about two thirds of it on GB10s. **Open at 282: 102.**
- **12:30Z: a 281-point family (circles of 168 and 112 and a fixed point) is empty,** after 40 CPU-hours, nearly all of it on GB10s. **Open at 282: 101.**
- **17:02Z: a 221-point family (circles of 180 and 40 and a fixed point) is empty,** after 153 CPU-hours on the M1. **Open at 282: 100.**

## 2026-12-27

- **00:00–01:45Z: three more larger smaller-families are empty,** of 261, 281 and 253 points, for 9 to 32 CPU-hours each. The 281-point one had every proof checked. **Open at 282: 113.**
- **13:12Z: a 221-point family of two circles is empty,** after 79 CPU-hours on the M1. **Open at 282: 112.**
- **21:06Z: the 241-point family (one circle of 240 and a fixed point) is empty,** after 348 CPU-hours, the most spent on one smaller family so far. It rules out 4 at 282.
- **21:41Z: a 261-point family is empty,** after 30 CPU-hours. It rules out 2 more. **Open at 282: 106.**

## 2026-12-26

- **00:07–02:40Z: three more smaller families are empty** (211, 235 and 249 points). **Open at 282: 137.** The 249-point one was solved on a rented GB10 and checked at home. Two were half-done trees, set aside or slow
  before one fixed point was added, and they needed only 7 and 15 more CPU-hours.
- **Next tier priced:** 13 smaller families of 96 to 111 parts, on 20 random cases each with one fixed point. The best cost about 20 to 80 CPU-hours for each family they could rule out at 282, if they are empty.
- **04:21Z: a possible speed-up tested and dropped.** A proof often needs only part of what its case fixes, so it settles other cases too. But those other cases had cost almost nothing anyway.
- **09:16Z: the 241-point family with multiplier 161 is empty,** after 60 CPU-hours. **Open at 282: 133.**
- **11:17Z: a 196-point family of two circles is empty,** after 50 CPU-hours on the M1. **Open at 282: 131.**
- **12:18Z: every proof of the 220-point family with one fixed point passed,** all 43,528 of them. 26 families, 9 at 282, are now fully ruled out by it. Two of those had been certified on a sample of their own trees.
  It was the first tree built on cases carried over from a smaller family.
- **14:00Z and 14:57Z: the 246-point and 225-point families are empty,** after 40 and 79 CPU-hours. The first was solved on rented GB10s. **Open at 282: 126.**
- **15:48Z: a K8-free colouring on 221 points, grown from the 220-point circle** by letting every edge change. It improves no bound. 65 attempts to reach 222 points failed. The same search rebuilt the hidden
  part of the newly published colouring for R(5,10) ≥ 150 in 5 of 6 runs, and our own counter confirms that colouring.
- **17:35Z: larger smaller-families approved.** Five of 98 to 108 parts join the list, after the half-done ones.
- **18:18Z: the 197-point family is empty,** after 71 CPU-hours. **Open at 282: 125.**
- **18:50–19:10Z: three more are empty,** two of 253 points and one of 261, for 95 CPU-hours together. **Open at 282: 119.**
- **20:59Z: a 261-point family of two circles is empty,** after only 7 CPU-hours, every proof checked. **Open at 282: 118.**
- **21:50Z: 112 larger smaller-families scanned,** 8 random cases each at the first split. 13 closed at least 6, and got 20 cases. 45 closed none. The number of parts does not decide it: one of 281 points and 157 parts closed 20 of 20. The list can now reach 30 of the 118.
- **22:59Z and 23:20Z: two more are empty,** of 253 and 249 points, for 46 CPU-hours together. **Open at 282: 116.**

## 2026-12-25

- **00:27–01:59Z: three more smaller families are empty** (196, 220 and 240 points, 114 CPU-hours). **Open at 282: 155.**
- **02:40Z: the rented GB10s now work on the smaller families too,** from the same ranked list as the M4, each tree locked by one machine. Their proofs are checked at home exactly as the
  M4's are. A box that disappears costs about 5 minutes of work at most. Three trees that had been set aside are back on the list, among them one that could rule out 7 families at 282.
- **Review after 24 trees:** the last 18 cost about 9 CPU-hours for each family ruled out at 282, against 6 for the first six. The 21 left on the list are priced at about 46 each.
- **04:54–06:30Z: two more smaller families are empty** (210 and 240 points). **Open at 282: 151.**
- **11:05–11:36Z: the external drive stopped answering,** as on December 14, and the M4 stood idle. It came back by itself. Nothing was lost, and the cause is unknown.
- **17:28Z: the 220-point family that could have ruled out seven has a K8-free colouring,** after 174 CPU-hours. Two programs counted it. It extends to none of the 31 open families that contain it, each
  refuted in under a second, and the tree case that held it is empty in all seven at 282.
- **18:48Z: the 217-point family is empty.** **Open at 282: 150.**
- **18:58Z: that work was not lost.** The same circle with one fixed point is also inside the seven families. The finished cases were carried over to it, where the ordinary checker accepts them, and the case with the
  colouring is empty there. One fixed point also makes other smaller families easier, so the whole list now takes one along.
- **23:04Z: the 220-point circle with one fixed point is empty,** after 56 CPU-hours on top of the 174 on the bare circle. It rules out 24 open families on a 5% sample, 7 of them at 282. **Open at 282: 143.** A check of
  every proof has started.

## 2026-12-24

- **00:35–01:30Z: a second agent (Codex) reviewed the docs, the console and the new method.** It found no wrong closure. Fixed on the same night:
  - “Colourings stop at 196 vertices” was too strong. 2,048 of 49,206 families above that size, with up to 100 parts, had no answer. All pages now say so next to the number.
  - A family certified on a sample of its own tree was never upgraded when a smaller family with full proofs covered it. Five at 282 were (01:00Z).
  - A rejected proof now stops the whole queue, and a restart cannot get past it. Failed copies and interrupted checks are retried. `test_failures.py`, 11 tests.
  - [`results/ledger/orbit-closures.tsv`](../ledgers/orbit-closures.tsv) records when each deduction was first accepted, and with which grade.
- **01:27Z: `y220_220_a131` (220 points, 68 parts; M4, 20.2 CPU-hours) is empty** and rules out 23 open families, 5 of them at 282, as certified (5% sample). Open at 282: 196. All proofs of
  `y200_200_a101` are being checked (the owner), because 17 families rest on it.
- **02:28Z: `y420_140-60_a71` (200 points, 88 parts; M1) is empty** and rules out 6, two of them at 282. Open at 282: 194.
- **02:45Z: `y220_220_a109` (220 points, 83 parts) set aside** after 14 CPU-hours: only 32% of its first 1,088 cases closed, and 14–20% lately. Trees that worked closed over 90% from the start. It could
  still rule out 7 at 282.
- **04:20Z: the rented queue and the M4's tree runners skip families already ruled out.** A GB10 had closed `y840_140-60-40-40_f2_a349` and `_a769` by their own trees, after a smaller family had ruled both out.
  Two methods agree, but the work was wasted. 05:23Z: a GB10 whose container restarts now gets its tree driver back by itself. One had sat idle for 27 minutes.
- **05:52–10:53Z: three more smaller families are empty:** `y240_240_a169` (31.9 CPU-hours), `y220_220_a199` (21.2, M1) and `y240_240_a199` (63.9). 08:12Z: every proof of `y200_200_a101` passed, so its 19 families
  are fully certified. **Open at 282: 183.**
- **12:28Z: the M1 left `y210_210_a139`** after 42 CPU-hours with 7% of its cases closed. A random sample would have warned us (9 of 20). Families are now sampled before they are run.
- **13:48–16:05Z: three more smaller families are empty.** `y240_240_a209` (40.5 CPU-hours), `y196_196_f1_a97` (10.6) and `y420_140-60_a211` (19.9). The 197-point one rules out 24, 8 of them at 282:
  its circle has a K8-free colouring, but not together with one fixed point. Half of its closures needed the rule for multipliers a and −a, which now also covers fixed points. **Open at 282: 169.**
- **13:07Z:** the M4 now picks the next family by its price in a random sample.
- **16:44–22:11Z: seven more smaller families are empty,** for 66 CPU-hours: two of 210 points, four of 200 and one of 217. **Open at 282: 161.** The families left on the list were all priced on random cases.

## 2026-12-23

- **01:50Z: what follows the test below 282** (the owner: idle compute goes to the 282 families until the review). Of the 217 open, 58 have never had a case tree. The M4 takes
  32 of them, and the M1 the 26 it had claimed on 12-10 and never started (`a3/m1/assign-untried-20261222.txt`, 24 CPU-h budget each, queued behind its last list). Then the 159
  parked trees, which any rented GB10 also takes.
- **02:35Z: trees parked on the M1 now come to the M4** (the owner's idea). 29 of the 159 parked trees had their state only on the M1, where nothing would have resumed them.
  `a3/m1import.py` brought all 29 over with every closed case intact (one tree compared proof by proof, 124 of 124 identical, and resumed as a test). It
  runs at each bookkeeping pass, so trees the M1 parks later follow by themselves.
- **03:11Z the M4, 03:32Z a GB10 and 05:43Z the M1 went back to the 282 trees.** The GB10 was lost at 04:24Z and its trees came home intact.
- **05:43Z: the test below 282 is finished.** Families of up to 100 parts: 2,181 of 60,839 have a K8-free colouring, the largest on 196 vertices. At 200–281, 46,144 are proved empty and 1,935
  timed out. Sample of larger families: 7 of 3,644 have one (180–187 vertices), 2,032 timed out. All colourings recounted, all sampled proofs verified.
  [`results/below282-20261221/README.md`](../experiments/below-282.md). The review with the owner is next.
- **All 32 refutations of run7 (283–286) are verified.**
- **13:20Z: a new way to rule out families: delete whole circles, not only fixed points.** 17 open families at 282–286 (one at 282) contain a smaller family already proved empty.
  All 17 deductions verified, and the 12 smaller proofs certified. About 110 smaller families would cover 198 of the other 216 at 282, but they are not quick: 64 of 64 timed
  out at 60 CPU-s. [`results/orbit-restriction-20261223/README.md`](../experiments/wave-3/orbit-restriction.md).
- **13:40Z: the 17 are in the ledger, and the M4 works on the smaller families** (the owner). `scripts/orbit_closures.py` takes both families from their stored files and needs two separate checks
  to agree. Before that: 2,198 real colourings cut down in every way (no contradiction), 150 recounted by hand, small cases against brute force, deliberate breaks caught, and all 12
  proofs checked twice. The 282 trees are paused; `drive.py` solves the smaller families that cover the most, 300 then 3,600 CPU-s each.
- **17:08–17:30Z: whole solves fail on the smaller families, case trees work.** None of 106 gave an answer in 300 CPU-s, none of 34 in 3,600. But in a depth-14 sample, 13–20 of 20 cases
  close within 30 s. The first full tree, `y200_200_a149` (200 points, 63 parts), took 0.96 CPU-hours: 16,384 cases, all closed, every proof checked. Estimates for a dozen others: about 10–100 CPU-hours.
- **18:56Z: that one tree rules out 10 open families** (2 at 282, 4 at 283, 4 at 284). On a single circle, multipliers a and −a are the same family, and `orbit_closures.py` now
  proves that before using it. Open at 282: 214. `treedrive.py` works through the smaller families, fewest points first. The second one (`y196_196_a97`, 196 points) has a K8-free colouring, so it
  rules nothing out.
- **19:32Z: the M1 joins** the smaller families (`m1-assign.txt`), and `treedrive.py` now takes the most open families per estimated CPU-hour first. 56 trees reach 108 of the open families at 282.
- **21:07Z: two more are empty.** `y280_140-56_a69` (196 points, 87 parts; M4, 44.3 CPU-hours, 5% of the proofs checked) rules out 6 open families, 2 of them at 282. They count as certified (5% sample).
  `y200_200_a151` (200 points, 64 parts; M1, 3.4 CPU-hours) could rule out 4 at 282; all its proofs are being checked first. Checking every proof costs about as much as the solve, so trees over
  about 10 CPU-hours get the 5% check (the owner).
- **21:43–22:00Z:** `y420_140-60_a349` (200 points, 85 parts; M1, 4.8 CPU-hours) is empty too, and all proofs of `y200_200_a151` have passed. `finisher.py` now copies, checks and records finished trees
  by itself.
- **23:00Z: 53 families ruled out through smaller ones in one day,** 11 of them at 282. Open at 282: 206. Two overlapping bookkeeping passes gave a wrong count for a few minutes, so `bookkeep.sh` now takes a lock.
- **23:53Z: `y200_200_a101` (200 points, 75 parts; M4, 33.2 CPU-hours) is empty** and rules out 17 open families, 5 of them at 282, as certified (5% sample). Open at 282: 201.

## 2026-12-22

- **12-22 00:28Z:** run7 at 376 of 866 with 15 refuted; the M4's share should end ~03:55Z and all of it ~09:45Z. The M1's
  first 226 families: 119 answered (118 within 60 s; 1 is that colouring), 107 timeouts. The owner: 300 CPU-s for everything, then decide
  on a longer pilot. All documents brought up to date (plan Revision 4, "certified (5% sample)" wording).
- **01:10–02:05Z: these documents reorganised** (the owner: "restructure docs as you see fit and push"), after 14 reviewers had read all 187 pages.
  - Pages are now filed by topic, with finished work marked as finished and older plans and reports in an archive. The plan holds only what is in
    force. New: a results page with one row per claim, a glossary, a list of closed approaches, known traps, references, and a
    live table of running searches.
  - **[`scripts/count_k8.py`](../scripts/count_k8.py):** a short program, sharing no code with the search, that recounts any published colouring in seconds. All 18 files agree
    with their published counts.
  - **Found on the way:** the Cayley runs at orders 301–400 with 61 to 100 parts had finished on 11-25 without being reported (485,126 of 497,854
    certified, no zeros). The total of families certified one by one at 282 or more vertices is about 4.47 million, not "over a
    million" as the note said.
  - **A silent failure fixed:** the daily rebuild of the private family inventory had crashed every day since 12-17 on one malformed line.
- **02:10–02:25Z: the November Cayley runs at orders 301–400 looked at again** (the owner asked how they closed so many families).
  They took 347 solver hours for 729,051 families, 216 of them on timeouts. They were easy because they have few parts, not few points.
  Their proofs were deleted after checking, as in all the large screens, and the public pages wrongly implied that they were kept. Corrected. 100 of
  100 random families were refuted again with identical clause counts, and the new proofs verified ([`results/cayley-301-400/README.md`](../experiments/symmetry-screens/cayley-301-400.md)).
- **02:41Z: the M4 moved from run7 to the test below 282.** run7's last solve on the M4 ended at 02:41:08Z (its share: 14 refuted of 201, no zeros), and the
  census of 48,839 families began at 02:41:11Z. The GB10s finish the 283–286 families they hold, then join.
- **04:30Z: run7 will be finished before the rest of the below-282 test** (the owner: "finish what we started"). Two of the three GB10s left at 03:15Z and
  returned 227 families to the queue. The rented queue points at run7 again, and the M4 takes what is left when the census ends.
- **06:16Z: the census of 60,839 families below 282 is done at 60 CPU-s.** 2,104 have a K8-free colouring, the largest on 196 vertices. The share falls from half the
  families at 140–149 to almost none at 190–199, and none of the 45,879 decided at 200–281 has one (2,200 timeouts there). [`results/below282-20261221/README.md`](../experiments/below-282.md). The M4
  went back to run7 at the same minute.
- **12:22Z: the GB10s get run9 (300 CPU-s) and the M4 finishes run7 alone** (the owner). GB10s came and went all night (four stays between 07:08Z and 11:56Z, the longest
  83 minutes), and an hour-long solve dies with its machine. Now a lost machine costs at most five minutes per lane.
- **Overnight upkeep:** 07:32Z `filler9.py` puts run9 on the M4's lanes when run7 leaves them idle. 08:07Z the M1 finished its 900 families and got 1,000 more from run8. 13:28Z
  the M4 took up the 133 families the last lost GB10 had returned. By 14:00Z run7 had refuted 27 of 733, no zeros.
- **23:23Z: run7 ended, the last whole-family pass at 283–286.** 864 families at 3,600 CPU-s: 32 refuted (283: 10, 284: 3, 286: 19), no zeros, 853 CPU-h, 27 per refutation. 27
  of the 32 proofs are verified and the last 5 are being checked. The M4 moved to run9 (census timeouts, 300 CPU-s) within 20 seconds. The M1 got another 900 and 700 of run8's families, so
  the M4 keeps 144 of them.
- **GB10 supply looked at** (the owner: why never more than one?). Only three usable machines fit the $0.03/h ceiling, and two of them were mostly taken all day. The owner: keep the strategy as
  it is. [`results/gb10q-20261218/README.md`](../experiments/solver-and-machines/gb10-queue.md).

## 2026-12-21

- **run3-m1 ended ~01:50Z: 0 of 56 refuted at 3,600 CPU-s** (all timeouts, per the M1's `run3-m1/results.jsonl`; home had 52 of them at 01:55Z, and `run5.sh` pulls the rest). The
  M1 then sat idle a few minutes.
- **M1 back on cube trees 01:56Z:** the 16 run3-m1 families that no tree had claimed (triage 53.2–59.0 CPU-h; the
  other 40 are parked trees or claimed), claimed in `a3/ytrees.tsv` as `started m1` (backup
  `ytrees.tsv.bak-20261221-m1run3`), list `a3/m1/assign-run3m1-20261221.txt`; `m1trees.py . 6 --assign
  assign-run3m1-20261221.txt --budget 24` (solver 20261218S + retry rule, 6 lanes, same as 12-19). These families
  have now failed every whole-family pass up to 3,600 CPU-s, so trees are the next tool for them.
- **run5 on the GB10s (12-20 20:53Z–23:39Z): 949 of 951 families at 300 CPU-s, 13 refuted, all 13 CERTIFIED at home
  (by 22:19Z), 0 zeros, 78.5 GB10 CPU-h (~6 per refutation).** Refutation times 12–289 CPU-s. Both boxes switched to
  parked trees when the pass ran dry; both were later outbid (00:31Z, 01:09Z) and replaced by gb10q (01:27Z, 01:49Z).
  y465_155-93-31_f4_a371 and _a61 were never claimed by a box (not yet explained); the M4's `hunt5.py` runs them.
- **run4 at 02:05Z: 2 refuted of 109** (y240_120-80-80_f2_a169 at 2,030 CPU-s, y360_180-60-40_f2_a199 at 2,385),
  108.2 CPU-h. With run3-m1's 0 of 56 (56.0 M1 CPU-h), the 3,600 s rung at 282 cost (108.2 + 56.0) / 2 =
  **82.1 CPU-h per refutation**, 54 on the M4 alone. (Corrected 12-21: first written as ~54 for both machines, which
  dropped the M1's zero-yield hours.) run2's last 2 checks passed at 02:16Z and 03:03Z: all 31 refutations of the
  300 s and 1,200 s passes at 282 are independently checked.
- **~03:25Z, the owner: "Yea do the 1200s pass once ready" → run6** (1,200 CPU-s, 283–286): 913 families (run5's timeouts
  still open, `mklist6.py`; 25 more closed by restriction since run5 began). `zq.json` points gb10q at run6 (new boxes
  only; the box on trees keeps them). `run6.sh` replaced `run5.sh`'s main shell (stopped in its run4 wait loop, the
  same hand-over as run4.sh → run5.sh): run4's end → run5's 2 unsolved → run6 on the M4 → production resumes.
  `health_check.py` now watches `run6.sh` (backup `health_check.py.bak-20261221-run6`).
- **04:28Z: both GB10s moved from parked trees to run6.** gb10q chose a box's mode only at its gate, so the two boxes
  rented at 01:23Z and 01:45Z (when run5 had nothing left) kept parked trees while run6's 913 families waited for the
  M4, still on run4. Their trees were weak: 3 parked at budget in 3 h, none closed, every estimate `inf`. Fix
  ([`results/gb10q-20261218/README.md`](../experiments/solver-and-machines/gb10-queue.md)): a box on trees whose pass has at least 76 unclaimed families stops its trees
  cleanly (state saved, B rows, first in line for the next box) and starts zdrive. Both switched within 3 min (6 trees
  saved, 2 queued trees released) and claimed 304 families. run6 should now end around 10Z with the M4 joining at
  ~05:30Z, instead of ~01Z on 12-22 on the M4 alone.
- **The admin console is public (the owner 12-21: fine to mention in the docs).** Built 12-20 at the owner's request: a read-only
  site that shows every family's status (closed = full certificate, solved = 5% sample, refuted = proof check pending,
  candidate = a zero awaiting independent verification), its trees and passes, the machines at work and the compute
  history. A Python collector reads the ledgers and run logs (never writes them) → Spring Boot + SQLite on the M4 →
  React. The 12-21 review gave it one definition of closed (the family index first, then newer checker verdicts),
  tree CPU that counts a retried case once, and a zero alarm on every page. Source: github.com/benfff85/ramsey-console (GPL-3.0).
- **Z1 (distance / Toeplitz colourings) tooling built, not run (the owner 12-21: "implement the solver and verification, only
  trivial POC compute, cover the console").** Plan `docs/superpowers/plans/2026-12-21-toeplitz.md`; spec = the
  30-day plan's §4 Z1, §10 and the Z1 amendments. Edge {u,v} takes the colour of |u−v| (n−1 variables, no d/n−d
  folding), so the search is over one colour list per n. Two arms, both still unlaunched:
  - **prefix:** n = 282, k = 8, distances 1..L fixed to Paley(281)'s QR list, L = 270, 260, … at 8 CPU-h each;
  - **reach:** k = 8, n = 200 upward with nothing fixed, 1 CPU-h each, 200 CPU-h reserve. Stops at once on a
    checked UNSAT, because a colouring of n+1 vertices restricts to one of n.
  - **Built:** `perm_sat_up --toeplitz` (production solver S plus one input mode; cert = R/B cliques, Z witnesses);
    `check_toeplitz.py` (rebuilds the CNF, checks every record, LRAT via cadical + lrat-check, fails closed);
    `toeplitz_gate.py` (§10 gate: Paley controls, registry, preserve → stop → alert → four-counter recount);
    `run_toeplitz.py` (two-arm runner, CPU budgets, guards, heartbeat, dry run by default);
    [`docs/toeplitz-runbook.md`](../experiments/toeplitz.md); and a console panel plus history series (ramsey-console, uncommitted).
  - **k = 4 controls (the only compute, seconds):** Paley(17) passes as a witness; n = 18 gives a checked UNSAT
    (R(4,4) = 18); K4-free distance colourings: 27, 13, 9, 1, 2, 1 at n = 10, 12, 13, 14, 15, 16. Paley(17) and
    Paley(281) share distances 1..4 (1101), so a wrong-base test needs L ≥ 5.
  - **Self-review fixes, test first:** a 282 witness is preserved and alerted before its proof check; a stopped
    attempt whose certificate already holds a Z record raises an alert; the heartbeat continues through long checks.
    Tests: 42 Python, 25 crate, 31 collector, 9 Maven. Mutants caught: 12/12 checker, 11/12 gate (one equivalent),
    27/27 runner, 12/12 collector.
  - **Open:** no global stop interface exists. A 282 witness writes Z1's own ZERO-STOP and an alert; stopping
    production is manual.
- **12:15Z: run7, a 3,600 CPU-s pass over the 866 still-open run6 timeouts at 283–286, on the GB10s only** (the owner:
  "Raise the cap $2, use both GB10s for the 3600 pass only if you can get them cheap").
  - gb10q's cap is now $5; the $0.03/h ceiling is unchanged. The M4 stays on production.
  - **Final run6 figures:** 909 families run plus 4 closed by restriction from certified 282 parents.
    - 39 refutations (4.3%), at 7.6 CPU-h each against run5's 6.0, so yield held up as the cap quadrupled.
    - 870 timeouts; 0 zeros.
  - Both cheap GB10s were outbid by 12:19Z, and the rest cost $0.053–0.072/h all-in, so run7 waits for a cheap box.
- **12:40Z: the M4 moved from production trees to run7** (the owner: "Yes").
  - **Why:**
    - M4 tree closures fell from 25 to 15 to 3 a day as the median triage of the closed families rose from 32 to
      40 to 50 CPU-h.
    - Today's queue is triaged at 51–55 CPU-h, and its trees parked early with no estimate.
    - run7's expected cost is 23–50 CPU-h per refutation.
  - **Driver:** `run7.sh` runs 18 jobs. At the 200-family checkpoint, fewer than 4 refuted stops the M4's share and
    resumes production. The full pass is about 2 days on the M4 alone.
- **~20:10–21:05Z: the owner lets run7 run to its end, with any GB10 within $0.03/h; daily backup set up.**
  - Claude had suggested stopping run7 after 286: all 19 run6 refutations at 283/284 belong to families whose 282 parent
    was already solved with a 5% sample, and the other 383 gave none. The owner chose the full pass. At 14.4 families an hour
    the M4 alone needs about 45 h more (641 left at 20:29Z).
  - gb10q now retries a refused machine every market check (was 30 min) and prices upload by the work, so two machines
    with dear upload can join a pass ([`results/gb10q-20261218/README.md`](../experiments/solver-and-machines/gb10-queue.md), 12-21 20:46Z).
  - `single-flip-check` had no backup. It is now copied to the external NVMe once a day ([`05-tools.md`](05-tools.md)).
  - **Certification wording (the owner):** 5% sampling is enough. A sampled tree may be called certified with the caveat shown,
    "certified (5% sample)". The ledgers and public pages still use the old split.
- **22:40–23:35Z: the test below 282 set up; the M1 started on it** (the owner: "When run 7 completes throw all m4 and gb10 compute
  at the < 282 zeros, add those families to the console as well, move the m1 to them now"). [`results/below282-20261221/`](../experiments/below-282.md).
  - **Controls changed the design.** The pass settings find known Paley colourings in families of 30–70 parts within
    seconds (5 of 6) and miss all 9 with 120 parts or more, with or without lex, `sat` or default (300 CPU-s). So a
    timeout at 120+ parts is weak evidence of emptiness. That includes the `sat` passes on the open 282 families
    (102–200 parts; first written here as 101–224); their refutations are unaffected.
  - **Census:** every family with at most 100 parts on 140–281 vertices (60,839). **Sample:** ~3,500 larger ones.
  - `run8.sh` replaced `run7.sh`'s main shell: the end of run7 on the M4 now starts this test, not the 282 trees.
  - Console: a "Below 282" page with its own table, so the 282–286 counts are unchanged.
  - **M1 slip:** SIGTERM to `m1trees.py` leaves its `cube_tree.py` running; both jobs ran for ~8 min until the tree was
    stopped directly. Stop both next time.
- **23:37Z: the first colouring below 282,** on 185 vertices: y148_148-37_a75 (111 parts, 14 CPU-s, M1), recounted.

## 2026-12-20

- **12-20 02:51Z: C3 complete, 81 of 81 FAMILY CERTIFIED BY TREE, 0 failures** (M4 35, M1 46; 251,622 leaves,
  834 solve CPU-h, 267 check CPU-h). Last base y240_240-40_a49 (14,302 leaves). y440_a199, the base that twice
  filled the M1's disk, passed on the M4 at 16 jobs in 77 min. Production resumed 02:52Z by `resume_after_c3.py`
  (it checks 81 certified and 0 failures first).
- **12-20 ~04:00Z: family names made reproducible for outsiders.** The owner asked whether an outside researcher could read
  `y440_220-40-20_f2_a199` from ramsey-docs alone: roughly, but not exactly (N = lcm was undefined, "copies" was wrong,
  the multiplier's role and the dot numbering were unstated, and no generator files were public). Fixed in the PRIMER
  and the index guide, and [`data/families/`](../data/families/README.md) now holds the generator, both family files and a verifier that rebuilds all
  3,209 lines from their names (all exact; parts match the index).

### 12-20 05:15 – 10:10 UTC: Sonnet swarm; lane sweep; zero hunt refutes 13 families (all certified)

- **Brainstorm.** 10 Sonnet subagents read MAP.md and the plan. Seven ideas were agreed and written to
  `ramsey/sonnet-swarm-brainstorm.md`; Codex commented at its bottom. The owner: "Yes do 1 and 2", meaning the zero hunt on
  the 259 open 282 families and the M4 lane-count measurement. Production was paused for both
  (`a3/PAUSE-PRODUCTION` 05:12Z → 07:26Z).
- **Lane sweep (05:2xZ, [`results/lanesweep-20261220/`](../experiments/solver-and-machines/lane-sweep.md)).** ABCCBA arms of 14/18/22 lanes on identical reference cubes,
  300 s measured each. Delivered M4 lanes: 14 → 21.80, 18 → 22.21, 22 → 21.77. Flat within ~4%; 14,547 solves, 0 bad.
  **The M4 stays at 18.**
- **Seed smoke test (05:51Z).** `PERM_UP_SEED=1` made `sat` miss the Paley(281) zero in 2 of 3 labellings within
  300 CPU-s (unseeded: 0.1–0.4 s). The hunt ran unseeded. A false desktop alarm fired from the control and is
  annotated; alarms now need n ≥ 282.
- **Zero hunt (06:02–07:25Z, [`results/zerohunt-20261220/`](../experiments/wave-3/whole-family-passes.md)).** 259 families, `sat`, lex 256, 300 CPU-s cap, 18 jobs,
  21.4 CPU-h. **0 zeros**, 246 timeouts, **13 UNSAT**. Seven of the 13 were parked trees that had used 73.1 CPU-h
  between them.
- **Certification (07:27–09:57Z).** `check_perm_cert.py`: **13 of 13 CERTIFIED** (LRAT). Open at 282: 259 → 246.
  Code `C` rows went into `a3/ytrees.tsv` so that no runner restarts them, and `tally.py` now exempts certified
  families.
  - Cost of the 2.5 h gap: a fresh M4 tree closed y840_140-60-40-40_f2_a449 08:05–08:59Z (2.8 CPU-h duplicate).
- **Found while marking them.** 24 families claimed for the M1 on 12-10 (`m1/assign-20261210.txt`) never ran and
  still carry `started m1` claims, which keep the M4 fresh queue off them. Three of the 13 refuted families were among
  them.

### 12-20 10:10 – 17:55 UTC: the whole-family `sat` pass ladder becomes the first tool for open 282 families

- **The owner, ~12:30Z, on the recommendation of a longer pass: "Yea try it."** run2 = 1,200 CPU-s per family on all 241
  open 282 families ([`results/zerohunt-20261220/`](../experiments/wave-3/whole-family-passes.md), `run2.sh`). Production paused 12:37Z; four tree runs stopped
  with their state saved (code 5).
  - Phase A (the first 36 of a fixed shuffle) refuted 6 by 13:23Z, so phase B ran.
  - **17:51Z: 241 solved, 18 refuted, 223 timeouts, 0 zeros, 77.9 CPU-h** (4.3 CPU-h per refutation). The 18 came
    at 340–1,109 CPU-s, in five family types (160-120 ×6, 168-112 ×4, 155-124 ×4, 155-93-31 ×3, 155-62-62 ×1).
    11 were parked trees with 118 CPU-h already spent. Marked code `C` pending at once (`mark_c.py`).
- **15:12Z: the M1's 8-family cheap list ended.** It closed 2 (5% sample checks) and parked 6 in ~38 h. The health
  check did not flag the idle M1 (its rule allowed "list done"); fixed 15:5xZ: it now flags an idle M1.
- **15:45Z: the M1 starts run3-m1,** 3,600 CPU-s on run2's early timeouts, to measure the cap curve. Paley(281)
  control first (0.5 s). 4 jobs, then 6 from 16:36Z (the owner noticed the fans were off: the E-cores were idle).
- **~16:50Z, the owner, after the numbers (3.9 CPU-h per refutation against ~115 for the M1's trees): "once ready go right
  to the 3600s full family pass, make sure all the docs are updated with this full family pass approach."**
  - `run2.sh` stopped by hand (shell only) so that it would not resume production; `run4.sh` took over.
  - The M1 keeps the first 56 of run2's timeouts; **17:51Z run4 starts on the M4 with the other 164** (3,600 CPU-s,
    18 jobs), production still paused. run4.sh pulls the M1's results every 5 min, marks refutations pending,
    certifies alongside (run2's 18 first) and resumes production when run4 ends (expected ~03–04Z 12-21).
  - Plan amended (§3 and §5 A0): the pass ladder 300 → 1,200 → 3,600 s comes before more tree budget.
- **gb10q:** a cheap Korean GB10 (m156024, $0.0299/h) was back for parked trees from ~14:50Z; spend $1.03 of $3.


### 12-20 20:30 – 20:50 UTC: the pass ladder extends to 283–286, and GB10s join it

- The owner asked how many families the approach had closed and whether the GB10s had the best work lined up. Counts:
  32 refuted at 282 (run1 13, all certified; run2 18, 5 certified so far; run4 1 by its 36th solve), and 21 more at
  283/284 by restriction. The GB10 queue was not optimal: all 109 parked trees in it were also waiting for tonight's
  3,600 s solve (88 not yet solved), and the 951 open 283–286 families had never had a whole-family pass. The owner: "Yes"
  to all three proposals:
  1. gb10q skips trees whose family is still waiting in run4/run3-m1 (25 of 109 eligible at 20:34Z);
  2. gb10q whole-family mode: a box runs `zdrive.py` (19 one-thread `sat` solves) on families it claims from
     `zerohunt-20261220/run5/claims/`, which it shares with the M4. Records and certificates come home every 5 min,
     certification is at home, and a zero raises the alarm and halts. A box with no pass work left takes trees;
  3. `run5.sh` replaced `run4.sh`'s main shell (stopped by hand at 20:46Z). When run4 ends (~03Z) the M4 runs
     `hunt5.py` on the 951 families at 300 CPU-s, then resumes production.
- Tested on the Mac before use (fake box; Paley control, an UNSAT family, a timeout; the claims; certify).
- A bug in the first `mklist5.py`: it rebuilt a 4-way set union inside a comprehension for each of 2,674 families,
  and ran for 9 min. Hoisted, it takes 48 s.

## 2026-12-19

### 12-19 03:10 UTC: production on the retry rule; GB10 closures

- M4 runners switched to solver 20261218S + `--split-at-cpu 30 --retry-seeds 1` (the tested combination; −48% on
  y720, −24% on y840 vs P2's CPU-cap arm, −39% both; complete data, each tree 5% sample-checked). Rollback `a3/ytrees6.py.bak-20261219-preretry`. Budget/estimate count
  retry CPU. GB10 kit rebuilt on S; the running GB10 switched in place 03:27Z (S built on the box, smoke-tested
  equal to A unseeded on 4 reference cubes, trees re-queued with state saved).
- gb10q: three closures by 02:15Z (y1680_a209, y660_a109, y336_a125), all 5%-sample checked at home; outbids after
  58 min and 10 min, recovered with ≤ 5 min lost; rsync exit-24 fix (02:02Z). Spend $0.077 at 02:54Z.

### 12-19 ~04:15 UTC: outside review

- Another model's review (via the owner) found: the tree test's trees were 5% sample-checked, not certified (two summarizers
  matched "CERTIFIED" inside "CERTIFIED WITHIN UNITS"); several tools summed `cpu` without `retry_cpu`; two trees is a
  small sample; the decision table and the public priorities had drifted. All verified and fixed (plan §12 entry).
  `p3tree/fullcheck.py` will fully check both retry trees once P2 exits.

### 12-19 05:43 – 12:00 UTC: full certification of the retry trees; two faults found

- P2 finished 05:43Z: CPU cap alone vs wall cap −14.9% on the two trees (9.22 vs 10.84 CPU-h), just under its 15% gate;
  the deployed retry rule includes the cap. `p3tree/fullcheck.py` then fully checked both retry-arm trees on P2's two
  lanes: **y840_140-60-40-40_f2_a169 FAMILY CERTIFIED BY TREE 06:38Z, y720_180-80-20_f2_a161 07:55Z.**
- gb10q closed 8 more trees (13 in all, $0.231), but two 5% sample checks FAILED (y224_224-56_a127 06:17Z,
  y480_160-120_a49 08:50Z). Found at the 11:40Z check-in: stale half-written M4 certificates that the controller took
  for complete ones; 59 stale leaves in 18 trees. Fixed and repaired 11:51–11:53Z (gb10q README "Stale certificates").
- The M1's C3 runner stopped at 04:58Z on its disk guard (largest base, 6 jobs) and sat idle until 11:56Z, when it was
  restarted with 4 jobs and an 8 GB floor. C3 at 57/81 FAMILY CERTIFIED, 0 failures.
- Production under the retry rule, first 8.7 h: 6 of 11 new trees closed in their first pass (vs 6 of 18 just before,
  on slightly easier trees). Early.

### 12-19 12:00 – 15:40 UTC: the certificate repair finishes clean; the M1 re-split; Korea GB10s back

- **Outcome (15:37Z): repaired, nothing wrong.** All 13 closed trees re-solved their stale leaves at home (3.4 h of
  tree runs, 2 lanes) and each re-passed its 5% sample check; then all 41 re-solved leaves (with the closed
  descendants of those that split) were checked one by one: **41 of 41 CERTIFIED WITHIN UNITS**. Two hiccups, both the
  6-hourly bookkeep's `compress_sampled.py` gzipping a tree's certificates once no process named it: y420_a181's check
  ran on half-compressed files (rc 1; rerun by `repair_followup.py`, passed 15:36Z), and 6 of a127's leaves read as
  'no output' in the one-by-one check (rechecked from decompressed copies by `repair_recheck.py`: 6 of 6). Of the 5
  parked trees, y168_a55 and y248_a185 have since closed on the GB10s with every certificate complete; y660_a89,
  y372_a61 and y840_a419 re-solve theirs when resumed.
- **M1 C3 stopped again 12:59Z** (8 GB floor, 4 jobs, same base y440_a199): heavy-leaf bases need ~45 GB of temporary
  proofs. Re-split 13:50Z: the M1 takes the 15 light bases (`queue-m1c.tsv`), the M4 the 7 heavy ones on the NVMe.
  y440_a89 FAMILY CERTIFIED on the M1 at 15:24Z. C3 at 61/81.
- **GB10s:** both Korea machines back 13:35/13:41Z at $0.0299/h; 16 closures so far for $0.32. Value read: the gate's
  23 M4-eq is against 12-08 reference times; like for like a box is ~16, one M4 Max (the owner: as expected).
- **Vast market recorder** started 13:53Z (`scripts/vast_market_recorder.py`): the whole raw market every 30 min to the
  NVMe, ~150 MB/day.
- **C3 76/81 at 22:40Z** (M4 30, M1 46; 0 failures). The M1's light queue ended 22:25Z; the 5 heavy bases stay on the
  M4 at 16 jobs (all 81 expected ~03:00–03:30Z 12-20); `tail_jobs.py` raises the last base to 16 jobs.
- **M1 on fresh 282 families from 23:05Z** (the owner): the 8 cheapest unclaimed (triage 45.7–48.1 CPU-h), solver 20261218S
  + retry rule (first use on the M1; reference probe bad 0, clause counts identical, 1.09 M4 lanes/lane), 6 lanes,
  24 M1 CPU-h budget. `m1trees.py --assign`, retry CPU now counted; `m1assign.py --cheapest`.

## 2026-12-18

**2026-12-18, 01:42 UTC.** The owner adopted a new [30-day plan](../archive/plans/2026-12-18-30-day-plan.md), running to
January 16, after two rounds of review. Plan v5's remaining calendar is replaced.
- **What changed:**
  - All 168 fresh 282 families are estimated at 25+ CPU-h, so the fresh queue is expected to give about 40–50 more
    finished searches and leave about 270–290 parked trees.
  - Offline tests of the split choice and a CPU-time cap come before any rented burst.
  - Certification is priced by pilots. The owner approved full checks of 10 restriction-linked bases as an exception
    to the 5% sampling policy; they cover 29 names.
  - The M4 ladder retires after the worker comparison.
  - Distance (Toeplitz) colourings get a time-boxed search with a candidate gate. All 30 Paley(281) prefixes from 251
    to 280 vertices pass the simple non-circulant distance test, so the test alone cannot mark a colouring as new.
- **Restriction links:** `restricts_to()` on the generators confirmed all 151 links from 79 sampled 282 trees to open
  families at 283 (79) and 284 (72).

**2026-12-18, 10:18 UTC.** The owner ended the [M4 worker trial](../experiments/solver-and-machines/worker-count-trial.md)
11.9 hours in and kept **20 workers** (14 exact search, 2 ladder, 4 proof replay) permanently, in place of 26.
- **Measured:** 1,469 vs 1,190 completed subtrees per hour at the same solver CPU (10.5 cores). The median CPU
  before a timeout rose from 18.5 to 23.7 s, steady every hour, and splits fell from 34% to 25%.
- **Why it ended early:** the queue serves the easiest families first. Families started in the trial needed a median
  30.8 CPU-h by triage estimate, against 26.2 in the baseline. Two hard hours took the running rate below the
  planned 1,520-per-hour bar, which would have restored 26 workers on a biased comparison.
- The trial settings are protected against an automatic restore. Plan backtests (P1–P3) may start once their inputs
  are ready.

**2026-12-18, 11:48–12:26 UTC.** Both ladders were retired (the M4's last two runs and all three M1 slots), since
no run was near its bar. Then the [P3 restart screen](../experiments/wave-3/parked-tree-tests.md) ran.
- **Setup:** 20 hard pieces from four parked trees, each solved by the default search plus 8 seeded searches at
  30 CPU-s.
- **Result:** the default closed 1 piece. On the other 19, seeds closed 14 (74%), and 85 of 152 seeded runs (56%),
  median 13.2 CPU-s.
- **Checks:** 10 seeded proofs passed `check_perm_cert_cube.py`.
- **Why:** a timeout is often bad luck, and a fresh seed closes about half of them. One seeded 30 s retry before
  splitting is now the leading engine change, pending a tree test.

**2026-12-18, 14:06–14:17 UTC.** The owner paused the proof replay at cube 919 of 14,225 (historical and long282
done). This freed its four lanes for the two most time-sensitive items:
- **The retry tree test:** both P2 trees replayed with one seeded retry before each split, via the new
  `cube_tree.py --retry-seeds`. The owner pre-approved a production switch if it saves at least 15% of solve CPU.
- **The C3 pilot:** full checks of 10 sample-checked 282 trees whose 19 open siblings at 283–284 restrict to them,
  29 names for 9.80 solve CPU-h.

**2026-12-18, 17:10–18:25 UTC.** Five things happened in this window.
- **The C3 pilot passed 10 of 10.** Checking cost 0.42× the solve CPU (range 0.23–0.63).
- **The owner approved full checks of all 81 remaining sample-checked bases, on home machines only.** Vast was
  considered and rejected. A full check is itself the trust step, and its LRAT proofs run to gigabytes per case, so a
  rented box's verdict could not be re-verified at home.
- **The M1 was moved from tree search to checking.** Its costly 282 block (triage 60–68 CPU-h per family) had parked
  16 of 16 trees since 12-10 without a closure. The machine now checks the 40 cheapest bases, then takes the M4's list
  from its most expensive end, coordinated by claim files ([`results/c3-main-20261218/`](../experiments/wave-3/full-certification.md)).
- **The retry tree test.** Identical searches cost 1.19× more CPU in the later arm, so CPU-seconds on the loaded M4
  are not a fixed unit. The gate now adjusts for this per tree. The early read is near break-even, not P3's size of
  win: most top-level timeouts have cheap subtrees.
- **A stale ledger was fixed.** `implied_closures.py --all` had been crashing since 12-16 on list-valued JSON lines,
  and `bookkeep.sh` hid this (stderr discarded, pipe exit status). The fixed run gives 1,152 implied closures
  (+21, including the pilot's 19).

### 12-18 22:47 – 12-19 00:25 UTC: retry rule clears the gate on y720; suggestd reaper; gb10q live

- **Retry tree test:** y720 complete in both arms: retry 3.48 solve CPU-h vs cpu arm 5.83 (−40% raw, −48%
  speed-adjusted at 1.157); 89/133 retries closed. The early "break-even" read came from the easy cubes finished first;
  the gain is in the deep tail (44 vs 278 splits). y840's cpu arm (P2) finishes overnight; no switch until it does.
- **C3:** 27/81 FAMILY CERTIFIED by 22:53Z, no failures; estimate all 81 ≈ Sun 12-20 evening ET (±8 h).
- **M1 suggestd:** respawns ~4 min after a kill and spins again; `suggestd_reaper.sh` kills it every 15 s (the owner's idea).
- **gb10q (the owner: ≤$0.03/h, 20 GB, $3 total, several hosts ok):** controller + kit in [`results/gb10q-20261218/`](../experiments/solver-and-machines/gb10-queue.md)
  (README). Home side tested on a scratch y105 tree (merged tree FAMILY CERTIFIED, 1,036 leaves; crashed-merge resets
  cert-less cases). First box: machine 156024, bid $0.0241/h, gate per_thread 1.223 = 23.2 M4-eq, same_clauses 1.0,
  4 parked trees out under locks; cert pulls remove finished certs from the box.
