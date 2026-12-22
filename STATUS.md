# Search status

[Overview](README.md) · [Results and evidence](RESULTS.md) · [Primer](docs/PRIMER.md) · [Archive](docs/README.md)

**Ledger snapshot · 2026-12-22 00:40Z** (UTC)

## Wave 3 · 282–286 vertices

**1,528 of 2,674 families closed** under their recorded symmetry assumptions. Another **70** are certified on a 5% sample of their proofs. **1,076** remain open, including **217** at the target order of 282.

These families use one cyclic symmetry acting on groups of vertices of unequal sizes. Each row counts named families, including equivalent presentations. The percentages of families finished do not measure the fraction of all colourings explored.

| Vertices | Families | Direct proof | Full tree | Restriction | Certified (5% sample) | Open |
|---:|---:|---:|---:|---:|---:|---:|
| 282 | 808 | 289 | 232 | 0 | 70 | 217 |
| 283 | 711 | 171 | 0 | 291 | 0 | 249 |
| 284 | 585 | 139 | 0 | 233 | 0 | 213 |
| 285 | 28 | 5 | 0 | 0 | 0 | 23 |
| 286 | 542 | 168 | 0 | 0 | 0 | 374 |
| **Wave 3** | 2,674 | 772 | 232 | 524 | 70 | 1,076 |

**Closed** adds the first three evidence columns. A full tree has a proof for every leaf and a coverage check. Restriction transfers a certified result by deleting fixed vertices. **Certified (5% sample)** is a tree whose coverage is checked completely and whose proofs are checked on a random 5% sample. It has its own column so the caveat stays visible. All 91 sampled trees that were later checked in full, about 263,000 proofs, passed.

## Wider public index

The [public index](results-readmes/results/ledger/family-index.tsv) includes wave 3 plus selected other screens and trees. The following row already contains the wave 3 counts above.

| Scope | Families | Direct proof | Full tree | Restriction | Certified (5% sample) | Open |
|---|---:|---:|---:|---:|---:|---:|
| All indexed names | 2,880 | 969 | 239 | 524 | 72 | 1,076 |

## Research priorities

Follow the [30-day plan](docs/2026-12-18-plan-claude.md) through January 16, 2027. Revision 4 (December 21–22) at its top is the current version, and the next review comes when the test below 282 ends.

1. **Now (December 21–23): the last whole-family pass at 283–286**, with one CPU-hour per family still open there. Whole-family solves with CaDiCaL's `sat` configuration refuted 34 of the 259 families then open at 282, for 1.6, 4.3 and 73 CPU-hours per refutation at limits of 300, 1,200 and 3,600 seconds. At 283–286 the first two limits refuted 52 of 951, for 6.0 and 7.6 CPU-hours each. No pass has found a K8-free colouring. Dates and tables are in the [pass report](results-readmes/results/zerohunt-20261220/README.md).
2. **Next, on every machine: do families of this kind have K8-free colourings below 282 vertices, and where do they stop?** All 60,839 families with at most 100 parts on 140–281 vertices, and a random sample of about 3,500 larger ones, get up to 300 CPU-seconds each. The answer decides whether more work on the remaining 282 families is worth its cost. See the [test below 282](results-readmes/results/below282-20261221/README.md).
3. **Then, by that result:** either extend a colouring found near 281, or decide between the remaining 282 trees, longer limits, and new kinds of families. The cube trees at 282 are paused meanwhile; their cost had risen above 100 CPU-hours per closure.
4. **Waiting:** distance (Toeplitz) colourings, whose tools are built and tested, and a better way to split the stalled trees.
5. **Paused in the backlog:** a proof certificate for the unrestricted Paley completion case. The result stands on complete solver runs with checked coverage, and a certificate would not change the search.

Trees are certified on a 5% sample of their proofs, and no further full tree checks are planned.

## Where the numbers come from

Local bookkeeping refreshes the [family index and guide](results-readmes/results/ledger/README-family-index.md) every six hours from run files, checker verdicts and ledgers. The private SQLite inventory rebuilds daily from those records and includes the public index plus millions of other names. Its snapshot can lag the ledger. Publication is a separate step.

This page uses the published index so the totals are reproducible without private data. Run `python3 scripts/status.py --check` from the repository root to verify the page and local Markdown links. Run `python3 scripts/status.py` to regenerate it. Priorities are editorial.

Index SHA-256 · `6ef717b3a3900ee06eed00161ec059518a007cf01740e2163aaf7e5bfe7704c6`
