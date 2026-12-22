# Quick checks: cheap tests of ideas, with their numbers

> **Finished** · 2026-12-05 · [Symmetry screens (October to December 2026)](README.md) · [Home](../../README.md)
>
> **In short:** Two dropped ideas: Cayley sum graphs carry 0.7-3.4M mono K8, 30-140 times worse than Paley+1, and mono-K7 counts do not predict where ladders stall.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

Each entry is a test that took minutes and settled whether an idea deserved a track. Counts come from the worker
crate's counter: `../../target/release/clique_census BITS n 7 8` (md5 47cab2b3), where BITS is the upper-triangular
bit string with no header line.

## 2026-12-05: Cayley sum graphs (null)

- **Idea:** a family no screen had touched. Colour x ~ y red iff x + y is a nonzero square in GF(p); a pair with
  x + y = 0 gets a fixed colour c0. These graphs are as pseudo-random as Paley graphs by the character-sum bounds, but
  they are not vertex-transitive.
- **Script:** `sumgraph.py KIND p c0 OUT` (md5 c56216d9…). KIND is `paley` (x − y), `sum` (x + y on GF(p)) or
  `sumstar` (x + y on GF(p) minus 0).

| graph | vertices | mono K8 | mono K7 |
|---|---|---|---|
| Paley(281) (control) | 281 | **0** | 5,979,680 |
| sum graph, GF(281) | 281 | 2,265,550 | 13,447,980 |
| sum graph, GF(283) minus 0 | 282 | 737,289 | 8,428,839 |
| sum graph, GF(293) | 293 | 3,431,556 | 17,869,857 |

- The counts do not depend on c0, because multiplying by a non-square maps one choice to the complement of the
  other.
- **Verdict:** sum graphs are worse than Paley+1 (24,927) by 30–140×. Not near-misses; dropped.

## 2026-12-05: mono-K7 count as a ladder capacity predictor (null)

- **Idea:** a random new row hits each mono K7 of the current colouring with probability 2^-7, so a colouring with
  m7 mono K7s should have one-vertex extensions only while m7 is below about 89n (n·ln2·128). If so, m7 would predict
  where the ladder stalls, and a ladder could minimise m7 at every rung.
- **Measured:** n246 (`../repair/ladder-seeds/n246.txt`) carries **7,111,264** mono K7, more than Paley(281)'s
  5,979,680, against a threshold of about 22,000. Yet n246 was reached through many single-vertex rungs.
- **Why it fails:** ladder extras start as copies of core vertices, and a copy's neighbourhoods hold no core K6
  (c204 has no K7), so copy rows avoid most K7 constraints by construction. Random rows are the wrong model.
- **Verdict:** m7 says nothing about ladder capacity; dropped. The capacity limit is the pairwise one in
  [`../../docs/journal/03-insights.md`](../../journal/03-insights.md) §4.
