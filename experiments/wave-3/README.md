# Wave 3: the main search at 282–286

[Experiments](../README.md) · [Live status](../../STATUS.md) · [Primer](../../docs/PRIMER.md) · [Plan](../../PLAN.md)

**The question.** Take a rotation that turns several circles of points at once, where the circles have *different* sizes, and
perhaps leaves up to four points fixed. Is there a K8-free colouring of 282 to 286 points that such a rotation leaves unchanged?
One on 282 or more points would prove R(8,8) ≥ 283.

**Why these.** They came third in the prescribed-symmetry search, after equal circles (waves 1 and 2). They are the largest set
of structured families near 282 that nobody had searched, and they have 61 to 200 parts, at the edge of what the solver can do.

**The answer so far.** No K8-free colouring. Most families are ruled out:

<!-- w3status:begin -->
Counts as of 2026-12-26 19:31Z, from the [ledgers](../../ledgers/README.md):

| Vertices | Families | Direct proof | Full tree | Certified (5% sample) | Restriction | Open |
|---:|---:|---:|---:|---:|---:|---:|
| 282 | 808 | 289 | 232 | 129 | 39 | 119 |
| 283 | 711 | 181 | 0 | 71 | 328 | 131 |
| 284 | 585 | 142 | 0 | 65 | 268 | 110 |
| 285 | 28 | 5 | 0 | 2 | 0 | 21 |
| 286 | 542 | 180 | 0 | 16 | 12 | 334 |
| **All** | **2,674** | **797** | **232** | **283** | **647** | **715** |
<!-- w3status:end -->

## How the families were attacked

| Step | When (2026) | Limit | Families tried | Ruled out | CPU-hours per family ruled out |
|---|---|---|---:|---:|---:|
| [First pass](first-pass-30s.md) | December 6–7 | 30 s | 2,674 | 640 | – |
| [Second pass at 282](second-pass-300s.md) | December 7 | 300 s | 590 | 37 | – |
| [Zero sweep](zero-sweep.md) with other solver settings | December 10 | 20 s | 1,756 | 2 | – |
| [Case trees](cube-trees.md) at 282 | December 7–21 | 12 CPU-h, then more | about 535 | 232 in full, 70 on a 5% sample | about 2 at first; over 100 at the end, counting the trees that stalled |
| Restriction from 282 to 283–284 | throughout | none | – | 524 | none |
| [Whole-family passes](whole-family-passes.md) at 282 | December 20–21 | 300, 1,200, 3,600 s | 259 | 13, 18, 3 | 1.6, 4.3, 73 |
| [Whole-family passes](whole-family-passes.md) at 283–286 | December 20–22 | 300, 1,200, 3,600 s | 951 | 13, 39, 32 | 6.0, 7.6, 27 |
| [Smaller families inside them](orbit-restriction.md) | from December 23 | case trees | see the report | 70 on the first day | about 2 |

## What we learned

- **Easy families fall at once, and hard ones hardly at all.** Each fourfold increase of the time limit settled about 4% of
  what was left.
- **The big savings came from structure, not speed:** symmetry breaking, [removing copies](isomorphism-classes.md), and
  restriction. Tuning gave little ([where the time goes](cube-tree-cost.md)).
- **A family is about as hard as its extensions.** At 283–284, all 19 families ruled out by the 1,200 s pass had a 282 parent that was
  already solved. The other 383 gave none.
- **A stalled case is usually unlucky, not hard.** One retry with a new seed before splitting [halved the cost](parked-tree-tests.md) of one test tree
  and cut the other by a quarter.
- **A smaller family can settle many larger ones.** Delete a circle, and a colouring would survive. [One proof of a CPU-hour](orbit-restriction.md) ruled out ten families.
- **A timeout says little.** In families of 120 or more parts the solver missed every known colouring we tested
  ([controls](../below-282.md)). Most families still open at 282 are that large.
- **The proofs hold.** All 81 trees that had been checked on a sample were [checked in full](full-certification.md) in December, with no
  failures.

## What comes next

Case trees on the [smaller families inside the open ones](orbit-restriction.md). An empty one rules out every larger family that contains it. The trees on the 282 families themselves are paused.
Some of the smaller families may have a colouring themselves, and then a larger one has to take their place.

## Reports

