# Results and evidence

[Home](README.md) · [Status](STATUS.md) · [Research note](docs/research-note.md) · [Primer](docs/PRIMER.md) · [Glossary](docs/glossary.md)

**No new bound on R(8,8) is claimed.** A colouring of 282 or more vertices with no one-colour K8 would raise the lower
bound to 283. We have found none. Everything below is either a colouring you can check in seconds, or a “no” that applies
only to the exact scope stated.

## How strong is each claim?

| Level | What it means |
|---|---|
| **Checkable** | A file you can recount yourself with [`count_k8.py`](scripts/count_k8.py) |
| **Proved** | A written mathematical proof, using published results |
| **Certified** | A solver refuted it, and a separate program checked the solver's proof step by step |
| **Certified (5% sample)** | The case split was checked in full, and a random 5% of the cases' proofs were checked |
| **Computed** | A complete computer run with internal cross-checks, but no independently checked proof |
| **Observed** | A search that found nothing. It does not rule anything out |

## Colourings

| Vertices | One-colour K8 | What it is | File |
|---:|---:|---|---|
| 282 | 24,927 | The best colouring we have at the target size: Paley(281) plus one vertex ([report](experiments/paley-281/2026-10-30-record-24927.md)) | [k282-best-24927.txt](data/k282-best-24927.txt) |
| 281 | 0 | Paley(281), the known record that gives R(8,8) ≥ 282. Not ours: Burling and Reyner, 1972 | [paley281.txt](data/paley281.txt) |
| 247 | 14 | Closest approach past 246 ([ladder](experiments/ladder-k246/README.md)) | [frontier-k247-14conflicts.txt](data/frontier-k247-14conflicts.txt) |
| **246** | **0** | Grown from Mathon's 204-vertex colouring. We know of no larger K8-free colouring that is not a piece of Paley(281); nobody keeps a list, so “that we know of” is the claim | [k246.txt](data/k246.txt) |
| 218 and 217 | 0 | Circulant colourings, at sizes where the published tables of cyclic colourings list none ([report](experiments/symmetry-screens/multiplier-circulants.md)) | [c218](data/c218-circulant.txt), [c217](data/c217-circulant.txt) |

[All 18 files](data/README.md), with checksums and the format. Every count was confirmed by at least two independent programs, and
the ladder records by four ([report](ledgers/verification-pack.md)).

## Paley(281) and its neighbourhood

| Claim | Level | What is missing | Details |
|---|---|---|---|
| **Paley(281) cannot be extended by one vertex.** Its quadratic-residue row is the only K8-free way to complete Paley(281) minus a vertex, so no K8-free K282 contains Paley(281) minus a vertex | Computed: all 1,182 symmetry-reduced cases are refuted, each by CaDiCaL or Kissat, and the cases were checked to cover everything | A checked proof for the unrestricted case (about 260 CPU-hours, in the backlog) | [Completion uniqueness](experiments/paley-281/2026-10-10-completion-uniqueness.md) |
| No one-vertex extension is invariant under any nontrivial group of residue multipliers | Certified (11 of 11, DRAT) | Nothing | [Symmetric extensions](experiments/paley-281/2026-10-08-symmetric-extensions.md) |
| Any other K8-free colouring of K281 differs from Paley(281) in at least 19 edges | Computed (integer-programming bound) | An independently checked bound | [Neighbourhood](experiments/paley-281/2026-10-11-neighbourhood.md) |
| No better colouring lies within about 1.1 million sampled windows of up to 128 edges | Observed | The windows are a sample | [June closeout](archive/2026-06-windowed-maxsat/README.md) |

## Structured families at 282 vertices and above

A *family* is every colouring that keeps a given symmetry. Across all these searches, about **4.47 million** families at 282
or more vertices are certified empty one by one (4,467,142 in the inventory of 2026-12-22). Many are sub-families of others, or copies under
another name. The only K8-free colouring these searches ever returned near that size is Paley(281) itself, in control runs.

