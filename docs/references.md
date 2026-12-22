# References

[Home](../README.md) · [Research note](research-note.md) · Our reading notes: [October 2026](literature-scan-2026-10-19.md), [December 2026](literature-update-2026-12-07.md)

What each source says that matters for R(8,8). Items marked † were taken from a secondary report and not checked at the source.

## Bounds

- **S. Radziszowski, *Small Ramsey Numbers*,** Electronic Journal of Combinatorics, Dynamic Survey DS1, revision 18 (2026).
  [PDF](https://cs.rit.edu/~spr/ElJC/ejcram18.pdf). The standard table. R(8,8) ≥ 282 in Table Ia. Item 2.1(q) calls the bound
  “rather weak” but “not easy to improve”.
- **J. P. Burling and S. W. Reyner, “Some lower bounds of the Ramsey numbers n(k,k)”,** 1972. R(8,8) ≥ 282, from the quadratic
  residues modulo 281. Cited through the survey.
- **V. Angeltveit and B. McKay,** upper bound R(8,8) ≤ 1518, unpublished; listed in the survey's Table Ib. Table Ia prints the older
  published bound 1870 (Mackey, 1994).†

## Constructions near the diagonal

- **G. Exoo and M. Tatarevic, “New lower bounds for 28 classical Ramsey numbers”,** 2015.
  [arXiv 1504.02403](https://arxiv.org/abs/1504.02403). Searched circulants on 282–286 vertices for R(8,8) “despite significant computer
  time” and found nothing. They call the current bound “much too small”.
- **E. Kuznetsov, “Computational lower limits on small Ramsey numbers”,** 2015. [arXiv 1505.07186](https://arxiv.org/abs/1505.07186). A systematic
  study of cyclic colourings. For (8,8), nothing cyclic above 220 vertices except Paley(281), which he calls “deeply isolated”.
- **J. B. Shearer** (J. Combin. Theory A 42, 1986) **and R. Mathon** (J. Combin. Theory B 42, 1987): doubling a Paley-type two-graph,
  which gives R(7,7) ≥ 205 and R(9,9) ≥ 565 (survey item 2.3.j). The same doubling stops at R(8,8) ≥ 221.
- **M. Tatarevic, “On the Ramsey number R(12,12)”,** 2017. [Blog post](https://mtatar.wordpress.com/2017/02/14/r12/). The only diagonal improvement
  since Mathon: a near-miss with a single bad clique, then repaired.
- **G. Exoo, R(5,5) ≥ 43** (1989), explained by L. Ge and others in [arXiv 2212.12630](https://arxiv.org/abs/2212.12630); and [“A lower bound for
  R(5,6)”](https://arxiv.org/abs/2310.17099) (2023). R(5,5) is the one diagonal case where a computer search beat the algebraic bound.
- **G. Exoo,** [Ramsey constructions](https://isu.indstate.edu/~gexoo/RAMSEY/) and [clique numbers of Paley graphs](http://cs.indstate.edu/ge/Paley/cliques.txt).
- **B. McKay,** [Ramsey graph data](https://users.cecs.anu.edu.au/~bdm/data/ramsey.html). The 656 known (5,5)-colourings on 42 vertices.

## Work from 2026

- **M. Kejriwal, “Small Ramsey Numbers in Lean”,** [arXiv 2612.04412](https://arxiv.org/abs/2612.04412). Sweeps 149,773 algebraic graphs up to order 1024 and finds
  nothing past Paley(281) for (8,8). A heuristic search for an extension of Paley(281) leaves about 34,600 conflicts. We
  [settled the 346 graphs](../experiments/symmetry-screens/kejriwal-undecided-graphs.md) it left undecided at 282 and above.
- **F. Cremer, “Lower bounds for Ramsey numbers: R(6,8) ≥ 135 and R(8,10) ≥ 345”,** [arXiv 2610.12122](https://arxiv.org/abs/2610.12122), with [witnesses](https://github.com/fritzcremer/ramsey-lower-bounds). Adds vertices to published
  colourings and repairs the conflicts exactly. Our repair ladder uses the same ideas.
- **A. Nagda, P. Raghavan and A. Thakurta, “Reinforced Generation of Combinatorial Structures: Ramsey Numbers”** (AlphaEvolve), [arXiv 2603.09172](https://arxiv.org/abs/2603.09172). Nine off-diagonal improvements found with AI. No diagonal
  case beyond R(4,4).
- **B. Przybocki, J. Mackey, M. Heule and B. Subercaseaux, “Doubly Saturated Ramsey Graphs”,** [arXiv 2604.21187](https://arxiv.org/abs/2604.21187). In such a graph, changing any
  one edge creates a forbidden clique. About three quarters of Paley graphs of prime order have the property.
- **M. Tatarevic, “A constructive two-parameter Ramsey increment”,** [arXiv 2608.06531](https://arxiv.org/abs/2608.06531). A general inequality; for (8,8) it gives only 233.
- **S. Coniglio, F. Furini, I. Ljubić, P. San Segundo, J. Thürauf and E. Traversi,** integer programming over circulant graphs,
  [arXiv 2608.18769](https://arxiv.org/abs/2608.18769). Reaches 410 vertices for R(3,n), far from K8.

## Methods

- **A. Biere and others, CaDiCaL and Kissat,** the SAT solvers, and the IPASIR-UP interface that lets our code add conditions during a solve.
- **Z. Li, C. Duggan, C. Bright and V. Ganesh, “Verified Certificates via SAT and Computer Algebra Systems for the Ramsey R(3,8) and
  R(3,9) Problems”,** IJCAI 2025, [arXiv 2502.06055](https://arxiv.org/abs/2502.06055). Cube-and-conquer with certified proofs. Our case trees follow the same plan.
- **M. Kirchweger and S. Szeider, “SAT Modulo Symmetries”,** CP 2021. Symmetry breaking during the search instead of before it.
- **P. Jha and others, “AlphaMapleSAT”** ([arXiv 2401.13770](https://arxiv.org/abs/2401.13770)) and **M. Kirchweger and others, “Smart Cubing for Graph
  Search”** ([arXiv 2501.17201](https://arxiv.org/abs/2501.17201)): choosing where to split.†
- **H. Harborth and S. Krause, “Distance Ramsey numbers”,** Utilitas Mathematica 70, 2006. Colourings that depend on |i − j| only.†
- **M. L. Dawsey and D. McCarthy, “Generalized Paley graphs and their complete subgraphs of orders three and four”,** [arXiv 2006.14716](https://arxiv.org/abs/2006.14716). They bound multicolour numbers, so they do
  not help with R(8,8).

## Groups

- **GAP** and its small-groups, primitive-groups and transitive-groups libraries supplied the groups for the symmetry screens.
