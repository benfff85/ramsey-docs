# Results and evidence

[Overview](README.md) · [Status by order](STATUS.md) · [Primer](docs/PRIMER.md) · [Research note](docs/2026-12-07-note-r88-draft.md)

A single colouring with zero monochromatic K8 on 282 or more vertices would establish the new lower bound. **We have found none.** A search that rules out a particular symmetry leaves other colourings possible.

## Colourings you can check

| Vertices | Monochromatic K8 | What the file shows |
|---:|---:|---|
| [282](data/k282-best-24927.txt) | 24,927 | Best project result at the target order, obtained by extending Paley(281) |
| [281](data/paley281.txt) | 0 | Paley witness for the existing lower bound |
| [247](data/frontier-k247-14conflicts.txt) | 14 | A near miss from the extension ladder |
| [246](data/k246.txt) | 0 | The [Mathon construction and repair ladder](results-readmes/results/repair/README.md) |
| [218](data/c218-circulant.txt) and [217](data/c217-circulant.txt) | 0 each | [Multiplier circulant screen](results-readmes/results/recall-circulants/mult/README.md) |

The [data manifest](data/MANIFEST.md) gives the encoding, checksums and recounts. Read the upper triangle of the graph row by row, construct both colour graphs, count 8-cliques in each and add the counts. The [verification report](results-readmes/results/verification-pack/README.md) describes independent checks.

## What negative results establish

| Scope | Finding | Evidence and remaining work |
|---|---|---|
| Paley(281) minus a vertex | Only the original completion was found. An alternative was ruled out computationally in all 1,182 cases. | [Completion experiment](docs/2026-10-10-completion-uniqueness.md) and [research note §3.1](docs/2026-12-07-note-r88-draft.md). Coverage checked. DRAT proofs for symmetric cases. The unrestricted case still lacks independent certification. |
| Cyclic doubled families on 282–286 vertices | The five one-orbit cases with or without a fixed point were ruled out. | [Full tree ledger](results-readmes/results/ledger/cube-tree-closures.tsv) lists d141, d141i, semi142, semi142i and semi143. Every leaf was checked. Multi-orbit cases remain separate. |
| Structured families in wave 3 | Only the families counted as closed in the [status table](STATUS.md) are excluded under their recorded scope. | [Direct checks](results-readmes/results/ledger/family-index.tsv), [full trees](results-readmes/results/ledger/cube-tree-closures.tsv) and [restrictions](results-readmes/results/ledger/implied-fixedpoint-all.tsv) have distinct evidence. |
| Trees certified on a 5% sample | The solver finished and the leaves cover the search. For each tree the checker selects a reproducible random sample of 5% of its leaves, rounded up, and checks their proofs. | [Sample ledger](results-readmes/results/ledger/cube-tree-sampled.tsv). The other 95% rest on the solver. All 91 sampled trees later checked in full, about 263,000 proofs, passed. |
| The same kinds of families below 282 vertices | A test in progress since December 21: do they have K8-free colourings on 140–281 vertices, and where do they stop? | [Test below 282](results-readmes/results/below282-20261221/README.md). Each colouring is recounted independently. |
| Multiplier circulants at orders 171–280 | Each of the 960 replayed inputs rules out a solution with its prescribed symmetry. | [Multiplier report](results-readmes/results/recall-circulants/mult/README.md). Every replay has a retained certificate and an independent LRAT check. |
| Wide field batch at orders 513–1024 | Six of 218 input names have independently checked negative results, four at 529 and two at 625. | [Inventory audit](results-readmes/results/inventory-audit-20261214/README.md). No completion in this batch for the other 212 inputs. |

## Reading the evidence

For example, the M4 checked the partition of all 8,236 leaves of `y434_217-62_f3_a125` and verified 412 leaf proofs. Coverage tells us every colouring belongs to exactly one leaf. That makes it certified on a 5% sample. The other 7,824 proofs were not checked independently, so it is listed apart from the families where every proof was. The [research journal](journal/01-timeline.md) records when the search and checks finished.

The [family index guide](results-readmes/results/ledger/README-family-index.md) decodes names and proof levels. Check the scope column in the [per-family ledger](results-readmes/results/ledger/ledger-per-family-v1.tsv) for restrictions such as tied variables. A timeout leaves the question open, and in families of 120 or more parts our solver has [missed colourings known to be there](results-readmes/results/below282-20261221/README.md). A solver completion alone does not establish a certified exclusion.

A relabelled benchmark can share a proof with its original when a vertex bijection preserves the entire edge partition. The [audit of 999 names](results-readmes/results/inventory-audit-20261214/README.md) found 966 direct LRAT checks and 33 matches to previously certified inputs. These matches add no new exclusions.

The [research note](docs/2026-12-07-note-r88-draft.md) covers the wider screens, theoretical arguments, performance experiments and dated changes. Public ledgers record verdicts and paths. Replaying private proofs requires the underlying inputs, certificates and checkers.
