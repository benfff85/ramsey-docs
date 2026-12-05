# R(8,8) ≥ 283? An open research log

The diagonal Ramsey number R(8,8) is known to lie between **282 and 1518**. The lower bound comes from the Paley graph
on 281 vertices (Burling & Reyner, 1972) and has not moved in over fifty years.

This repository is the complete, honest log of an independent attempt, 2026 onward, to push it to **R(8,8) ≥ 283**:
to find a 2-colouring of the edges of K282 with no monochromatic K8. The work is AI-assisted, with one person
directing and AI agents doing the analysis, engineering and writing. It runs on two Apple-silicon machines.

**It has not succeeded yet.** It records, with numbers, what was tried, what failed and why, and what was learned, so
that later attempts with far more compute (or far better models) can start where this one stopped.

## Status (2026-12-04)

- **Best 282-vertex colouring: 24,927 monochromatic K8.** It is Paley(281) plus one vertex. That route is now
  **provably closed**: the quadratic-residue colouring is the unique K8-free completion of Paley(281) minus a vertex.
- **Largest K8-free colouring built from Mathon's R(7,7) colouring c204: K246.**
  - It comes from a ladder of exact-repair vertex extensions plus Mathon's ∞-pair lift.
  - A structural analysis shows this construction saturates well short of 282.
- **Exact SAT screens** of many structured families at 282+ vertices found no zero other than Paley(281) itself:
  Cayley colourings, prescribed automorphism groups, primitive and coset actions, and cyclotomic field colourings.
  Every complete verdict is independently certified.

## Where to start

1. **`journal/00-README.md`:** the self-contained entry point (conventions, vocabulary, a map).
2. **`journal/02-approaches.md`:** every approach tried, with outcomes and reasons.
3. **`journal/03-insights.md`:** the transferable lessons, for example:
   - local search does not rediscover structured Ramsey colourings;
   - "dead basins" (rigid conflicts that trap descent);
   - the capacity limit of core-plus-extras constructions.
4. **`journal/06-open-questions.md`:** what remains untried, ranked.

## Contents

| path | what |
|---|---|
| `journal/` | the curated journal: timeline, approaches, insights, artifacts, tools, open questions |
| `docs/` | the dated design, plan and report documents behind the journal (Jun–Dec 2026) |
| `results-readmes/` | the per-experiment READMEs (exact commands, numbers and verdicts), in their original directory layout |
| `notes/` | the AI agent's condensed working notes on the research (dense, dated) |
| `data/` | the record colourings with md5s and verified K8 counts (`data/MANIFEST.md`) |
| `fleet-era/` | the fleet-era investigations (Apr–Nov 2026), moved here from the app repo on 2026-12-04: search history, the retired SA/VDS/tabu methods, the Paley and frozen-core investigations, new-base screens, engine performance, the fleet specification and the worker internals |
| `app/` | runbooks for the app stack (single-flip production, graph delta lineage, the Dragonfly upgrade) and the UI design docs |

The research code (a Rust crate of solvers, repair engines and screens) is not included yet. Local paths in these
documents (`ramsey/…`, `~/…`) refer to it. Some private infrastructure details were replaced with placeholders.

## License

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): reuse and adapt freely, with attribution. See `LICENSE`.
