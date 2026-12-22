# Guide to the public ledgers

[Status by order](../../../STATUS.md) · [Family index](README-family-index.md) · [Proof levels](../../../RESULTS.md)

The ledgers overlap. Use the [index](family-index.tsv) for counts by name and the following files for evidence.
Dates below identify the scope of each snapshot. The [inventory audit](../inventory-audit-20261214/README.md)
distinguishes 966 directly checked names from 33 matches to certified inputs.

## Individual SAT runs

**`ledger-per-family-v1.tsv` (`scripts/ledger.py`, 2026-12-07):** one row per CERTIFIED closure at n ≥ 282 from the
per-family runs.
- **The sources:** pass 4, lex4, lex4b, pass 5, long282 (2 h runs, the 8 h tier, the M1 mirror), Track N (the semi
  and bicay queues, and the per-family `.check` files of `repair/gspace/dcirc/`) and X1 (`sl2/`).
- **A row needs** the run's closure (complete, 0 zeros) and the checker's verdict naming the same family. Only
  CERTIFIED closures count (plan v5 §8).
- **The columns:** source, family, n, parts, status, lazy clauses, seconds, clauses in all, scope (lex and ties),
  class representative (from `../long282/iso/`, else the family itself) and the log.

**12-07 04:59Z: 195 certified closures at n ≥ 282.**
- **By source:** pass 4 151, lex4 7, lex4b 1, pass 5 1, long282 16, Track N 15 and X1 4.
- **By n:**

| n | 282 | 283 | 284 | 285 | 286 | 287 | 288 | 289 | 290 | 291 | 292 | 294 | 295 | 296 | 297 | 299 | 300 | 320 | 336 | 360 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| closures | 14 | 1 | 12 | 22 | 16 | 11 | 19 | 4 | 13 | 8 | 7 | 6 | 2 | 19 | 10 | 8 | 12 | 1 | 1 | 1 |

**The parsing has to cope with:**
- verdicts that job scripts cut to 90 characters, so only the name, clause count and "0 zeros" are required;
- the checker's older form "CERTIFIED within ties, lex over N symmetries: NAME, …";
- certificate re-runs (`NAME.k8.cert-run.out`).

A family certified by two sources appears once.

**Version 2** will add the lex-rerun batch logs (`run-sat.sh`), which hold most of the closures: 18,254 logs with
CERTIFIED lines, mostly at 288 and 301–400. Every class needs its isomorphism information: the long282 and 288
classifications are in `../long282/iso/` and `../dedupe-288/`.

## Cube-tree closures (`cube-tree-closures.tsv`, `scripts/ledger_cubes.py`, 2026-12-08)

**What it lists.** One row per family closed by a lex cube tree (plan v5 A3). A family counts only if its tree's log
ends with `FAMILY CERTIFIED BY TREE`, which requires:
- every leaf CERTIFIED WITHIN UNITS by `check_perm_cert_cube.py` (LRAT, with the lex and tie clauses rebuilt);
- the checker's units equal to the tree's;
- the leaves partitioning the colourings of their parts.

Columns: machine, family, parts, leaves, depth, solve CPU-s, last case (UTC), scope, tree log.

**8 rows on 12-08 05:19Z:**
- **Doubled families:**
  - d141 and cay140-5 (282);
  - d141i and semi142 (284);
  - semi142i and semi143 (286).
- **Wave-3 families at 282:** y720_180-80-20_f2_a19 and y124_124-124-31_f3_a5.

Rerun `python3 scripts/ledger_cubes.py` after each tree ends. M1 trees are read from `../long282/m1/cubes/` once
copied there. Version 2 of the per-family ledger will merge this table.

