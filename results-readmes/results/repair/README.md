# Repair ladders for R(8,8): status, method, tools

Track 4 of the plan grows K8-free 2-colourings of K_n by adding a vertex and repairing. It started from c202, a
(7,7)-good circulant on 202 vertices. A K8-free K282 would prove R(8,8) ≥ 283; Paley(281) (1972) is the standing
bound, R(8,8) ≥ 282.
- **What a ladder zero is.** None is a record. They are the largest known non-Paley (8,8)-good colourings; per
  research report 07, K243 already beat the largest in print.
- **The full dated notebook** for 11-21 → 11-29 is `HISTORY-2026-11.md`, unchanged: every run, number and null,
  with the section names other notes cite.
- [Active 30-day plan](../../../docs/2026-12-07-plan-v5.md) · [Research archive](../../../docs/README.md)

## Status on December 16, 2026

- **Best: K246**, `ladder-seeds/n246.txt` (md5 84dfa9f3…), found 2026-11-29 22:39Z with 0 mono K8 by four counters.
  - It is the c204 core (exact) plus 42 extras: Mathon's R(7,7)-record colouring with 42 vertices added.
  - Also **two K245s**: `n245.txt` (md5 39fd5563…) and `n245-b.txt` (md5 904ccc57…).
- **Frontier** (recounted 12-05 by clique_census):
  - rung 245: **9** conflicts, viable (`dead/frontier/v245-9.txt`, md5 7bfec6c0);
  - rung 247: **14** conflicts (`dead/frontier/k247-lift-best.txt`, md5 0a1ee768), the 9-state lifted by ∞ and
    polished 44 → 22 → 14. The chain was flat for its last 11 rounds.
- **Why the ladder is now a record chase, not a route to 282:**
  - **The dead basin (11-30):** every rung-245 state below ~100 held a rigid blue K8, so weeks of finishing went
    into traps. `--guard-file` and `--avoid` fixed it (`dead/README.md`).
  - **Capacity (11-30):** every K8 holds ≥ 2 extras, and each kind of extra is capped, at about 35–40 in all against
    the 78 needed for 282 (`../../docs/journal/03-insights.md` §4).
- **December 16 review.** Four M4 slots run guarded searches. A2, B1 and K1 work at 245 on the
  n244 lineage, and J1 works at 247 on n246. The M1 runs three ladder slots alongside five
  exact-search lanes. Neither machine has recorded a new result meeting the December 20 test
  in the ladder logs reviewed since December 7.
- **December 17 worker trial.** The [24-hour M4 comparison](../cpu-solver-20261217/load/README.md)
  lets A2 and K1 finish their current ladders, then holds those slots empty. B1 continues
  on n244 and J1 on n246. The trial keeps the M1 allocation unchanged.
- **December 20 decision.** Check for a new viable state with at most eight conflicts at 245
  or twelve at 247. If neither threshold is met, the plan moves two M4 slots to the exact
  search at 282. The ladder remains a separate search for a larger non-Paley colouring.

## What the ladder colourings are: a core plus extras

- **Every K240–K245 contains an exact copy of c202 = Mathon's double of Paley(101)**, (7,7)-good, as an induced
  sub-colouring. It has 101 anti-twin pairs, under scrambled labels. `gspace/proj244/project.py` finds it.
  - The ladder never changed it. **Every rung since 202 added an "extra" vertex.** A K245 is the core plus 41 extras.
- **Mathon's ∞ pair turns c202 into c204**, the R(7,7) ≥ 205 record colouring (0 mono K7). **∞0 and ∞1 are the only
  two rows over c202 with no mono K7** (`gspace/inf/freerows.py`, exhaustive).
- **This is why late rungs are slow.** A twin copy of a core vertex carries ~69k–72k mono K7s with the core, while ∞
  carries none.

## The pipeline, in order

1. **Ladder** (`../../scripts/repair_ladder.py`, slots kept busy by `orchestration/slots.py`):
   - add a copy of a random vertex, joined in the cheaper colour, and repair for 900–1800 s;
   - chain polishes from each new low (`--polish-tries 60 --polish-patience 6 --polish-drift 100000`);
   - finish with an exact sweep of small states (`--sweep-max 6`).
2. **End-game: deep descent with risk chains, drift and hops**:
   `risk-ab/repair-risk6 STATE 8 8 --risk-descend 14400 --risk-retries 1 --risk-hops 40 --risk-hop-max 10 --risk-tabu 4 --risk-deep 200 --risk-targets 6 --risk-scan 600 --risk-drift 30 --risk-flips 4 --risk-extra 4 --risk-first 100000 --risk-budget 50000 --seed S --out F`.
   `orchestration/deepfin.py` runs it automatically on ladder lows at or under a threshold. It won K244 (2 → 1 → 0).
