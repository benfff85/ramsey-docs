# Literature and lead scan (2026-10-19)

> **Finished** · 2026-10-19 · [Reading guide](README.md) · [Home](../README.md)
>
> **In short:** Literature scan: R(8,8) lies in 282-1518; no published non-cyclic Cayley search exists, and Mathon doublings for q at least 137 have 1.9M+ mono K8, so they are useless seeds.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

The question: has the Cayley orbit screen been tried before, and does the literature since the June scan
(`reference_r88_literature` in memory, `ramsey-mw/docs/investigations/search-history.md`) offer any
other leads?

## Current status of R(8,8)

**282 ≤ R(8,8) ≤ 1518** in Radziszowski's survey DS1, revision 18 (24 April 2026). (12-07 correction: 1518 is
Angeltveit–McKay's unpublished bound from Table Ib; Table Ia prints Mackey's 1870. See
[`2026-12-07-literature-update.md`](literature-update-2026-12-07.md).)
- The lower bound is Burling–Reyner (1972), from Paley(281).
- The upper bound is Angeltveit–McKay.
- Survey item 2.1(q): "Some lower bounds in Table Ia, like for R(6,8) or R(8,8), may seem rather weak, yet
  they are not easy to improve. For comments on R(8,8) see [ExT]."
- Exoo–Tatarevic (2015): "the current lower bound seems much too small".

## Has the orbit screen been tried?

I found no published exhaustive search over non-cyclic Cayley colourings of the groups of order 282–300.
The closest work:
- **Exoo–Tatarevic, EJC 22(3) P3.11 (2015), arXiv 1504.02403.**
  - They searched circulants of orders 282 to 286 for R(8,8) heuristically, "despite significant computer
    time", and found nothing.
  - On the 28 numbers they studied: "for every problem considered here, circulant colorings do better" than
    Cayley colourings from other groups. Their guess at the reason is that cyclic groups have elements of
    larger average order.
- **Kuznetsov, arXiv 1505.07186 (2015).** A systematic review of cyclic colourings.
  - For (8,8) he found "a group of closely related colorings at order 220 and no other colorings larger
    than 206".
  - He calls Paley(281) "deeply isolated", and adds that there are "strong indications that 'regular'
    colorings are likely to disappear at much lower orders".
- **Exoo's Cayley colourings over nonabelian groups of order pq.** These give off-diagonal records such as
  R(4,8) > 55 (group of order 55) and R(5,17) > 283, but no diagonal ones.

**The Paley(281) results (week summary theorems 1–6) have no published counterpart that I found.**
arXiv 2411.04267 runs exhaustive one-vertex extension checks on the known R(5,5) and R(4,6) graph sets only.

## New since June: AI-driven search

- **Nagda, Raghavan and Thakurta (AlphaEvolve), arXiv 2603.09172 (Mar–Apr 2026).**
  - Nine off-diagonal improvements: R(3,13), R(3,18), and R(4,13) through R(4,20).
  - The only diagonal case they report is R(4,4), recovered via Paley(17). They make no attempt at R(5,5)
    or above.
  - They note that the algorithms they found are specific to each Ramsey number, and that clique counting
    was not the bottleneck.
