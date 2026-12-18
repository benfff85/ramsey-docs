# Research archive

[Overview](../README.md) · [Current status](../STATUS.md) · [Results and evidence](../RESULTS.md) · [Primer](PRIMER.md)

See the [active 30-day plan](2026-12-18-plan-claude.md), December 18 to January 16, for the schedule and decision
gates. The [current priorities](../STATUS.md#research-priorities) and [research note](2026-12-07-note-r88-draft.md)
incorporate later work.

| To explore | Start with |
|---|---|
| What happened and when | [Journal](../journal/00-README.md) and [timeline](../journal/01-timeline.md) |
| Which ideas worked | [Approaches](../journal/02-approaches.md), [lessons](../journal/03-insights.md) and [December leads](../journal/06-open-questions.md) |
| Search methods and evidence | [Experiment reports](../results-readmes/results/), [ledgers](../results-readmes/results/ledger/README.md) and [data](../data/MANIFEST.md) |
| How the search runs | [Unattended runbook](../results-readmes/results/cube-tree/a3/README-unattended.md), [tools](../journal/05-tools.md) and [app runbooks](../app/) |
| Earlier work | [Fleet investigations](../fleet-era/) and [dated working notes](../notes/) |

Local paths in the reports preserve the names of private experiment files. The public copies of the experiment
READMEs are under [results-readmes/results](../results-readmes/results/).

## Plans and background

| doc | what it is |
|---|---|
| `2026-12-07-note-r88-draft.md` | **Living research note** certified negative results for structured colourings at 282+, the rigidity of Paley(281), the K246, the 217/218 circulants, observations on method, and what remains open |
| [30-day plan, December 18](2026-12-18-plan-claude.md) | **Active December 18–January 16.** It covers the parked 282 trees after the fresh queue drains, offline tests of the split choice and a CPU-time cap, certification priced by pilots (Paley h = 1 and full checks that close families by restriction), a time-boxed Toeplitz search, and a single stop rule. The review comments that shaped it are kept inline. January 4–5 is the midpoint review. |
| [Plan v5](2026-12-07-plan-v5.md) | December 7–17 (superseded by the December 18 plan). The December 16 review updated the 282 queue, proof checks, December 20 ladder decision and January review. |
| `2026-12-05-plan-v4.md` | The plan for 12-06 only (superseded by v5): lex symmetry breaking replaced the descendant propagator, and its log records 12-05 → 12-06. |
| `../results/repair/README.md` | **Ladder results**: K246 (the largest non-Paley (8,8)-good colouring found), the core-plus-extras structure, the ∞ lift, the dead basin, tools, and how to verify a zero |
| `2026-12-07-literature-update.md` | **The latest literature check (12-07):** a December deep-research report checked against these docs. The 1518 attribution, new 2026 items, a proof that no nontrivial regular two-graph exists on 141–143 points, distance colourings as a new lead, and SAT methods (dynamic symmetry handling, cube re-splitting) |
| `2026-12-07-outreach-options.md` | Possible future emails, none sent: Kuznetsov, Radziszowski, Exoo–Tatarevic. To whom, what we would ask, and what we hope to learn |
| `../results/research-2026-11-28/00-synthesis.md` (+ 01–07) | the 11-28 literature and technique scan (Cremer, AlphaEvolve, exact LNS, doubling); private notes, partly superseded by the 12-07 update |
| `2026-10-26-prescribed-automorphism-screen.md` + the hunt READMEs below | the exact screens ("island hunting"), all null so far |
| `2026-10-19-literature-scan.md` | the October literature scan and its leads |

**Verify any zero** with three counters that share no code before saying anything: repair's recount, the worker
crate's `clique_census`, and `scripts/repair_seed.py --check` (commands in the repair README).
- **Seed file format:** a line `n`, then one line of the upper-triangular bits in row-major order, `1` = red.

## Closed programs (their results stand; do not repeat them)

| when | docs | outcome |
|---|---|---|
| Jun 25–27 | `2026-06-25-windowed-maxsat-{design,plan,phase2-design,phase2-plan}.md`, `2026-06-27-windowed-maxsat-phase3-{plan,throughf-design}.md` | Windowed complete-MaxSAT move finder. Windows are locked at the floors of graphs 8644 and 15491. These floors are certified only for the windows sampled (\|F\| ≤ 128), so they are not exhaustive. |
| Sep 9 – Oct 3 | `2026-09-09-*` (boundary repair: baseline replay, backend trials, clause sharing, durable campaign plan, progress, history, operations), `2026-09-10-*`, `2026-09-11-*` (six-hour assessment, joint-objective spike), `2026-09-13-*` (closeout, row-window and mixed core-row pilots, cleanup-zombie diagnosis), `2026-09-19/20/23-*` (week-long window campaign, recovery, 12 lanes), `2026-09-26-*` (core departure, targeted repair), `2026-09-27-core-distance-*` | Offline SAT/MaxSAT around the 25,439 count. About 180k window solves, **all null**. Wound down 10-03. |
| Oct 3–11 | `2026-10-03-paley-extension-sat-pilot.md`, `2026-10-08-symmetric-extension-sat.md`, `2026-10-08-two-vertex-extension-sat.md`, `2026-10-10-completion-uniqueness.md`, `2026-10-11-paley-neighbourhood.md` | **Paley(281) cannot be extended to a 282 witness.**<br>• P137 has no extension; brute force cannot reach P281.<br>• No symmetric "P281 − v + 2" colouring exists.<br>• QR is the unique multiplier-invariant completion of P281 − 0.<br>• Any other K8-free K281 differs from P281 in ≥ 19 edges. |
| Oct 13–14 | `2026-10-13-cayley-lazy-sat.md`, `2026-10-13-cayley-screen.md`, `2026-10-13-delete-extend-ladder.md`, `2026-10-14-week-summary.md` | Naive lazy SAT fails at k = 8. **No Cayley colouring of any group of order 282–300** (≤ 26 parts). Rung 2 of delete-and-extend at P281 is closed. |
| Oct 26 – Nov 18 | `2026-10-26-prescribed-automorphism-screen.md` | Intransitive prescribed automorphisms (Z141×2, Z47×6, Z94×3, Z71×4, sub-families): **0 zeros**, except Paley(281) at order 281 as a control. |
| Oct 30 | `2026-10-30-symmetric-row-record.md` | **Record count 24,927**: Paley(281) plus a row invariant under the order-7 multipliers. A 2-day fleet run from it found nothing lower. |
| Nov 11 | `2026-11-11-thirty-day-plan.md` | **Plan v2, superseded by v3 on 11-29.** Its progress log records 11-11 → 11-21. |
| Nov 29 – Dec 5 | `2026-11-29-plan-v3.md` | **Plan v3, superseded by v4 on 12-05.** K246 by the ∞ lift; symmetric extras (K221, K234); doubled families at 282 (mostly closed); the dead basin and `--guard`; the capacity analysis that ended the ladder as a route to 282. Its progress log records 11-29 → 12-05. |

## Results directories (`../results/`)

| dir | outcome |
|---|---|
| `repair/` | **The ladder program**: README (current), `HISTORY-2026-11.md` (the full notebook), `orchestration/` (supervisor and schedulers), `gspace/` (doubling, the ∞ lift) |
| `research-2026-11-28/` | reports 01–07 and the synthesis |
| `field-screen/` | Cyclotomic colourings of GF(q), 283–512. 48 of 54 complete in October; of the 6 timeouts (3 distinct partitions), GF(7³) is CERTIFIED empty and GF(17²), GF(19²) stay OPEN with every symmetric sub-family certified (`open6/README.md`) |
| `twograph/` | Plan v4 Track N: doubled (two-graph) families checked one descendant per orbit. `tgcheck.c` is validated against clique_census up to 282 vertices; the 2^24-member Kronecker sub-family of d141 is empty, every double above 3.5M mono K8 (12-05) |
| `quick-checks/` | Minutes-long tests that settled whether an idea deserved a track (12-05: Cayley sum graphs, mono-K7 counts; both null) |
| `coset-families/` | Coset actions on 282–300 points. Of 4,304 families with ≤ 100 parts, 2,841 are complete and CERTIFIED and 1,463 timed out; **0 zeros**. The g288 sub-families (g288big) are at 3,760 of 4,081 batches on 12-05: 745,095 families certified, 6,905 timeouts, 0 zeros. |
| `cube-bulk/`, `cube-hunt/`, `cube-pilot/` | Cube-and-conquer on the timeouts: 148 families, 145 certified by cases, **3 OPEN** (e.g. `c288_34_198_m99_s1_m89`), 0 zeros. Refinement is running. |
| `perm-screen/` | Prescribed-automorphism sub-families (wave 3 running, 2 hunt lanes). The two disk-full certificate rejections of 11-29 were recertified. |
| `primitive-families/`, `almost-simple-families/` | Non-affine primitive groups on 282–400 points, and almost simple imprimitive actions: **none avoids a mono K8** (certified) |
| `cayley-families/*`, `cayley-301-400/` | Cayley sub-families and orders 301–400: 50,529 families complete and CERTIFIED, **0 zeros** |
| `automorphism-theorem/` | From Ramsey upper bounds alone, no K8-free K282 has an automorphism of prime order 97 or 149–241 |
| `recall-circulants/`, `../cyclic-ladder/`, `ladder-hints/`, `plan-probes-20261111/` | Benchmarks of the screen's blind spot. The circulant finders stop at 170–186 (the truth goes to 206); the cyclic ladder reaches 197; hints are null. |
| `symmetric-row-min/`, `two-vertex-min/`, `offline-descent/` | The work behind the 24,927 record |
| `mseed/` | July multi-seed basin program: 7 basins, floors 25,840–26,821 |
| `k7free/RUNBOOK.md`, `boundary_split/`, `window-week-*`, `mixed-core-row-pilot-sep13/`, `cleanup-zombie-fix-sep13/` | August–September runbooks and artifacts of the closed programs above |

## Tools with their own READMEs

- `../perm-sat-up/`: the hunt solver (CaDiCaL plus an external propagator, lazy K8 clauses).
- `../tools/drat-trim/`: the LRAT certificate checker.
- `../tools/CnC/`: cube-and-conquer.
- `../cyclic-ladder/`: the circulant ladder.
- `../tools/gap-4.16.1/` is vendored GAP; its docs are not ours.