3. **The ∞ lift**, for any K_n whose c202 core is exact: `gspace/inf/infins.py KN PREFIX`.
   - It pairs the core, solves ∞'s row (SAT, ~1 s), then builds the weighted CNF for ∞'s 85 edges to the extras and
     solves it by ILP (HiGHS, seconds).
   - Output: an optimal K_{n+2} state, and the best K_{n+1} with one extra deleted.
   - `make246.py` writes the state, and deep descent (step 2) finishes it.
   - Results: n244 − 207 + ∞ went 25 → 0 in 792 s; n243-d + ∞ went 20 → 0 in 652 s.
   - The lift is a **one-time +2 per c202-core lineage**: a lifted zero has the c204 core and cannot be lifted again.
4. **Unlift, ladder, relift** (since 23:44Z on 11-29), toward K247:
   - remove the ∞ pair from a lifted zero (n246 → `ladder-seeds/n244-u.txt`);
   - ladder that K244 to 245;
   - lift every low state again by ILP.
   `orchestration/liftfin.py` does the lift and descent for every rung-245 ladder low automatically.
5. **Verify any zero** with three counters that share no code, before saying anything:
   - `../../bin/repair-20261126bits F 8 8 --iters 1 --secs 0.1 --log-secs 1e9 --out X` (start event red 0, blue 0);
   - `../../target/release/clique_census F.bits n 8 8` (with `F.bits = tail -n +2 F | tr -d '\n'`);
   - `python3 ../../scripts/repair_seed.py --check F 8 8`;
   - optionally `gspace/inf/lk F 8 -c`.
   Then copy it to `ladder-seeds/` on both machines and check the md5s.

## Lineage of zeros (all in `ladder-seeds/`, both machines)

| K | found (UTC) | file, md5 | how |
|---|---|---|---|
| 229 | 11-21 ~03:50 | `ladder/from-c202_2-pick8/n229.txt` | copies + repair from c202_2, about 5 min |
| 233 | 11-21 | `ladder/L4-c202_1-prep/n233.txt` | a copy at 26,148 conflicts repaired in 11.6 s (preparation) |
| 235 | 11-21 | `n235-L10` d6d39027, `n235-m1` 38209f20 | polish |
| 236 | 11-21 ~09:44 | `n236` 7c1c4d6e | a 1-state re-polished with a fresh seed |
| 237 | 11-21 ~10:50 | `n237` 23c929ed | end-game chain |
| 238 | 11-21 ~13:46 | `n238` 81fd6404, `n238-b` 40644ed6 | exact descent; `--rebuild` (exact rows) |
| 239 | 11-21 ~14:23 | `n239` 56521897, `n239-b` ebda992c | ladder from the rebuilt K238 |
| 240 | 11-21 ~20:07 | `n240` 81b98494, `n240-b` 3951943f | end-game ladder |
| 241 | 11-21 ~22:31 | `n241` 00eab3d3, `n241-b` 7cd4d10c | same |
| 242 | 11-22 ~04:25 | `n242` 6d69ece3, `-b` 5027d746, `-c` 750a5636 | patience-6 polish chains |
| 243 | 11-25 23:48 | `n243` a28e1ac2, then `-b` … `-n` | 2-state → delete a shared vertex → exact one-row SAT (3.2 h) |
| 244 | 11-29 01:29 | `n244` a17edacb | ladder 2-state → `--risk-hops` 2 → 1 → 0 |
| **245** | **11-29 21:17** | **`n245` 39fd5563** | **n244 − 207 + ∞ pair (ILP) → `--risk-descend` 25 → 0 in 792 s** |
| **245** | **11-29 21:27** | **`n245-b` 904ccc57** | **n243-d + ∞ pair → 20 → 0 in 652 s** |
| **246** | **11-29 22:39** | **`n246` 84dfa9f3** | **n244 + ∞ pair (37, ILP) → `--risk-descend` 37 → 0, 27 steps, 2 hops, 4,463 s** |

**Rung cost, before the lift.** Rung 242 took ~6 h, rung 243 ~3.8 days and rung 244 ~3.1 days. The median try
end rose from 21 at 234 to ~200 at 244 (HISTORY, "Difficulty by rung").

## Tools

**Binaries** (never `cargo build` into `target/` while ladders run; build with `CARGO_TARGET_DIR=target-riskchain`, then
copy to a new name):

