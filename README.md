# R(8,8) ≥ 283? An open research log

The diagonal Ramsey number R(8,8) is known to lie between **282 and 1518**. The lower bound comes from the Paley graph
on 281 vertices (Burling & Reyner, 1972) and has not moved in over fifty years. The upper bound is Angeltveit–McKay's
unpublished one; the survey's published table gives 1870.

This repository is the complete, honest log of an independent attempt, 2026 onward, to push it to **R(8,8) ≥ 283**:
to find a 2-colouring of the edges of K282 with no monochromatic K8. The work is AI-assisted, with one person
directing and AI agents doing the analysis, engineering and writing. It runs on two Apple-silicon machines.

**It has not succeeded yet.** It records, with numbers, what was tried, what failed and why, and what was learned, so
that later attempts with far more compute (or far better models) can start where this one stopped.

**The note:** [`docs/2026-12-07-note-r88-draft.md`](docs/2026-12-07-note-r88-draft.md) is a living draft, updated as
runs finish. It covers:
- certified negative results for structured colourings at 282+ vertices;
- the rigidity of Paley(281);
- a K8-free K246;
- K8-free circulants on 217 and 218 vertices;
- what remains open.

## Status (2026-12-11)

- **Best 282-vertex colouring: 24,927 monochromatic K8.** It is Paley(281) plus one vertex. That route is now
  **provably closed**: the quadratic-residue colouring is the unique K8-free completion of Paley(281) minus a vertex.
- **Largest K8-free colouring built from Mathon's R(7,7) colouring c204: K246.**
  - It comes from a ladder of exact-repair vertex extensions plus Mathon's ∞-pair lift.
  - A structural analysis shows this construction saturates well short of 282.
- **Exact SAT screens** of many structured families at 282+ vertices found no zero other than Paley(281) itself:
  - Cayley colourings, prescribed automorphism groups, and primitive and coset actions;
  - circulants with a multiplier group (160 of 187 at 282–300 closed);
  - Mathon-type doubled two-graph families, and SL(2,q) homogeneous spaces;
  - cyclotomic field colourings.

  Every SAT closure is independently certified (LRAT).
- **Lex-aware cube trees close families that whole SAT runs could not,** with every leaf LRAT-certified and the
  leaves checked to partition the search. Among them:
  - every one-orbit cyclic doubled family at 282–286;
  - all 11 groups of order 140 plus a fixed point at 282;
  - c282_1_5_m94, a 94-part family at 282 that 8 h and 24 h whole runs could not close (12-10);
  - by 12-11, 80 "wave 3" families at 282 (Z_N acting on copies of unequal sizes).

  That is 87 cube-tree closures in all.
- **Closure by restriction.** Deleting fixed points maps a family onto a smaller certified one, and a K8-free
  colouring stays K8-free. That closes 1,004 more families at 283–300 with no solver time.
- **Wave 3 at 282–286: 956 of 2,674 families are closed.**
- **Method findings (12-08 and 12-09):**
  - a short re-split cap made heavy-tailed cube trees up to 19.5× cheaper;
  - lex symmetry breaking was missing symmetries (relative translations between copies), and adding them cut hard
    cases 3×;
  - a per-family CPU budget now defers the rare very costly family;
  - certifying an expensive tree costs about as much as solving it.
- **A blind spot in the zero search, checked (12-10).**
  - Finding a zero depends on the SAT solver's configuration. On the Paley(281) control, CaDiCaL's default missed
    the zero in one labelling within 900 s, while its `sat` configuration found it in under a second in all three.
    On five other known-zero controls the default was the faster one.
  - So every open family of the main types was swept with the `sat` configuration: 19,461 in all.
    - Wave 3 at 282–300, six hard 282-level families, the coset families on 288 points and the Cayley families of
      order 288.
    - There were no zeros. The sweeps also refuted 518 families, each certified independently.
- **Many differently presented families turn out to be isomorphic** (34 of 48 at 282–286), and the labelling alone
  changes solve times by up to 6.4×. Results are counted per isomorphism class.
- **No nontrivial regular two-graph exists on 141–143 points,** so the regular-two-graph doubling route is empty at
  282–286.
- **Running:**
  - budgeted cube trees through the remaining wave-3 families at 282;
  - z282_h4_p95, a 95-part circulant family with a multiplier group of order 4, 59% done;
  - 120 s lex reruns of earlier timeouts, which have so far certified 8,045 more coset families on 288 points
    and 3,223 more Cayley families at 281–300.

  **No zero (K8-free colouring) has been found at 282+.**
- **Live counts,** refreshed with every sync:
  - [`results-readmes/results/perm-screen/wave3-lex-282-t300/README.md`](results-readmes/results/perm-screen/wave3-lex-282-t300/README.md)
    (wave-3 status table);
  - [`results-readmes/results/ledger/README.md`](results-readmes/results/ledger/README.md) (closure ledgers).

## Where to start

0. **`docs/2026-12-07-note-r88-draft.md`:** the note, a summary of what is established, with pointers to the evidence.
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
