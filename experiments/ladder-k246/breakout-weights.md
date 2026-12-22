# Breakout weights in repair.rs (plan v3 B2), 2026-12-04

> **Finished** · 2026-12-04 to 2026-12-05 · [The repair ladder: a K8-free K246](README.md) · [Home](../../README.md)
>
> **In short:** Breakout weights gave no gain on three viable plateaus at 9, 10 and 48 conflicts across three settings; exact SAT found no zero differing only inside any 120-vertex window.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

**Why now.** The earlier "no transfer" verdict ([`../../wfin/README.md`](breakout-weights-on-ladder-states.md)) was measured on states that were dead (the
CL + x basin), with an engine about 600× slower per step (symcw). The guarded ladders now give viable plateaus:
- a 10-state (M1 I1-22);
- a 9-state (a guarded chain on it: 10 → 9 at round 5, then flat for 19 rounds);
- the 48-state.

## Design (`--breakout B`)

- **Weights.** Every clique that is a conflict at a breakout gains weight 1. Weights persist by clique identity in a
  hash map; an absent clique has weight 1.
- **`ewt[uv]`:** the summed weights of the current conflicts through uv. It is maintained in `add_conflict` and in
  `flip`'s removal, and replaces `ecnt` in every move delta (`removed_w`).
- **`heavy[uv]`:** the cliques through uv of weight above 1. `created_w(u, v, cap)` = `created` plus each heavy
  clique in the new colour whose other edges already have that colour (the flip re-creates it), at its weight above
  1. So the weighted delta is exact even for re-created heavy cliques.
- **When it fires:** a breakout runs after every B iterations without a new low (the stall counter `t`). Kicks still
  come at `t > stall`.
- **What stays plain:**
  - the best state is still judged by the plain count, and so is aspiration (weighted created ≥ created, so it
    stays safe);
  - ejection's acceptance stays on the plain colour-weighted total.
- **Output:** with breakout on, a final `{"event":"breakout","every":B,"breakouts":…,"heavy":…,"max_weight":…}` line.

## Verification

- **TDD, 2 tests:**
  - `breakout_books_match_a_recount_through_flips_and_breakouts`: ewt and the heavy lists match a recount from the
    conflict lists through random flips and breakouts, and the conflicts still match brute force.
  - `weighted_delta_is_the_change_in_the_weighted_objective`: the predicted delta equals the actual change in
    Σ w[c]·weight over current conflicts, for 300 random flips per state after heavy cliques have come and gone.
  - **44/44 in the suite.**
- **Breakout off:** all six recorded oracle runs (`../speed/runs.sh`) are byte-identical, so the default path is
  unchanged.
- **Speed with breakout off:** equal to the speed build within noise (r1 12.6 vs 12.4–12.7 s, r3 16.5 vs
  16.7–16.8 s).
- **Binary:** `risk-ab/repair-bw`, md5 92c88b0a.

## A/B (`ab.sh`)

- **Starts:** s9 (6 red + 3 blue), s10 (7 + 3), s48 (47 + 1).
- **Runs:** 1,800 s each, guarded polish (drift 100000, prep 10, eject 25), the same seed in every arm.
- **Arms:** none, B = 300, 1,000 and 3,000.

Results below.

## Results (2026-12-05)

**Breakout A/B.** s9 and s10 were flat in every arm.

| start | none | B = 300 | B = 1000 | B = 3000 |
|---|---|---|---|---|
| s9 | 9 | 9 (5,063 breakouts, top weight 626) | 9 (2,124) | 9 (554) |
| s10 | 10 | 10 (4,392) | 10 (1,777) | 10 (472) |

| s48 | **47** | 48 (4,272 breakouts; 5.5M cliques remembered, top weight 662) | 48 (1,758) | 48 (436) |

**Verdict: null on all 3 starts × 3 settings.**
- On these viable plateaus the weights grow large (to ~600) without finding a lower plain count. On s48 no breakout
  did slightly better.
- The weight memory also balloons when conflicts churn: 5.5M remembered cliques at B = 300.
- `--breakout` stays available, but it is not deployed to the ladders. The plan's B2 is tested and closed for this
  regime.

**Exact window repair on the 9-state** (`repair --window U`; `win/`). The edges inside a vertex window are free, the
rest fixed, solved by CaDiCaL with lazy clique clauses.

| window (vertices / free edges) | windows | verdict | time |
|---|---|---|---|
| 46 / 1,035 (all conflict vertices) | 3 | **unsat** | ~7 s each |
| 60 / 1,770 | 3 | **unsat** | ~9 s |
| 80 / 3,160 | 3 | **unsat** | 12–27 s |
| 120 / 7,140 | 2 | **unsat** | 24–65 s |

**No zero exists that changes only edges inside any 120-vertex window around the conflicts.** That is half the
graph. The 9-state is far from a zero: reaching one needs changes across most of the colouring, not local repair.

**Exact window repair on the K247 18-state** (`k247-18.txt`, lifted from the 9-state and polished; 18 conflicts
spanning 73 vertices):

| window (vertices / free edges) | windows | verdict | time |
|---|---|---|---|
| 73 / 2,628 | 3 | **unsat** | ~18 s |
| 90 / 4,005 | 3 | **unsat** | 19–45 s |
| 120 / 7,140 | 3 | **unsat** | 24–60 s |

**Conclusion for the ladder:** both frontier states (K245 at 9, K247 at 18) are far from a zero. No zero changes only
the edges inside any 120-vertex window, about half of all edges. Low counts here do not mean "nearly solved". Every
completion needs changes across most of the colouring.
