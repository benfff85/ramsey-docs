# Wave 3 at 282: the 300 s second pass (plan v5 A1b ruling, 2026-12-07)

**What.** The 590 wave-3 families at exactly 282 vertices that were open (timeout) after the 30 s lex first pass in
`../wave3-lex-282/`. They have 102–200 parts. Each gets one lex run at 300 s, fewest parts first. `make.py` built the
6 batches and `included.txt`.

**Why (a ruling against plan v5 §10, which leaves families over 100 parts after their first pass):**
- They are at exactly 282, where a zero would be R(8,8) ≥ 283 at the frontier.
- They are all distinct: wave 3's 282 families have no isomorphic copies (`../../dedupe-282/`).
- The cost is about 49 lane-hours.
- Lex has found zeros only after more than 30 s before: Paley(281) took 190 s in a 70-part family.
- **The cost if wrong:** two lex lanes for about 2 days.

**The run.** The first entry of `results/hunt-queue-lex.txt` (300 s, 2 lanes), through `run-batches.sh` and
`run-sat.sh`: a closure is certified, and timeout certificates are reaped. The chunks go to the NVMe
(`ramsey-scratch.noindex/w3lex282t300/`). It gets lanes as the g288big lanes stop for the isomorphism rebatch. A
watcher reports any zero, failure or REJECTED certificate.

**Result (ended 12-07 about 20:10Z): 37 of 590 closed and CERTIFIED, 553 open at 300 s, 0 zeros.**
- The 6 batches closed 2, 2, 3, 18, 9 and 3.
- Each batch's `.check` file holds a CERTIFIED line for every closure.
- The 553 open families (102–200 parts) are the bulk of what is open at exactly 282. They are candidates for lex cube
  screens (`../../cube-tree/README.md`), after the natural 282 families: d141, z282_h4_p95, the M1's two 94-part
  classes, and the doubled semi families.

**Cube trees (12-08, plan v5 A3; `../../cube-tree/README.md`, "The wave-3 families at 282").**
- **Triage:** 387 of the 553 open families priced by 05:18Z.
- **First closures:** y720_180-80-20_f2_a19 and y124_124-124-31_f3_a5, CERTIFIED BY TREE (depth 10, 1,024 leaves
  each, 100 and 72 CPU-s).
- **By 12-08 08:13Z, 7 CERTIFIED BY TREE:** also y720_180-80-20_f2_a91 (5.7 CPU-h), y560_140-112-28_f2_a251,
  y168_168-84-28_f2_a13, y105_105-105-35-35_f2_a16 and y160_160-80-40_f2_a111. That leaves 546 of the 590 distinct
  wave-3 families at 282 open. Triage had priced 543 of the 553 by 08:31Z: 138 closed all sampled cases, and 405
  are lower bounds.
- The cheapest priced families follow in `../../cube-tree/a3/ytrees.tsv`.

<!-- w3status:begin -->
**Status 12-22 00:40Z (all of wave 3 at 282–286; `results/cube-tree/a3/docsync.py`, from the ledgers).**

| n | families | direct proof | full tree | certified (5% sample) | restriction | open |
|---|---|---|---|---|---|---|
| 282 | 808 | 289 | 232 | 70 | 0 | 217 |
| 283 | 711 | 171 | 0 | 0 | 291 | 249 |
| 284 | 585 | 139 | 0 | 0 | 233 | 213 |
| 285 | 28 | 5 | 0 | 0 | 0 | 23 |
| 286 | 542 | 168 | 0 | 0 | 0 | 374 |
| **all** | **2,674** | **772** | **232** | **70** | **524** | **1,076** |

- The cube trees run from `results/cube-tree/a3/`: `ytrees6.py` (extended lex symmetries, cap 30, depth 40
  and an initial 12 CPU-hour budget on the M4). The runners save unfinished trees. A separate
  worker retries leaves that reached the depth limit.
- A certified result at 282 transfers to a sibling at 283 or 284 only after a restriction check (`results/ledger/implied-fixedpoint-all.tsv`).
- Closures include direct proofs, full trees and restrictions. Since 12-12 new trees have their coverage
  checked in full and their leaf proofs on a random 5% sample (`scripts/cert-policy.txt`). They are
  certified (5% sample) and keep their own column, so the caveat stays visible.
- The searches so far have found no zero. The open families remain unresolved.
<!-- w3status:end -->
