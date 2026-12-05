# Research docs: index (updated 2026-11-29)

## Journal (start here, 2026-12-04)

`journal/00-README.md` is the self-contained entry point for future readers. It covers the problem, the timeline,
every approach and its outcome, the structural insights, artifacts with md5s, the tools, and the open questions.
`journal/raw-memory-2026-12-04/` is a verbatim snapshot of the assistant's working notes.

Offline R(8,8) research in `single-flip-check/`, which is not a git repo; nothing here touches the app.

- **Goal:** a K8-free 2-colouring of K282, which proves R(8,8) ≥ 283.
- **Standing bound:** Paley(281), R(8,8) ≥ 282.
- **The app's record count** at 282 is 24,927 mono K8 (graph 5578937).

## Read first

| doc | what it is |
|---|---|
| `2026-11-29-plan-v3.md` | **The plan, 2026-11-29 → 2027-01-09.** It replaces v2's last 11 days and adds 30. |
| `../results/repair/README.md` | **Current best results**: two K245s, the core-plus-extras structure, the ∞ lift, tools, and how to verify a zero |
| `../results/research-2026-11-28/00-synthesis.md` (+ 01–07) | the latest literature and technique scan (Cremer, AlphaEvolve, exact LNS, doubling) |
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

## Results directories (`../results/`)

| dir | outcome |
|---|---|
| `repair/` | **The ladder program**: README (current), `HISTORY-2026-11.md` (the full notebook), `orchestration/` (supervisor and schedulers), `gspace/` (doubling, the ∞ lift) |
| `research-2026-11-28/` | reports 01–07 and the synthesis |
| `coset-families/` | Coset actions on 282–300 points. Of 4,304 families with ≤ 100 parts, 2,841 are complete and CERTIFIED and 1,463 timed out; **0 zeros**. The g288 sub-families are running. |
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
