# Search status

[Overview](README.md) · [Results and evidence](RESULTS.md) · [Primer](docs/PRIMER.md) · [Archive](docs/README.md)

**Ledger snapshot · 2026-12-15 01:11Z** (UTC)

## Wave 3 · 282–286 vertices

**1,117 of 2,674 families closed** under their recorded symmetry assumptions. Another **36** have sampled proof checks. **1,521** remain open, including **376** at the target order of 282.

These families use one cyclic symmetry acting on groups of vertices of unequal sizes. Each row counts named families, including equivalent presentations. The percentages of families finished do not measure the fraction of all colourings explored.

| Vertices | Families | Direct proof | Full tree | Restriction | 5% sample | Open |
|---:|---:|---:|---:|---:|---:|---:|
| 282 | 808 | 255 | 141 | 0 | 36 | 376 |
| 283 | 711 | 161 | 0 | 168 | 0 | 382 |
| 284 | 585 | 130 | 0 | 129 | 0 | 326 |
| 285 | 28 | 5 | 0 | 0 | 0 | 23 |
| 286 | 542 | 128 | 0 | 0 | 0 | 414 |
| **Wave 3** | 2,674 | 679 | 141 | 297 | 36 | 1,521 |

**Closed** adds the first three evidence columns. A full tree has a proof for every leaf and a coverage check. Restriction transfers a certified result by deleting fixed vertices. Sampled trees have coverage checked and only a subset of proofs verified. They remain separate until full verification.

## Wider public index

The [public index](results-readmes/results/ledger/family-index.tsv) includes wave 3 plus selected other screens and trees. The following row already contains the wave 3 counts above.

| Scope | Families | Direct proof | Full tree | Restriction | 5% sample | Open |
|---|---:|---:|---:|---:|---:|---:|
| All indexed names | 2,879 | 876 | 148 | 297 | 37 | 1,521 |

## Research priorities

1. Search the open 282-vertex families, resuming parked trees when the remaining work is affordable.
2. Check promising colourings independently and keep the [extension ladder](results-readmes/results/repair/README.md) separate from the symmetry screens.
3. Track outstanding proof checks, especially unrestricted Paley completion and sampled trees. See [evidence by claim](RESULTS.md).

## Where the numbers come from

Local bookkeeping refreshes the [family index and guide](results-readmes/results/ledger/README-family-index.md) every six hours from run files, checker verdicts and ledgers. The private SQLite inventory rebuilds daily from those records and includes the public index plus millions of other names. Its snapshot can lag the ledger. Publication is a separate step.

This page uses the published index so the totals are reproducible without private data. Run `python3 scripts/status.py --check` from the repository root to verify the page and local Markdown links. Run `python3 scripts/status.py` to regenerate it. Priorities are editorial.

Index SHA-256 · `1c4c92f644d0963d251ac2b4d084b4995d7cad36544fefd54ae0ae21b2a7ef0b`
