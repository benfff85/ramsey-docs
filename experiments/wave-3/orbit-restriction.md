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

**Whole solves fail on them.** 0 answers in 106 tries of 300 CPU-s, and 0 in 34 of 3,600.

**Case trees work, if the first split is deep enough.** At depth 14, 13–20 of 20 sampled cases close within 30 s (`price.py`, `price.tsv`). For the open families at 282, 0–4 of 10 did.
- `y200_200_a149` (200 points, 63 parts): empty. 16,384 cases, 0.96 CPU-hours, every proof checked. It rules out 10 open families (2 at 282, 4 at 283, 4 at 284).
- `y196_196_a97` (196 points, 74 parts): has a K8-free colouring, found after 7.8 CPU-hours. It rules nothing out.
- `treedrive.py` runs the rest, fewest points first (`trees.tsv`, `treedrive.log`). They reach 108 of the open families at 282.

**How a closure is made safe** (`scripts/orbit_closures.py`, run in the bookkeeping)
- Both families are read from the files the solver and the checker used. A certificate is tied to its file by SHA-256.
- Two checks must agree: every symmetry of the small family is matched, point by point, by one of the large family; and every part of the small one lies inside one part of the large one.
- `consistency.py`: 2,198 real colourings below 282, cut down in all 14,615 ways. 2,157 of the smaller families were known to have a colouring, 7 had timed out, 12,451 had not been tried, and none was one we call empty.
- `scripts/test_orbit_closures.py`: small cases against brute force, wrong pairs and altered files refused. Six deliberate breaks of the program were caught.
- Two of the 12 smaller families are also proved empty without symmetry breaking so far (`nolex.py`).

- A case tree counts only when every one of its proofs was checked. A 5% sample is refused.
- On a single circle, multipliers a and −a give the same family. The program checks that the parts are identical, with two separate edge-orbit programs, before it uses this.

**Files:** `restrict.py` (lists every restriction and what is known, `restrictions.tsv`), `check_restrict.py`, `solve.py` (census settings, every proof kept), `certify.py`, `checks/`.
