# Kejriwal's undecided graphs, checked for (8,8) (2026-12-07)

> **Finished** · 2026-12-07 · [Symmetry screens (October to December 2026)](README.md) · [Home](../../README.md)
>
> **In short:** All 346 undecided graphs of order 282 or more contain an explicit monochromatic K8, verified by our own code. None is (8,8)-good, so they do not prove R(8,8) >= 283.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

**The question.** Kejriwal's sweep (arXiv 2612.04412 §6.1; repository github.com/mayankkejriwal/small-ramsey-lean, commit
8b95565) left some graphs UNDECIDED at its node limit of 3×10^7. Could any of order ≥ 282 be (8,8)-good, with no K8 in
the graph or its complement? One would prove R(8,8) ≥ 283.

**The answer: no.** His two runs list **347 distinct undecided graphs**, **346 of them of order ≥ 282**. Every one of the
346 contains an explicit monochromatic K8, found and verified pair by pair by our own code (`result.txt`).

**How (`check_undecided.py REPO/experiments`).**
- **Reading:** the repository was cloned into a scratch directory, and only its output files were read. None of his
  code was run.
- **Rebuilding each graph from its tag, with our own implementation of the construction in his `families.py`:**
  - `C{n}g{g}m{mask}`: the circulant on Z_n whose connection set is the union of the orbits of H = ⟨g, −1⟩ (in order of
    least element) chosen by the hex mask;
  - `F{q}r{r}c{I}`: GF(q), where x ~ y when x − y = w^j with j mod r in I, w being his primitive element (the same
    choice rule).
- **The search:** every graph is vertex-transitive, so an 8-clique exists exactly when vertex 0 lies in one. The
  search looks for a 7-clique among vertex 0's neighbours (red) or non-neighbours (blue), and the 8-set found is checked
  on all 28 pairs.
- **The cost:** 55 CPU-seconds in all.

**Checking the rebuild (`exact_omega.py`).** For 12 sampled tags where he reports an exact clique number, the rebuilt
graph's clique number was computed exactly, by branch and bound on vertex 0's neighbourhood. All 12 match: 3, or 4 for
F757r9c03. The sample covers circulants and field graphs, including GF(31²). So the graphs checked are his graphs.

**His own partial values agree.** Every undecided line of order ≥ 282 already records an independent set of at least 16
(264 lines) or a clique of at least 14 (124 lines), both ≥ 8. The check above confirms this independently of his code.

**What it means.** His §6.1 sweep (cyclotomic field graphs with index up to 12, and circulants with up to 10 multiplier
orbits, orders up to 1024) contains **no (8,8)-good graph on 282 or more vertices**, with no exception left. It
independently confirms our field and circulant screens for those sub-families.
