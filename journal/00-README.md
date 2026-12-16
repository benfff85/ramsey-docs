# R(8,8) research journal: entry point

Written 2026-12-04 for a future reader (human or model) who has none of the conversations behind this work. It is
the map. The other files carry the detail, and every claim points to where its evidence lives.

[Current status](../STATUS.md) · [Evidence by claim](../RESULTS.md) · [Archive](../docs/README.md)

The December 4 snapshot below predates the [14-conflict K247 colouring](../data/frontier-k247-14conflicts.txt).

## The problem

- **The goal:** prove **R(8,8) ≥ 283** by exhibiting a 2-colouring of the edges of K282 with **no monochromatic K8**
  (a "zero", a K8-free colouring).
- **Bounds recorded in DS1.18** 282 ≤ R(8,8) ≤ 1518. The 1518 is
  Angeltveit–McKay's unpublished bound (DS1 rev. 18 Table Ib); Table Ia still prints Mackey's 1870
  (`../docs/2026-12-07-literature-update.md`).
  - The lower bound is the Paley graph P(281): the quadratic residues mod 281, which is K8-free in both colours
    (Burling & Reyner 1972).
  - The upper bound is Angeltveit–McKay.
- **The project's stance (the owner's directive, 2026-06-25):** never give up; build correct, validated tooling that
  scales with decades of future compute. Exploratory code lives in `single-flip-check/` and never touches the
  production app.

## Status on 2026-12-04, in one paragraph

- **No zero at 282.**
- **The best 282-vertex colouring has 24,927 mono K8** (graph 5578937 in the app DB). It is Paley(281) plus one
  vertex. The completion search found no alternative in 1,182 symmetry-reduced cases. Coverage was checked.
  The symmetric cases have DRAT certificates. Independent certification for h = 1 remains outstanding.
- **The most productive line since mid-November** builds K8-free colourings up from Mathon's (7,7) colouring c204:
  - a ladder of single-vertex extensions with exact conflict repair reached **K244**;
  - the Mathon ∞-pair lift then reached **K246** (`ladder-seeds/n246.txt`, md5 84dfa9f3…);
  - a structural analysis shows this construction saturates near 246–250 and **cannot reach 282**
    (`03-insights.md` §4).
- **Frontier on December 4**
  - rung 245: a viable 9-conflict state;
  - K247: a lifted state at 22 conflicts and falling;
  - six never-resolved cyclotomic field families at n = 289–361 are being re-solved exactly.

## How to read this journal

| file | contents |
|---|---|
| `00-README.md` | this map: conventions, machines, where things live |
| [01-timeline.md](01-timeline.md) | the dated history, Mar–Dec 2026 |
| [02-approaches.md](02-approaches.md) | **every approach tried**: method, scale, numeric outcome, why it failed or what it taught |
| [03-insights.md](03-insights.md) | the mathematical and structural lessons (the most transferable part) |
| [04-artifacts.md](04-artifacts.md) | records and important states, with paths, md5s and verification commands |
| [05-tools.md](05-tools.md) | the tool inventory: what each does, how to build, test and trust it |
| [06-open-questions.md](06-open-questions.md) | what is untried or unresolved, ranked |

## Related records

- [Dated reports and plans](../docs/README.md) and [fleet investigations](../fleet-era/investigations/)
- [Experiment reports](../results-readmes/results/) and [November ladder history](../results-readmes/results/repair/HISTORY-2026-11.md)
- [Plan v3](../docs/2026-11-29-plan-v3.md), [plan v4](../docs/2026-12-05-plan-v4.md) and [plan v5](../docs/2026-12-07-plan-v5.md)

## Conventions (needed to read any file here)

- **Seed format** (`*.txt` colourings): line 1 = n; line 2 = the upper triangle row by row (u < v, u ascending, then
  v ascending), n(n−1)/2 characters, **'1' = red, '0' = blue**.
  - Inside `repair.rs`, colour index 0 = red and 1 = blue.
  - In `--guard-file` / `--avoid` lines, the first number is that colour index.
- **Counting rule:** a claimed zero must be recounted by **three or four independent counters** before it is
  believed (`05-tools.md` §1). In this project, kernels that reported wrong but *better-looking* counts were caught
  this way more than once.
- **"Viable" vs "dead":** a ladder state is *dead* when it holds a rigid conflict that no descent can undo
  (`03-insights.md` §3). Counts of dead states are meaningless. Check with `results/repair/dead/viab.py`, or in
  general with `results/repair/dead/rigid.py`.
- **Machines:**
  - **M4:** Mac M4 Max, 16 cores (12 performance + 4 efficiency), with the whole app stack.
  - **M1:** a MacBook, 8 cores, reached with `ssh macbook-m1` over Tailscale; its login shell is zsh; its tree is
    `~/ramsey-sat/`.
  - **Rented CPUs.** Since December 11, budgeted Vast.ai runs have resumed selected parked trees.
    The M4 checks returned results. See the [compute comparison](02-approaches.md#december-16-compute-comparison)
    and the [sample ledger](../results-readmes/results/ledger/cube-tree-sampled.tsv).
- **Not under version control:** `single-flip-check/` is **not a git repository** (as of 2026-12-04). The app repos
  (ramsey-mw, ramsey-queue-manager, ramsey-worker-rust, ramsey-ui) are on GitHub.

## Public mirror

**https://github.com/benfff85/ramsey-docs** (public, CC BY 4.0, since 2026-12-04) is a scrubbed copy of this journal,
the dated docs, the experiment READMEs, the research notes, and the record colourings (`data/MANIFEST.md`).
- **Refresh it with** `python3 scripts/publish_ramsey_docs.py --push`.
- **What the script does:** it copies the sources, scrubs private paths, domains, hosts and the owner's name, then
  runs an untruncated residual scan that aborts on any hit, then commits with the GitHub no-reply identity.
- **Data is curated by hand:** `data/` in that repo is maintained there, with md5s and lk-verified counts.

## Vocabulary

| term | meaning |
|---|---|
| mono K8 / conflict | a monochromatic 8-clique |
| zero | a colouring with no conflicts |
| c202 / c204 | Mathon's double D(G): of Paley(101) (202 vertices), and of Paley(101) + ∞ (204 vertices, the R(7,7) ≥ 205 colouring) |
| core / extras | c202 or c204 inside a ladder state, and the other vertices |
| rung | one more vertex on the ladder; "rung 245" = making a K8-free K245 |
| copy start | a new vertex that copies an existing vertex's row, joined to it in a chosen colour |
| polish | a repeat repair run from a try's best state |
| ∞ lift | adding Mathon's anti-twin pair ∞0/∞1 to a c202-core state (+2 vertices) |
| guard (`--guard-file`) | sets that the search may never complete into a K8 |
| fleet | the distributed app (MySQL + Redis + Rust workers) that searched 282-vertex colourings, Mar–Oct 2026 |
