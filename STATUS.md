# Search status

[Home](README.md) · [Results](RESULTS.md) · [Plan](PLAN.md) · [Primer](docs/PRIMER.md) · [Map](MAP.md)

**No K8-free colouring of 282 vertices has been found.** The best has 24,927 one-colour copies of K8. We need zero.

This page is generated from the public [ledgers](ledgers/README.md). Family counts as of 2026-12-26 19:31Z, searches as of 2026-12-23 05:43Z
(UTC). A colouring is counted here only after independent programs have recounted it.

## Running now

No pass over whole families is running. The [plan](PLAN.md) says what the machines are doing.

A *family* is every colouring that keeps one symmetry. A search either rules a family out, finds a colouring, or reaches
its time limit, which settles nothing.

## Wave 3: the main search at 282–286 vertices

![Wave 3 families by number of vertices](docs/img/wave-3.svg)

**1,676 of 2,674 families are ruled out.** Another 283 are certified on a 5% sample of their
proofs, and 715 are open, 119 of them at the target of 282 vertices.

| Vertices | Families | Direct proof | Full tree | Restriction | Certified (5% sample) | Open |
|---:|---:|---:|---:|---:|---:|---:|
| 282 | 808 | 289 | 232 | 39 | 129 | 119 |
| 283 | 711 | 181 | 0 | 328 | 71 | 131 |
| 284 | 585 | 142 | 0 | 268 | 65 | 110 |
| 285 | 28 | 5 | 0 | 0 | 2 | 21 |
| 286 | 542 | 180 | 0 | 12 | 16 | 334 |
| **All** | 2,674 | 797 | 232 | 647 | 283 | 715 |

- **Direct proof:** the whole family was refuted in one run, and an independent checker verified the proof.
- **Full tree:** the family was split into cases, and every case's proof was checked.
- **Restriction:** deleting fixed vertices, or whole orbits, turns the family into one that is already ruled out.
- **Certified (5% sample):** the family was split into cases that provably cover everything, and a random 5% of the proofs
  were checked. All 91 sampled trees that were later checked in full, about 263,000 proofs, passed.

Being ruled out applies to that family only. The share of families finished says nothing about the share of all colourings
explored, and other kinds of colouring remain possible. [More on wave 3](experiments/wave-3/README.md).

## Finished passes over whole families

Each pass gave every family that was still open one attempt, with the time limit shown. At 282 vertices and above, “ruled out” means
that the proof was checked. Below 282 it is the solver's own answer, and a random 5% of those proofs were checked.

| Search | Limit per family | Families | Ruled out | K8-free colourings | CPU-hours | CPU-hours per family ruled out | Ended |
|---|---:|---:|---:|---:|---:|---:|---|
| Wave 3, 282 vertices | 300 s | 259 | 13 | 0 | 21 | 1.6 | 20 Dec 2026 |
| Wave 3, 282 vertices | 1,200 s | 241 | 18 | 0 | 78 | 4.3 | 20 Dec 2026 |
| Wave 3, 282 vertices | 3,600 s | 220 | 3 | 0 | 219 | 73.0 | 21 Dec 2026 |
| Wave 3, 283–286 vertices | 300 s | 949 | 13 | 0 | 78 | 6.0 | 20 Dec 2026 |
| Wave 3, 283–286 vertices | 1,200 s | 909 | 39 | 0 | 297 | 7.6 | 21 Dec 2026 |
| Wave 3, 283–286 vertices | 3,600 s | 864 | 32 | 0 | 853 | 26.7 | 22 Dec 2026 |
| Below 282: every family up to 100 parts | 60 s | 60,839 | 55,309 | 2104 (largest: 196 vertices) | 64 | 4 s | 22 Dec 2026 |
| Below 282: larger families (a sample) | 300 s | 3,644 | 1,605 | 7 (largest: 187 vertices) | 175 | 0.1 | 23 Dec 2026 |
| Below 282: census families with no answer yet | 300 s | 3,426 | 461 | 77 (largest: 190 vertices) | 265 | 0.6 | 23 Dec 2026 |

A timeout is weak evidence that a family is empty: in families of 120 or more parts the solver has
[missed colourings known to be there](experiments/below-282.md).

## Everything in the public index

The [family index](ledgers/family-index.tsv) holds wave 3 plus selected families from other searches. This row includes the
wave 3 counts above.

| Scope | Families | Direct proof | Full tree | Restriction | Certified (5% sample) | Open |
|---|---:|---:|---:|---:|---:|---:|
| All indexed families | 2,880 | 994 | 239 | 647 | 285 | 715 |

The other searches, with their own counts, are summarised in [Experiments by topic](experiments/README.md).

---
`python3 scripts/status.py --check` rebuilds this page from the ledgers and verifies it. Index SHA-256 `277ab0efaf6c95109e72278ce6311c4c165a618b8d9c4741fced2f61a6c45110`
