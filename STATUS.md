# Search status

[Overview](README.md) · [Results and evidence](RESULTS.md) · [Primer](docs/PRIMER.md) · [Archive](docs/README.md)

**Ledger snapshot · 2026-12-21 02:13Z** (UTC)

## Wave 3 · 282–286 vertices

**1,469 of 2,674 families closed** under their recorded symmetry assumptions. Another **70** have sampled proof checks. **1,135** remain open, including **222** at the target order of 282.

These families use one cyclic symmetry acting on groups of vertices of unequal sizes. Each row counts named families, including equivalent presentations. The percentages of families finished do not measure the fraction of all colourings explored.

| Vertices | Families | Direct proof | Full tree | Restriction | 5% sample | Open |
|---:|---:|---:|---:|---:|---:|---:|
| 282 | 808 | 284 | 232 | 0 | 70 | 222 |
| 283 | 711 | 161 | 0 | 287 | 0 | 263 |
| 284 | 585 | 130 | 0 | 229 | 0 | 226 |
| 285 | 28 | 5 | 0 | 0 | 0 | 23 |
| 286 | 542 | 141 | 0 | 0 | 0 | 401 |
| **Wave 3** | 2,674 | 721 | 232 | 516 | 70 | 1,135 |

**Closed** adds the first three evidence columns. A full tree has a proof for every leaf and a coverage check. Restriction transfers a certified result by deleting fixed vertices. Sampled trees have coverage checked and only a subset of proofs verified. They remain separate until full verification.

## Wider public index

The [public index](results-readmes/results/ledger/family-index.tsv) includes wave 3 plus selected other screens and trees. The following row already contains the wave 3 counts above.

| Scope | Families | Direct proof | Full tree | Restriction | 5% sample | Open |
|---|---:|---:|---:|---:|---:|---:|
| All indexed names | 2,880 | 918 | 239 | 516 | 72 | 1,135 |

## Research priorities

Follow the [30-day plan](docs/2026-12-18-plan-claude.md) through January 16, 2027. Its midpoint review is January 4–5.

1. Since December 20, whole-family solves come first for every open 282-vertex family: one SAT run on the whole family with CaDiCaL's `sat` configuration, at rising CPU limits of 300, 1,200 and 3,600 seconds, each limit only on the families the previous one left open. The 300- and 1,200-second passes refuted 13 + 18 = 31 families at 1.6–4.3 CPU-hours per refutation, about 30 times less than the trees then spent per closure; 18 of the 31 were trees that had stalled. All 31 passed independent proof checks by 03:03 UTC on December 21. Neither pass found a K8-free colouring. Later passes, including the 3,600-second pass at 282, are reported with their dates in the [zero-hunt report](results-readmes/results/zerohunt-20261220/README.md).
2. Then the trees: finish the fresh 282-vertex families, then the parked trees. Since December 19 every tree on the main machine and the rented ones runs with CPU-time limits and one rerun with a new random seed before a stalled case is split. On two test trees this used 24% and 48% less solver CPU than splitting at once; both passed full proof checks on December 19. Its effect in production is being measured. Once the fresh queue is empty, parked trees get rising budgets: every one reaches 24 CPU-hours in total before any gets 48, then 96. Cheap rented ARM machines also solve parked trees; their results count only after local checks.
3. Done December 20: all 81 sampled 282-vertex trees from the December 18 plan were fully certified on local machines, with no failures. Each also certifies the 283–284 families that restrict to it. Trees closed since then are sample-checked first and fully certified later. See [evidence by claim](RESULTS.md).
4. Next in the plan: a better split choice for the parked trees, the unrestricted Paley completion pilot, and distance (Toeplitz) colourings within a fixed time limit.

## Where the numbers come from

Local bookkeeping refreshes the [family index and guide](results-readmes/results/ledger/README-family-index.md) every six hours from run files, checker verdicts and ledgers. The private SQLite inventory rebuilds daily from those records and includes the public index plus millions of other names. Its snapshot can lag the ledger. Publication is a separate step.

This page uses the published index so the totals are reproducible without private data. Run `python3 scripts/status.py --check` from the repository root to verify the page and local Markdown links. Run `python3 scripts/status.py` to regenerate it. Priorities are editorial.

Index SHA-256 · `d4769e129f062b3b1d3837a3b6861d00d4dbc31c1c92112be10ad5f414adb672`
