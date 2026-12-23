# Ruling out families by a smaller family inside them (2026-12-23)

> **Live page** · 2026-12-23 · [Wave 3: the main search at 282–286](README.md) · [Home](../../README.md)
>
> **In short:** Deleting whole circles, not only fixed points: 17 open families at 282-286 closed at once. About 110 smaller families would cover 198 of the 216 left at 282; they are being solved.

**The idea.** Delete whole circles (orbits), not only fixed points. A K8-free colouring with symmetry G stays K8-free on any union of G's circles, and keeps the
symmetry there. So if the family on fewer circles is empty, the larger one is too. `scripts/implied_closures.py` had used this for fixed points only.

**Result so far:** 17 open families at 282–286 contain a family that the test below 282 had proved empty (282: 1, 283: 2, 284: 2, 286: 12). All 17 deductions pass
`check_restrict.py` (edge orbits compared directly; a wrong pair is refused). Their 12 smaller families were solved again with proofs kept, and all 12 are CERTIFIED.
In the ledger since 13:45Z.

**What is left at 282:** 216 families. Smaller families on 190 points or more, not yet tried, would cover them as follows (greedy cover):

| Largest size allowed (parts) | Smaller families needed | Open families covered |
|---:|---:|---:|
| 90 | 26 | 82 |
| 110 | 53 | 132 |
| 130 | 90 | 175 |
| 150 | 111 | 198 |

**They are not easy.** At 60 CPU-s: 36 of 36 single circles of 217–261 points (63–77 parts) timed out, and 28 of 28 with several circles (up to 130 parts). Below about 180 points single circles
do have K8-free colourings (10 found on 170–176 points), so those cannot rule anything out. Six single circles are running for an hour each (`single6.jsonl`).

**How a closure is made safe** (`scripts/orbit_closures.py`, run in the bookkeeping)
- Both families are read from the files the solver and the checker used. A certificate is tied to its file by SHA-256.
- Two checks must agree: every symmetry of the small family is matched, point by point, by one of the large family; and every part of the small one lies inside one part of the large one.
- `consistency.py`: 2,198 real colourings below 282, cut down in all 14,615 ways. 2,157 of the smaller families were known to have a colouring, 7 had timed out, 12,451 had not been tried, and none was one we call empty.
- `scripts/test_orbit_closures.py`: small cases against brute force, wrong pairs and altered files refused. Six deliberate breaks of the program were caught.
- Two of the 12 smaller families are also proved empty without symmetry breaking so far (`nolex.py`).

**One gap to remember:** on a single circle, multipliers a and −a give the same family, and `drive.py` solves only one of them. `orbit_closures.py` accepts only the exact one.

**Files:** `restrict.py` (lists every restriction and what is known, `restrictions.tsv`), `check_restrict.py`, `solve.py` (census settings, every proof kept), `certify.py`, `checks/`.