- **arXiv 2610.12122 (October 2026): R(6,8) ≥ 135 and R(8,10) ≥ 345.**
  - Method: add vertices to published colourings (Exoo–Tatarevic K133, Kuznetsov's circulant K342), then
    repair the resulting conflicts with exact local search, using all edges and no imposed symmetry.
  - The repair uses tabu, Metropolis acceptance, "risk chains", ejection chains, and mutation followed by
    repair.
  - The code was written by Codex and ran on up to 76 cores. Results were checked with two independent
    checkers and Cliquer.
  - R(6,8) is one of the two "weak but hard" bounds named in survey item (q).
  - This recipe does not carry over to R(8,8): theorem 1 rules out any witness containing
    Paley(281) − v, and every other structured seed we know is far worse (below).
- **arXiv 2608.18769 (August 2026).** Integer-programming branch-and-cut over circulants. It covers R(3,n)
  for 24 ≤ n ≤ 49, with circulants up to 410 vertices. K8 constraints are far beyond that scale.

## Computations for this scan

**1. Mathon–Shearer doubling is closed for R(8,8).**
- The doubling: if Q_p has no K_k, then R(k+1, k+1) ≥ 2p + 3 (survey 2.3.j). For R(8,8) that needs a
  K7-free Q_p, and the bound is 2p + 3.
- In Exoo's table of Paley clique numbers (to 14,000), the largest prime with ω(Q_p) = 6 is **109**. That
  gives only R(8,8) ≥ 221, which matches Kuznetsov's order-220 colourings.
- For the ω = 7 primes, I counted K8s in the doubled colouring. Every vertex's red and blue neighbourhoods
  are copies of Q_q, so the count is mono K8 = (q + 1) · K7(Q_q) / 2 (`scripts/paley_k7.py`):

  | q | vertices | K7(Q_q) | mono K8 |
  |---|---|---|---|
  | 109 | 220 | 0 | **0** (the R(8,8) ≥ 221 colouring, a check on the count) |
  | 137 | 276 | 27,948 | 1,928,412 |
  | 149 | 300 | 22,052 | 1,653,900 |
  | 157 | 316 | 40,820 | 3,224,780 |
  | 181 | 364 | 130,320 | 11,859,120 |

- The fleet's best is 25,439. So Mathon colourings are useless as seeds, even after deleting vertices: the
  graph is vertex-transitive, so deleting 18 of 300 vertices removes at most 18 · 8/300 of the K8s.

**2. The R(5,5) analogue (`scripts/r55_vs_paley.py`).**
- R(5,5) is the only diagonal case where computer search beat the algebraic bound: Exoo's 42 vertices
  against Paley(41).
- Of McKay–Radziszowski's 656 known (5,5,42)-graphs (328 up to complement), **none contains Paley(41) or
  even Paley(41) − v** as an induced subgraph.
- Their automorphism groups have **order 1 (212 graphs) or 2 (116 graphs)**.
- This holds although Paley(41) − 0 does have completions other than QR (week summary theorem 6). Those
  completions go nowhere either.
- So the one diagonal improvement over Paley came from asymmetric graphs unrelated to Paley. That agrees
  with theorem 1 here, and it is evidence against highly symmetric witnesses in general.

## What this means for the search

1. **The Cayley screen has a weak prior.** Circulants beat other Cayley colourings in every case Exoo and
   Tatarevic studied, and regular colourings die out near order 220. It is still the only exhaustive,
   exactly checked search of these groups, and it found Paley(281) five times as a control.
   - Finish m = 26, which is already paid for.
   - Do not extend to m = 27 by default: it costs about twice as much, roughly 12 days, for a family with
     a weak prior.
2. **Colourings with a prescribed, non-transitive automorphism group** have not been tried for R(8,8),
   as far as the literature shows.
   - Examples: bicirculants on Z141 with 2 vertex orbits, Z47 with 6 orbits, or Z94 with 3 orbits, each
     with a multiplier subgroup.
   - `cayley_orbits` extends to these directly: a mask per (vertex, edge class), and a clique check through
     one representative of each vertex orbit.
   - Exoo and Tatarevic used block-circulants only for off-diagonal numbers.
   - The R(5,5) result above argues against high symmetry, so treat this as cheap coverage, not a likely
     hit.
3. **Asymmetric local search has no good seed.** Unstructured descents bottomed out near 775k (campaign 1),
   order-282 Cayley colourings near 878k (D141), and Mathon colourings at 1.6M or more. The Paley-core
   seeds, from 25k up, are provably dead.
   - The October 2026 repair toolkit (risk chains, ejection chains, mutation followed by repair) is
     worth porting only once a non-Paley seed within a few thousand K8s exists.
4. **Write up and certify theorems 1–7.** The literature has no structural result on the R(8,8) lower bound
   since 1972. Sharing them with Exoo, Tatarevic, Kuznetsov or Radziszowski could also bring in unpublished
   attempt data. Whether to do so is the owner's call.

## Deeper review: full texts (2026-10-19)

**How the diagonal records were actually made.**
- **R(5,5) ≥ 43 (Exoo 1989).** The start was Cyclic(43), a circulant with red distances
  {1, 2, 7, 10, 12, 13, 14, 16, 18, 20, 21}.
  - It has exactly **one orbit of bad cliques**: 43 red K5s (i, i+1, i+2, i+22, i+23), and no blue K5.
  - Exoo deleted vertex 0, which leaves 38 red K5s, then flipped 16 edges from red to blue: 15 of
    distance 1 and one of distance 21. No new K5 appeared. (Source: arXiv 2212.12630.)
- **The same pattern recurs:**
  - Exoo–Tatarevic R(5,10): a circulant K149 with exactly 149 mono K5s, one orbit, then local search,
    delete one vertex, local search.
  - R(4,8): block-circulant colourings on 60 vertices with about 60 bad subgraphs, minus 2 vertices.
  - Tatarevic R(12,12) ≥ 1640 (the only diagonal improvement since Mathon): the inequality construction
    from Mathon's (11,11)-colouring, plus one vertex, gave a colouring with **one** K_k, which local
    improvement then removed.
- **R(5,6) ≥ 59 (Exoo 2023).** Random start, steepest single-edge descent on 414 threads. The same code
  "failed to find any colorings that improve the known lower bounds" for R(5,5), R(4,6), R(3,10) and
  R(3,3,3,3).
- **R(6,8) and R(8,10) (Cremer 2026).**
  - The added vertex created 281 conflicts at R(6,8), and at R(8,10) 10,146 (K343) and 19,271 (K344).
  - Exact repair cleared all of them; the R(8,10) K343 coloring ended 874 edges from its starting copy.
  - These seeds came from connected families. Paley(281) is isolated: theorem 4 puts any other K8-free
    K281 colouring at least 19 edges away.

**The lesson that matters:** every diagonal or near-diagonal improvement since 1989 started from a
**near-miss with very few bad-clique orbits** on n + 1 or more vertices, then deleted vertices and
repaired. **Our orbit screen keeps only zeros, so it throws away exactly the objects those methods start
from.**

**Kuznetsov's "degenerate colorings" (§7) are our cyclic orbit method.** These are circulants fixed by a
multiplier subgroup, run for 100 < N < 250 with up to 22 orbits (the first two classes for N < 1000). He
found Paley(281) this way, and the R(7,7) cyclic 202, which is the block colouring (A Ā; Ā A) with
A = Paley(101). Our sweep of 281–300 at m ≤ 26 therefore extends his range. Our non-cyclic H has no
counterpart in his work.

**Exoo's pq colourings** (R(5,17) ≥ 283 and others) use the degree-q action of Z_q ⋊ Z_p. That is again
a circulant with a multiplier subgroup. His "multiple copies of a group" construction for cages is the
block-Cayley idea (lead 2). It has not been used for Ramsey numbers.

**Wesley (2025)** shows that two-block "Paley-type" circulants (blocks Q and N over F_q) are tight for
book Ramsey numbers. Where such a colouring is vertex-transitive, it is Cayley on a group of order 2q, so
our sweep already covers it. The non-vertex-transitive cases are the new family.

**Checked and not useful for R(8,8):**
- Xu–Shao–Radziszowski-type inequalities: R(7,7) ≥ 205, so R(7,8) ≥ 217 and R(8,8) ≥ about 233.
- 2.3.h with (8,4) and (8,5) graphs: at most about 216.
- Kuznetsov's doubling patterns: (4,8) colourings of order at most 58 give about 230.
- The AlphaEvolve paper: graph sizes are small, the algorithms are specific to each Ramsey number, and
  it makes no attempt at R(5,5) or above.

## Leads after the deeper review

1. **Near-miss mining in `cayley_orbits`.** Record every union with at most T mono-K8s through e, not
   only zeros.
   - A cheap version: when the early-exit search needs more than X nodes, finish an exact count capped at
     T. Bad unions find their first clique fast, so they cost nothing extra.
   - A test from history: Cyclic(43) at k = 5 has exactly 5 red K5s through each vertex.
   - What a hit is worth: a one-orbit near-miss on N = 283 has 8 bad K8s per vertex, so 275 remain
     after deleting one vertex. That is about 90× below the fleet's dead Paley basin (25,439).
   - The measurement is informative either way: it is the first map of how close symmetric colourings
     of order 283–300 come to good.
   - m = 26 started 2026-10-19 01:05Z. Restarting it with recording costs only the hours run so far.
     Re-running m ≤ 25 later costs roughly what those stages cost the first time.
2. **Block-circulant and prescribed-automorphism colourings** (Z141 × 2, Z47 × 6, Z71 × 4,
   Wesley-type 2-block): the same orbit machinery, with a clique check per vertex-orbit representative.
3. **Port Cremer's repair toolkit** (risk chains, global preparation, section crossover) once lead 1 or 2
   yields a seed.

## Sources

- Radziszowski, Small Ramsey Numbers, DS1 rev. 18: https://cs.rit.edu/~spr/ElJC/ejcram18.pdf
- Exoo–Tatarevic 2015: https://arxiv.org/abs/1504.02403
- Kuznetsov 2015: https://arxiv.org/abs/1505.07186
- Exoo, Ramsey constructions: https://isu.indstate.edu/~gexoo/RAMSEY/ ; Paley clique table: http://cs.indstate.edu/ge/Paley/cliques.txt
- Nagda–Raghavan–Thakurta 2026: https://arxiv.org/abs/2603.09172
- R(6,8) ≥ 135, R(8,10) ≥ 345 (2026): https://arxiv.org/abs/2610.12122
- Circulant integer programming (2026): https://arxiv.org/abs/2608.18769
- Mathon-type digraph construction (McCarthy–Monico 2024): https://arxiv.org/abs/2408.04067
- One-vertex extension checks: https://arxiv.org/abs/2411.04267
- McKay's Ramsey graph data: https://users.cecs.anu.edu.au/~bdm/data/ramsey.html
- Exoo's R(5,5) construction, explained: https://arxiv.org/abs/2212.12630
- Exoo, A lower bound for R(5,6) (2023): https://arxiv.org/abs/2310.17099
- Exoo, Some applications of pq-groups in graph theory: https://isu.indstate.edu/~gexoo/RAMSEY/pq.pdf
- Tatarevic, On the Ramsey number R(12,12): https://mtatar.wordpress.com/2017/02/14/r12/ ; graphs: https://github.com/milostatarevic/ramsey-numbers
- Cremer's witnesses: https://github.com/fritzcremer/ramsey-lower-bounds
- Wesley, Lower bounds for book Ramsey numbers: https://arxiv.org/abs/2410.03625
- Rowley, SAT-solver multicolour bounds: https://arxiv.org/abs/2203.13476
- Xu–Radziszowski, An improvement to Mathon's cyclotomic Ramsey colorings: https://www.combinatorics.org/ojs/index.php/eljc/article/view/v16i1n1