For a resumed tree the machine column identifies the local record used for verification. A tree can include
work from another host. For example, the M4 checked 412 of the 8,236 leaves of `y434_217-62_f3_a125`
after a rented CPU finished the search. The leaves cover the family. The [sample ledger](cube-tree-sampled.tsv)
records the seed and the number checked. See the [compute comparison](../../../journal/02-approaches.md#december-16-compute-comparison).

<!-- ctstatus:begin -->
**12-22 00:40Z: 239 rows** (`results/cube-tree/a3/docsync.py`).
- **Outside wave 3** · 7 (cay140-5, d141i, d141, semi142, semi142i, semi143, c282_1_5_m94).
- **Wave 3** · 232 (`ytree10*-`, `ytree10x*-` trees in `results/cube-tree/a3/`).
- **Certified (5% sample):** 73 more, in their own ledger (`results/ledger/cube-tree-sampled.tsv`; since
  12-12 the default for new trees, `scripts/cert-policy.txt`). No further full checks are planned (12-21).
- **Count check:** every tree log ending in a verdict has a row, and no family appears twice (docsync.py
  asserts the second).
<!-- ctstatus:end -->

## Closures by restriction (`implied-fixedpoint.tsv`, `scripts/implied_closures.py`, 2026-12-08)

**The argument.** Suppose every generator of family A fixes its last d vertices. Deleting them maps each colouring
in A to a colouring invariant under the restricted generators, and a K8-free colouring stays K8-free. So if the
restricted generators are exactly family B's generators, and B is CERTIFIED, then A has no K8-free colouring.

For wave 3, `y{N}_{sizes}_f{f}_a{a}` restricts to the same name with fewer fixed points, so a closure at 282
also closes its siblings at 283, 284 and above.

**The check does not trust the names.** For each pair it compares the actual family lines: A's from its batch input,
and B's from the input next to B's `.check` file (or `cube-tree/a3/fam/` for a cube-tree closure). Columns: family,
n, implied_by, n_B, deleted_fixed_points, evidence (B's `.check` file, or its tree log).

**Tests** (`scripts/test_implied_closures.py`, 8 tests):
- restriction is accepted for 1 and for 2 fewer fixed points;
- it is refused for a different multiplier, a missing multiplier, a moved last vertex, a perturbed generator, and
  the wrong direction;
- **an independent oracle:** brute force over every colouring of 7 small families at k = 4. Every good colouring of
  A restricts to a good colouring of B. The cases include B open with A closed, and both open.

Three mutants of `restricts_to` (no generator comparison, comparing only shared generators, comparing only the first)
each fail the tests.

**12-08 08:5xZ: 84 implied closures, from 0 CPU.**
- 50 at 283 and 34 at 284, among the 1,990 wave-3 families at 282–286 that were open after their first pass.
- **Where the implying closures came from:**
  - 43 from the 300 s pass at 282;
  - 33 from the 30 s first pass;
  - 7 from tonight's cube trees: y124_124-124-31_f3_a5 implies its f4 sibling, and y160_160-80-40_f2_a111,
    y168_168-84-28_f2_a13 and y560_140-112-28_f2_a251 each imply their f3 and f4 siblings;
  - 1 from an October batch.
- Rerun after each closure at 282: every new one implies its siblings.

**12-08 09:1xZ, `--all` (`implied-fixedpoint-all.tsv`): 602 implied closures at 283–300, from 0 CPU.** This mode reads
every `*.jsonl` under `results/` with n ≥ 283 and any family type. B is A's name with its `_f{f}` token lowered, and
A's line comes from the input next to the `.jsonl` that recorded it.
- **By n:** 283: 52, 284: 35, 287: 107, 288: 96, 289: 90, 290: 91, then 6–20 each at 291–300. 593 are wave-3
  families and 9 are block families (z).
- **Refused: 98 pairs, all symmetric sub-families** (`_s{k}_m{m}`). Their index k picks a symmetry from a list that
  differs between f values, so the names do not correspond. The line comparison caught every one, with no false
  accepts.
- **98 skipped,** because A's or B's input line could not be found. They stay open.
- The 287–300 rows shorten Track B's wave-3 backlog (`perm-screen/wave3-lex/`, not running now) by 515 families.
