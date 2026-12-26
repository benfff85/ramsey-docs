# Ledgers: what is ruled out, and on what evidence

[Home](../README.md) · [Status](../STATUS.md) · [Results](../RESULTS.md) · [How to read a family's name](family-index-guide.md)

Each file is a tab-separated table that opens in any spreadsheet. The [status page](../STATUS.md) is generated from them.

| File | One row per | Use it for |
|---|---|---|
| [family-index.tsv](family-index.tsv) | family: all of wave 3 at 282–286, plus selected others | **Start here.** Is this family ruled out, and how? ([guide](family-index-guide.md)) |
| [cube-tree-closures.tsv](cube-tree-closures.tsv) | family closed by a case tree with every proof checked | Leaves, depth, CPU time |
| [cube-tree-sampled.tsv](cube-tree-sampled.tsv) | case tree checked on a random 5% of its proofs | Which leaves were drawn (seed) and how many |
| [implied-fixedpoint-all.tsv](implied-fixedpoint-all.tsv) | family at 282–300 closed by restriction | Which smaller family closes it |
| [orbit-closures.tsv](orbit-closures.tsv) | family at 282–286 ruled out by a smaller family on some of its circles, one line per grade of evidence | The smaller family, how many points were deleted, the grade (full or sample), and when it was first accepted |
| [implied-fixedpoint.tsv](implied-fixedpoint.tsv) | the first version of that table (December 8, 283–284 only) | History |
| [ledger-per-family-v1.tsv](ledger-per-family-v1.tsv) | certified single run at 282 or more, to December 7: circulants, long runs, doubled families, SL(2,q) | Clause counts and the exact scope of each run |
| [passes.tsv](passes.tsv) | whole-family pass | Families tried, ruled out, CPU-hours, state |

A family can appear in more than one file. The big screens (about 4.6 million names) are not listed here; the
[experiment pages](../experiments/README.md) give their totals.

<!-- ctstatus:begin -->
**Case trees, as of 2026-12-26 19:31Z:** 239 with every proof checked: 232 in wave 3, and 7 others
(cay140-5, d141i, d141, semi142, semi142i, semi143, c282_1_5_m94). 299 more were checked on a 5% sample. A family can be in the sample file and also
have a direct proof from a later pass; the index counts it once, by its strongest evidence.
<!-- ctstatus:end -->

## How an entry gets in

**A single run** (`certified`) needs a finished run with no zero, and a verdict from the checker that names the same family. The checker rebuilds
every clause and the symmetry breaking from the family's definition, and an LRAT proof is verified by a third program.

**A case tree** (`tree-full`) needs a log that ends with `FAMILY CERTIFIED BY TREE`. That line is printed only when every leaf's
proof is checked, the checker's fixed colours equal the tree's, and the leaves split the family's colourings without gap or
overlap.

**A sampled tree** (`tree-sample`) needs the same split check in full, and a random 5% of the leaves, drawn with a seed that is recorded. We call
it *certified (5% sample)* and keep it in its own file, so that the caveat stays visible.

**Restriction** needs a certified smaller family. Suppose every symmetry of family A leaves its last points fixed. Deleting them turns each colouring in A
into one of the smaller family B, and a K8-free colouring stays K8-free. So if B is certified empty, A is empty too.
- The check does not trust the names. It compares the two families' generators line by line, and it has refused every pair whose names
  matched but whose symmetries did not.
- It was tested against brute force on 7 small families, and three deliberately broken versions of it were caught.

**Whole orbits can go too** (from 2026-12-23). Let f place the points of a certified family B on some of A's orbits, so that every symmetry of B is matched by one of A's. A K8-free
colouring in A, read through f, is a K8-free colouring in B. B has none, so A has none. `orbit_closures.py` takes both families from their stored files, not their names, and needs two
separate checks to agree: the symmetries match point by point, and every part of B lies inside one part of A. As a test, 2,198 real colourings below 282 were cut down in every possible way: none
landed in a family we call empty.

## Good to know

- **“Within ties”** in the scope column: the run fixed some pairs of parts to opposite colours, as a doubled family's definition requires.
  The checker applies the same ties.
- **The machine column** names the machine that checked a tree. Part of the solving may have been done on a rented one.
- **Names are not families.** Of 999 names audited on December 14, 33 turned out to be certified families under another name
  ([audit](inventory-audit-2026-12-14.md)).
- Evidence paths point to private log and proof files.
