# Paley(281) and its neighbourhood

[Experiments](../README.md) · [Results and evidence](../../RESULTS.md) · [The colouring](../../data/paley281.txt)

**The question.** Number 281 points from 0 to 280 and make a line red when the difference is a square modulo 281. This colouring has
no one-colour K8, and it is why R(8,8) is at least 282. Can one more point be added? And if not, how close can we get?

## No extension exists

Any K8-free colouring of 282 points that contained Paley(281) minus a point would give a second way to complete that
280-point piece. So we asked the solver for a completion other than Paley's own.

- **The search is complete.** Symmetry cut the problem to 1,182 cases, and all of them were refuted, in 260 core-hours. A separate
  check confirmed that the cases cover everything. [Report](2026-10-10-completion-uniqueness.md)
- **How sure are we?** Every completion with some extra symmetry is ruled out by an independently checked proof. The unrestricted
  case rests on complete runs of two well-known solvers, CaDiCaL and Kissat, without a checked proof. Producing one is
  [in the backlog](../../PLAN.md#waiting).
- **What it means.** A search that keeps the Paley core can lower the count, but it can never reach zero. That ended the
  [seven-month local search](../../archive/fleet-era/README.md).

## Nothing close by

- Any other K8-free colouring of 281 points differs from Paley(281) in at least [19 lines](2026-10-11-neighbourhood.md) (computed, not certified).
- Exact searches of about 1.1 million small windows [found no better neighbour](../../archive/2026-06-windowed-maxsat/README.md).
- At the smaller prime 101, deleting up to seven points and rebuilding [always led back to Paley](2026-10-13-delete-and-extend.md).

## The best 282-point colouring

Adding a point to Paley(281) costs at least some one-colour K8s. The best we know leaves **24,927** of them.

| Date (2026) | One-colour K8 | How |
|---|---:|---|
| June 13 | 775,642 | Two months of local search from a random extension |
| June 14 | 27,401 | Paley(281) kept fixed, one new point optimised in five minutes |
| June to September | 25,840 in June, 25,439 in September | Millions of steps of local search with random kicks |
| October 30 | **24,927** | A new point whose lines follow a symmetry of order 14 ([report](2026-10-30-record-24927.md)) |

Later searches over [symmetric points](symmetric-row-search.md), [pairs of points](two-vertex-search.md) and a
[two-day fleet run](offline-descent.md) found nothing lower.

## Reports

| Page | Dates | In short |
|---|---|---|
| [Replacing one row of Paley(281)](boundary-split.md) | 2026‑09‑02 | Exact SAT search for a different row replacing vertex 0 of Paley(281). Hamming shells 1-8 are UNSAT, so any alternate completion differs in at least nine edges; the global question stays open. |
| [Can Paley(281) be extended? SAT pilot on smaller primes](2026-10-03-extension-pilot.md) | 2026‑10‑03<br>to 2026‑10‑05 | Exact SAT pilot: Paley(137) has no one-vertex extension (16,384 of 16,384 cubes UNSAT, 10.3 core-days, uncertified). Paley(149) projects 160 core-days, so brute force cannot reach 281. |
| [No symmetric one-vertex extension](2026-10-08-symmetric-extensions.md) | 2026‑10‑08 | Every residue-subgroup-invariant one-vertex extension of Paley(281) is UNSAT, orders 140 down to 2. All eleven UNSATs are DRAT-verified, so no symmetric witness exists. |
| [Remove one vertex, add two: symmetric cases](2026-10-08-two-vertex-extensions.md) (superseded) | 2026‑10‑08<br>to 2026‑10‑10 | Symmetric two-vertex extensions of Paley(281) minus a vertex: both families UNSAT for every order, including the 467 core-hour swap h=1 case. Superseded by the completion-uniqueness result. |
| [Summary of the week of October 8–14](2026-10-14-week-summary.md) | 2026‑10‑08<br>to 2026‑10‑14 | Week record: Paley(281) has no one-vertex mono-K8-free extension; any other K8-free K281 differs from it in at least 19 edges; no order 282-300 invariant Cayley colouring avoids K8. |
| [Completion uniqueness: no one-vertex extension at all](2026-10-10-completion-uniqueness.md) | 2026‑10‑10<br>to 2026‑10‑11 | All 1,182 symmetry-reduced cases are UNSAT (260 core-hours): the quadratic-residue row is the only K8-free completion of Paley(281) minus a vertex, so Paley(281) has no one-vertex extension. The symmetric cases have checked proofs; the unrestricted case does not yet. |
| [Delete several vertices and extend](2026-10-13-delete-and-extend.md) | 2026‑10‑10<br>to 2026‑10‑13 | Delete-and-extend ladder on Paley graphs: Paley(101) has no non-obvious completion for any deleted set up to 7 vertices; Paley(281) rung 2 is out of reach. |
| [How far is the nearest other colouring of K281?](2026-10-11-neighbourhood.md) | 2026‑10‑11 | Any other mono-K8-free colouring of K281 differs from Paley(281) in at least 19 edges (MIP lower bound). Campaign 10's kicks always return to the exact Paley core. |
| [The record: 24,927 one-colour K8 at 282](2026-10-30-record-24927.md) | 2026‑10‑30<br>to 2026‑11‑11 | Paley(281) plus one symmetric-row vertex gives 24,927 mono-K8s, 512 below the prior record 25,439. Searches of symmetric and local neighbourhoods found nothing lower; R(8,8) is unchanged. |
| [Searching symmetric rows below 24,927](symmetric-row-search.md) | 2026‑10‑30<br>to 2026‑11‑02 | Symmetric-row local search on Paley(281)+1: the 24,927 record stands after tabu, ILS, tempering and census sweeps. No row below 24,927 was found; best non-record row is 24,993. |
| [Searching pairs of symmetric rows](two-vertex-search.md) | 2026‑10‑30<br>to 2026‑11‑02 | Two-vertex extension of Paley(281)-0 with symmetric rows: every search restart ended with the second vertex equal to the Paley row (QR). Nothing below the 24,927 record was found. |
| [Local descent from the record on one machine](offline-descent.md) | 2026‑11‑02 | Usage of the offline_descent binary, a single-machine fleet walk for graphs not in the DB. The record-s1 run (1,000 stages, 3 threads) found no floor below 24,927. |
