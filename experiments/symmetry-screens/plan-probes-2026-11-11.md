# Probes run while writing the 30-day plan (2026-11-11)

> **Finished** · 2026-11-11 · [Symmetry screens (October to December 2026)](README.md) · [Home](../../README.md)
>
> **In short:** One-off probes behind the 11-11 thirty-day plan: seed softness for Paley and Mathon, a K8-free order-170 circulant, primitive group lists, and Kuznetsov's K342 source.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

One-off measurements behind [`docs/2026-11-11-thirty-day-plan.md`](../../archive/plans/2026-11-11-plan-v2.md). The scripts here are probes, not tested tools:
`seed_softness.py` was checked only by reproducing known numbers (Paley(281): 0 mono K8, 784 per flip; Mathon(109):
0 mono K8, 13,734 K7 per vertex per colour, matching `scripts/paley_k7.py`).

- `seed_softness.py paley 281 8 | mathon 109 8 | k342 | k328 a | bits N BITSTRING`: for each edge class, the number
  of forbidden cliques that flipping one edge creates.
- `z170-count-tabu-zero.jsonl`: a K8-free circulant of order 170 found by `orbit_count_tabu` (seed 7).
- `primitive_groups.g`, `primitive-groups-282-300.txt`: GAP listing of the primitive groups of degree 282–300 with
  their ranks (groups above 10^8 elements skipped; those are 2-transitive or of very low rank).
- `kuznetsov-1505.07186-review.tex` and `-review.py.txt`: the arXiv source of Kuznetsov's paper (downloaded
  2026-11-11). Table 2 has the (8,10) circulant K342; the tables after it count cyclic colourings by order. The
  script is Python 2 and was read, not run.
