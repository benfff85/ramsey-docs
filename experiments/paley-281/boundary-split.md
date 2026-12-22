# Paley boundary-replacement assessment — 2026-09-02

> **Finished** · 2026-09-02 · [Paley(281) and its neighbourhood](README.md) · [Home](../../README.md)
>
> **In short:** Exact SAT search for a different row replacing vertex 0 of Paley(281). Hamming shells 1-8 are UNSAT, so any alternate completion differs in at least nine edges; the global question stays open.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

## Question

Delete vertex 0 from Paley(281), hold the resulting 280-vertex core fixed, and ask whether a
different row for the deleted vertex can restore a monochromatic-K8-free 281-vertex graph.

For each red K7 in the core, the new row must contain a blue incident edge. For each blue K7,
it must contain a red incident edge. This gives an exact SAT instance with one variable per
incident edge—no objective proxy or clique-count relaxation.

## Encoding checks

- Variables: 280 completion edges.
- Core clauses: 2,915,360 red K7 + 2,915,360 blue K7.
- The equal color counts are a Paley self-complementarity check.
- Clauses stream to disk; the generator does not retain 5.8 million clauses in memory.
- SAT models are rebuilt as full graphs and recounted with the worker's independent clique kernel.
- P5 anchors exercise both SAT and UNSAT solver paths.
- A sequential-counter encoding for Hamming bounds was checked exhaustively for every primary and
  auxiliary assignment on a mixed-sign small case.

The generator fixes one changed edge rather than using only a 280-literal “not the known row”
clause. This is equisatisfiable: affine Paley automorphisms fixing the deleted vertex, combined
with global color complementation for a nonresidue multiplier, act transitively on the 280
incident edges and preserve differences from the known Paley row. The implementation checks this
over every row and every multiplier of the P13 anchor.

## Results

All solver runs were low-priority and left the live fleet running.

| Query | Solver / limit | Result | Process time | Peak RSS reported by CaDiCaL |
|---|---:|---:|---:|---:|
| Exact, original row block | CaDiCaL 3.0.1 / 120 s | UNKNOWN | 119.87 s | 3,627.67 MB |
| Exact, original row block | Kissat 4.0.4 / 120 s | UNKNOWN | 119.87 s | — |
| Exact, canonical changed edge | CaDiCaL / 120 s | UNKNOWN | 119.43 s | 3,184.16 MB |
| Exact, canonical changed edge | Kissat / 120 s | UNKNOWN | 119.87 s | — |
| Exact, canonical, UNSAT preset | CaDiCaL / 120 s | UNKNOWN | 119.83 s | 3,157.42 MB |
| Hamming distance 1..1 | CaDiCaL UNSAT preset / 30 s | **UNSAT** | 1.36 s | 752.31 MB |
| Hamming distance 1..2 | CaDiCaL UNSAT preset / 30 s | **UNSAT** | 1.46 s | 825.91 MB |
| Hamming distance 1..4 | CaDiCaL UNSAT preset / 30 s | **UNSAT** | 2.94 s | 1,097.56 MB |
| Hamming distance 1..8 | CaDiCaL UNSAT preset / 30 s | **UNSAT** | 21.15 s | 2,269.20 MB |
| Hamming distance 1..9 | CaDiCaL UNSAT preset / 45 s | UNKNOWN | 44.95 s | 2,970.45 MB |
| Hamming distance 1..16 | CaDiCaL UNSAT preset / 30 s | UNKNOWN | 29.97 s | 2,056.28 MB |

Certified conclusion: **if the fixed Paley-minus-one core has any alternate mono-K8-free
completion, it differs from the Paley row in at least nine incident edges.** The global existence
question remains open; an UNKNOWN timeout is not evidence of UNSAT.

## Reproduction

```bash
cargo build --release --bin boundary_split

# Exact alternate-completion query
target/release/boundary_split gen-alt 281 7 0 results/boundary_split/p281-minus-v0-alt-k8-sym.cnf
nice -n 15 cadical --unsat -t 120 results/boundary_split/p281-minus-v0-alt-k8-sym.cnf

# Certified radius-eight query
target/release/boundary_split gen-alt-within 281 7 0 8 results/boundary_split/p281-minus-v0-alt-k8-within8.cnf
nice -n 15 cadical --unsat -t 30 results/boundary_split/p281-minus-v0-alt-k8-within8.cnf

# Verify a SAT solver transcript and optionally write graph edge data
target/release/boundary_split verify-alt 281 7 0 solver.out candidate.edges
```

## Implication for the search

Single-row boundary replacement is still an exact, worthwhile branch, but it is not a cheap local
move around Paley: the first eight Hamming shells are empty. The next computation should partition
the remaining exact query (for example with reproducible cubes over difference variables) rather
than merely extending one monolithic CDCL timeout. In parallel, boundary replacement should be
tested on non-Paley mono-K8-free 281-vertex cores, where the large Paley automorphism orbit and its
apparent local rigidity no longer dictate the landscape.