| binary | md5 | role |
|---|---|---|
| `../../target/release/repair` = `../../bin/repair-20261126bits` | 52f1ff2f | ladder engine (the slots run this); counter 1 |
| `risk-ab/repair-risk6` (M1: `risk-desc/repair-risk6`, e4a7b951) | aa6edc32 | adds `--risk-*` deep descent, hops, tabu |
| `risk-ab/repair-soft` | ffae5fdc | adds `--softness-edges`, `--drift-repel` |
| `../../target/release/clique_census` | 47cab2b3 | counter 2 (the worker crate's counter) |
| `gspace/inf/lk` (`lk.c`) | 8d5dfe06 | lists mono k-cliques; matches clique_census on 6,705,115 K7s |

**`repair` options** (source `../../src/bin/repair.rs`, header comment):

| group | options |
|---|---|
| search | `--secs --iters --seed --m --t0 --tmax --tdiv --stall --log-secs --out` |
| moves | `--prep-every`, `--eject-every --eject-depth`, `--drift`, `--freeze F` (a mutation's pairs held F iterations), `--flip-first u,v` |
| risk chains | `--risk-every --risk-flips --risk-extra --risk-first --risk-budget` |
| deep descent | `--risk-descend --risk-deep --risk-targets --risk-scan --risk-drift --risk-retries --risk-hops --risk-hop-max --risk-tabu` |
| exact | `--descend --descend-rows --rebuild --window --window-rows --window-secs --window-sweep --window-tries --extend --extend-sat` |
| mutation | `--patch --cross --cross-pairs --region` |
| analysis | `--softness --softness-edges --drift-repel --drift-out` |

**`repair_ladder.py` options:** `--secs --tries --seed --pick --quick-tries --quick-secs --polish-max --polish-secs
--polish-tries --polish-drift --polish-patience --polish-gate --polish-deep --sweep-max --sweep-secs --rebuild
--rebuild-max --rebuild-secs --descend --endgame STATE --max-n`. Tests: `python3 ../../scripts/test_repair_ladder.py`.

**Doubling and ∞ tools:**
- `gspace/`: `double.py`, `gext.py`, `sls2.c` (WalkSAT with a sign per literal), `circ_cegar.py` (circulant A screen;
  the k = 8 calibration is too slow until it has a Rust finder).
- `gspace/proj244/project.py`: finds the doubled core.
- `gspace/inf/`: `infins.py`, `addv.py` (smart copy: copy X on a fixed set, ILP elsewhere), `sweep_addv.py`,
  `freerows.py`, `delsweep.py`, `solve_del.py`, `make246.py`, `delv.py`, `pchain.py` (polish chain).

**Orchestration** (`orchestration/`; snapshot of the session scratchpad on 2026-11-29; see its README): the slot
supervisor, the deepfin schedulers, finishers 1–4, the watchers and the rung statistics.

## Measurements and nulls worth knowing (details in HISTORY)

- **Small-k proxies.** At (5,5) the engine reaches the record, 42. At (6,6) it reaches 67 of Paley(101)'s 101.
  At (8,8), from the (7,7)-good c202, the climb added 43.
- **End-game nulls at 244.**
  - 3-state windows: 10/10 UNSAT. 1-state 128-windows: 20/20 UNSAT.
  - Finisher sprays: 160/160 and 96/96 ended where they started.
  - WalkSAT row rebuilds: best 1 violated clause. Kissat on 3-state rows: timeouts at ~12,460 s.
  - Block moves cost +1,004 to +14,665. Repel drift made 1,177 flips in ~4M tries.
  - Steering by mono-K7 count was inconclusive.
- **What the conflicts look like at 244.** A soft core cluster of 10–14 vertices holds 44% of conflict slots.
  Rigid near-twins (row distance 20–30) hold 33%.
- **∞-trick nulls:**
  - twins of ∞ (K246 minima 1,081 and 1,122);
  - smart copies of vertices of n245 (best start ≥ 400);
  - re-adding the deleted extra (289);
  - c204 (R(7,7)) and Paley(101) (R(6,6)): no one-vertex extension, UNSAT.
- **G-space (`gspace/`).** D(Paley(109)+∞) on 220 vertices is K8-free, but rigid: its best one-vertex G-row leaves
  5,225 clauses violated.

## Layout

| directory | contents |
|---|---|
| `ladder/` | slot runs: `SLOT-k/` tries, `SLOT-k.log` JSON lines |
| `ladder-seeds/` | every zero and named state, with `m1/` copies |
| `risk-ab/` | deep-descent work and states (`zero244-*`, `zero245*`, `deepfin*/`, `one/`, `desc3/`, `win3/`, `spray/`, `fin3s/`) |
| `gspace/` | doubling: `proj244/` (core projection), `inf/` (∞ lift) |
| `orchestration/` | durable copies of the supervisor and scheduler scripts |
| `controls/`, `r66/`, `prep-ab/` | engine controls, the (6,6) proxy, A/B runs |
| `endgame238/`, `polish236/`, `scratch-backup-20261128/` | historical end-games, backups |
| `slots-m4.json` | the M4 slot spec (a copy of the scratchpad one the supervisor reads); `slots-m1.json` is on the M1 |