| Scope | Result | Level | What is missing | Details |
|---|---|---|---|---|
| **Wave 3, 282–286:** one cyclic symmetry on orbits of unequal sizes, 2,674 families | 1,543 ruled out | Certified: 785 directly, 232 by complete case trees, 526 by deleting fixed vertices | 1,061 open, 217 of them at 282 | [Wave 3](experiments/wave-3/README.md) |
| The same families | 70 more | Certified (5% sample) | The other 95% of their proofs rest on the solver | [Sample ledger](ledgers/cube-tree-sampled.tsv) |
| **Cyclic doubled two-graphs**, one orbit with or without a fixed point, 282–286; and all 11 groups of order 140 plus a fixed point | All ruled out | Certified | Families with several orbits | [Doubled families](experiments/doubled-families/README.md) |
| **Cayley colourings, orders 282–300**, invariant under an automorphism with at most 26 orbits | None (22.8 billion colourings tried) | Computed: exhaustive enumeration, cross-checked against brute force | A proof certificate; families with more parts | [Cayley screen](experiments/symmetry-screens/2026-10-13-cayley-screen.md) |
| **Cayley families, orders 301–400** (not 384), up to 100 parts: 729,051 | 716,126 ruled out | Certified | 12,925 timeouts, nearly all above 80 parts | [Report](experiments/symmetry-screens/cayley-301-400.md) |
| **Symmetric sub-families** of the prescribed-automorphism screen's timeouts: 1,717,584 | 1,701,659 ruled out | Certified | 15,925 timeouts | [Notebook](experiments/symmetry-screens/2026-10-26-prescribed-automorphisms.md) |
| **Coset families on 288 vertices:** 816,067 sub-families | 811,934 ruled out | Certified | 4,133 timeouts | [Report](experiments/symmetry-screens/coset-families.md) |
| **Primitive groups**, degree 282–400: 448 families | 445 ruled out, including every non-affine one | Certified | 3 affine timeouts | [Report](experiments/symmetry-screens/primitive-groups.md) |
| **Almost simple groups**, degree 282–400: 382 families | 379 ruled out | Certified | 3 timeouts | [Report](experiments/symmetry-screens/almost-simple-groups.md) |
| **Circulants with a multiplier group of order 4 or more**, 282–300: 187 families | 161 ruled out | Certified | 26, one of them since certified on a 5% sample | [Report](experiments/symmetry-screens/multiplier-circulants.md) |
| **Field (cyclotomic) colourings**, orders 283–512: 54 families | 50 ruled out | Certified | GF(17²) and GF(19²): 4 families, 2 distinct | [Report](experiments/symmetry-screens/field-families.md) |
| **SL(2,q) homogeneous spaces** on 288, 320, 336 and 360 vertices | All 4 ruled out | Certified | Nothing in this scope | [Report](experiments/symmetry-screens/sl2-spaces.md) |
| **Kejriwal's 346 undecided graphs** on 282 or more vertices (arXiv 2612.04412) | None is K8-free | Checkable: each contains an explicit one-colour K8 | Nothing | [Report](experiments/symmetry-screens/kejriwal-undecided-graphs.md) |

## Theorems

| Statement | Level | Details |
|---|---|---|
| A K8-free colouring of K282 has no automorphism of prime order 97 or 149–241 | Proved, from published upper bounds on smaller Ramsey numbers | [Report](experiments/symmetry-screens/automorphism-theorem.md) |
| There is no nontrivial regular two-graph on 141, 142 or 143 points, so none can be doubled into a colouring at 282–286 | Proved | [Literature update §3](docs/literature-update-2026-12-07.md) |
| Doubling a “twisted” two-graph gives nothing new at 282–286 | Proved, and confirmed by brute force up to 8 points | [Report](experiments/doubled-families/twisted-doubles.md) |

## In progress

| Question | State |
|---|---|
| Do the wave-3 kinds of family have K8-free colourings on 140–281 vertices, and where do they stop? | Partly answered. Of 60,839 families with at most 100 parts, 2,104 have one. The largest has 196 vertices, and none of the 45,879 settled at 200–281 has any. 3,426 timeouts and the larger families are still being tried. [Report](experiments/below-282.md), [live counts](STATUS.md) |

## How to read the evidence

- **A “no” covers its family and nothing else.** It says nothing about colourings with other symmetries, or with none.
- **A timeout is not a “no”.** In families of 120 or more parts, our solver has
  [missed colourings known to be there](experiments/below-282.md).
- **What a 5% sample means, by example.** For the family `z282_h4_p95`, a checker confirmed that its 16,384 cases cover every
  colouring, and then verified the proofs of 820 randomly chosen cases. The other 15,564 rest on the solver. All 91 trees
  sampled this way and later checked in full, about 263,000 proofs, passed.
- **Different names can mean the same family.** Results are counted by name unless a page says otherwise.
- **Where to look things up:** the [ledgers](ledgers/README.md) list every wave-3 family and tree with its evidence, and the
  [index guide](ledgers/family-index-guide.md) explains the names. Replaying a proof needs its certificate. Those of the case trees and
  recent passes are kept privately. The large screens deleted theirs after checking; the [test of 100](experiments/symmetry-screens/cayley-301-400.md)
  shows they can be made again.
