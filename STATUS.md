# Search status

[Home](README.md) · [Results](RESULTS.md) · [Plan](PLAN.md) · [Primer](docs/PRIMER.md) · [Map](MAP.md)

**No K8-free colouring of 282 vertices has been found.** The best has 24,927 one-colour copies of K8. We need zero.

This page is generated from the public [ledgers](ledgers/README.md). Family counts as of 2026-12-22 01:46Z, searches as of 2026-12-22 01:53Z
(UTC). A colouring is counted here only after independent programs have recounted it.

## Running now

| Search | Limit per family | Families | Tried | Ruled out | K8-free colourings found | State |
|---|---:|---:|---:|---:|---:|---|
| Wave 3 on 283–286 vertices, families still open | 3,600 s | 866 | 452 | 19 | 0 | running |
| Below 282: every family up to 100 parts | 60 s | 60,839 | 1,154 | 1049 | 21 (largest: 180 vertices) | running |
| Below 282: larger families (a sample) | 300 s | 3,644 | 400 | 209 | 1 (largest: 185 vertices) | running |

A *family* is every colouring that keeps one symmetry. A search either rules a family out, finds a colouring, or reaches
its time limit, which settles nothing. The [plan](PLAN.md) says why these searches come next.

## Wave 3: the main search at 282–286 vertices

![Wave 3 families by number of vertices](docs/img/wave-3.svg)

**1,528 of 2,674 families are ruled out.** Another 70 are certified on a 5% sample of their
proofs, and 1,076 are open, 217 of them at the target of 282 vertices.

| Vertices | Families | Direct proof | Full tree | Restriction | Certified (5% sample) | Open |
|---:|---:|---:|---:|---:|---:|---:|
| 282 | 808 | 289 | 232 | 0 | 70 | 217 |
| 283 | 711 | 171 | 0 | 291 | 0 | 249 |
| 284 | 585 | 139 | 0 | 233 | 0 | 213 |
| 285 | 28 | 5 | 0 | 0 | 0 | 23 |
| 286 | 542 | 168 | 0 | 0 | 0 | 374 |
| **All** | 2,674 | 772 | 232 | 524 | 70 | 1,076 |

- **Direct proof:** the whole family was refuted in one run, and an independent checker verified the proof.
- **Full tree:** the family was split into cases, and every case's proof was checked.
- **Restriction:** deleting fixed vertices turns the family into one that is already ruled out.
- **Certified (5% sample):** the family was split into cases that provably cover everything, and a random 5% of the proofs
  were checked. All 91 sampled trees that were later checked in full, about 263,000 proofs, passed.

Being ruled out applies to that family only. The share of families finished says nothing about the share of all colourings
explored, and other kinds of colouring remain possible. [More on wave 3](experiments/wave-3/README.md).

## Finished passes over whole families

| Search | Limit per family | Families | Ruled out | K8-free colourings found | CPU-hours | CPU-hours per family ruled out | Dates |
|---|---:|---:|---:|---:|---:|---:|---|
| Wave 3 on 282 vertices, families still open | 300 s | 259 | 13 | 0 | 21 | 1.6 | 2026-12-20 |
| Wave 3 on 282 vertices, families still open | 1,200 s | 241 | 18 | 0 | 78 | 4.3 | 2026-12-20 |
| Wave 3 on 282 vertices, families still open | 3,600 s | 220 | 3 | 0 | 219 | 73.0 | 2026-12-20 to 2026-12-21 |
| Wave 3 on 283–286 vertices, families still open | 300 s | 949 | 13 | 0 | 78 | 6.0 | 2026-12-20 |
| Wave 3 on 283–286 vertices, families still open | 1,200 s | 909 | 39 | 0 | 297 | 7.6 | 2026-12-21 |

A timeout is weak evidence that a family is empty: in families of 120 or more parts the solver has
[missed colourings known to be there](experiments/below-282.md).

## Everything in the public index

The [family index](ledgers/family-index.tsv) holds wave 3 plus selected families from other searches. This row includes the
wave 3 counts above.

| Scope | Families | Direct proof | Full tree | Restriction | Certified (5% sample) | Open |
|---|---:|---:|---:|---:|---:|---:|
| All indexed families | 2,880 | 969 | 239 | 524 | 72 | 1,076 |

The other searches, with their own counts, are summarised in [Experiments by topic](experiments/README.md).

---
`python3 scripts/status.py --check` rebuilds this page from the ledgers and verifies it. Index SHA-256 `6ef717b3a3900ee06eed00161ec059518a007cf01740e2163aaf7e5bfe7704c6`
