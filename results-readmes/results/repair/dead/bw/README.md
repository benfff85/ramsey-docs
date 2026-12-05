# Breakout weights in repair.rs (plan v3 B2), 2026-12-04

**Why now.** The earlier "no transfer" verdict (`../../wfin/README.md`) was measured on states that were dead (the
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