| Page | Dates | In short |
|---|---|---|
| [Symmetric sub-families of wave-3 timeouts](sub-families.md) | 2026‑11‑20<br>to 2026‑11‑29 | 177,580 sub-families from 11,104 wave-3 parents, first pass at 15 s; a 120 s sample certified 5 of 8. One rejected certificate was re-run and certified. |
| [Wave 3, first pass: 30 seconds each](first-pass-30s.md) | 2026‑12‑06<br>to 2026‑12‑07 | Wave 3's 2,674 families at 282-286 get a 30 s lex first pass: 640 complete and certified, 2,034 timeouts, 0 zeros, no rejected or uncertified certificates. |
| [Wave 3 lex rerun: the first plan](lex-rerun-plan.md) (superseded) | 2026‑12‑06<br>to 2026‑12‑07 | Lex 120 s rerun plan for 11,104 wave-3 timeouts in 112 batches; split on 12-06 so 282-286 runs separately and 287-300 stays here. |
| [Long whole runs at 282–286](long-runs.md) | 2026‑12‑06<br>to 2026‑12‑16 | Runs of 2 to 24 hours on the hardest circulant, Cayley and coset families: a few classes certified closed, the rest left for cube trees, which proved cheaper. No zeros. |
| [Cube trees: method, usage and results](cube-trees.md) | 2026‑12‑07<br>to 2026‑12‑14 | The tool that splits a family into cases, solves each one and certifies each leaf. At 282 vertices a split solve cost 0.37× a whole run, proof checks included. Later sections cover budgets and 5% sampling. |
| [Which families are copies of each other](isomorphism-classes.md) | 2026‑12‑07 | Isomorphism classes of 56 families at 282–286: 22 classes, only 14 new from long282. Relabelling changes solve time up to 3.2×; add2.py screens new families. |
| [Splitting a family without losing its symmetry breaking](lex-aware-splitting.md) | 2026‑12‑07 | Each case keeps the lex-leader clauses, so case zeros cover the whole family. Tests pass; fixed splits are unbalanced, so adaptive splitting is needed. |
| [Long runs: the 24-hour tier](long-runs-24h.md) | 2026‑12‑07 | 24 h lex tier at 282–286, stopped 12-07 after 7.5–9.6 h: all 9 open classes, 0 zeros. Leftover CPU went to cube trees, which beat whole runs. |
| [Long runs: the 8-hour tier](long-runs-8h.md) | 2026‑12‑07 | 8 h lex tier: 2 of 15 runs closed (13%, below Gate 3's quarter), g285_s4_16_1_m59 and g282_s6_18_1_m94, both certified. The rest went to cube trees. |
| [Wave 3 at 282, second pass: 300 seconds each](second-pass-300s.md) | 2026‑12‑07 | 300 s with lex on the 590 wave-3 families then open at 282: 37 closed and certified, 553 still open, no zeros. |
| [Where the cube trees’ CPU time goes](cube-tree-cost.md) | 2026‑12‑10 | Five read-only scripts measuring where cube-tree CPU goes in wave 3: certification share, split waste, clause-count AUC (circular), capped-leaf CPU distribution, and checker cost. Writes nothing. |
| [Wave 3 at 287–300: first pass, paused](orders-287-300.md) | 2026‑12‑10 | The same families on 287–300 vertices, re-queued on 2026-12-10 after removing those closed by restriction. Paused: work at 282–286 comes first. |
| [Zero sweep over 19,461 open families](zero-sweep.md) | 2026‑12‑10 | Zero-search sweeps of 19,461 open families with CaDiCaL's sat configuration (12-10) found 0 zeros; 518 refuted families certified as closures. |
| [Full proof checks of 81 sampled trees](full-certification.md) | 2026‑12‑18<br>to 2026‑12‑20 | Full tree certification of the 81 remaining sampled 282 bases, all done 2026-12-20 02:51Z: 81 of 81 certified, 0 failures, checked on home machines only (M4 and M1), not Vast. |
| [Tests for stalled trees: retry before splitting](parked-tree-tests.md) | 2026‑12‑18<br>to 2026‑12‑19 | One retry with a new seed before splitting closed 74% of the hard pieces and cut whole-tree CPU by 48% and 24%, so it has been the rule since 2026-12-19. The test of better split choices (P1) has not been run. |
| [Whole-family passes at rising time limits](whole-family-passes.md) **(live)** | 2026‑12‑20<br>to 2026‑12‑22 | Each open family solved whole with CaDiCaL’s `sat` settings, at 300, 1,200 and 3,600 CPU-seconds. At 282 they refuted 34 of 259 families and at 283–286 the first two refuted 52 of 951, with no zeros. The cost per refutation at 282 rose from 1.6 to 73 CPU-hours. |
| [Ruling out families by a smaller family inside them](orbit-restriction.md) **(live)** | 2026‑12‑23 | An empty smaller family rules out every larger one that contains it. 17 open families at 282-286 fell at once, and one tree of 1 CPU-hour ruled out 10 more. Case trees on 56 smaller families are running. |
