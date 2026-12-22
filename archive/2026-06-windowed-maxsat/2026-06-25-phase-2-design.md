# Windowed MaxSAT — Phase 2: 281-Base Hunt Toward Zero — Design Spec

> **Finished** · 2026-06-25 · [June 2026: exact search in small windows](README.md) · [Home](../../README.md)
>
> **In short:** Phase 2 design: keep mono-8 at zero as a hard constraint and minimise mono-7 with z3 over small windows on Paley(281), seeking a base below 5,979,680 mono-7s.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

**Date:** 2026-06-25 · **Status:** Approved (design), pending build · **Builds on:** [`2026-06-25-windowed-maxsat-design.md`](2026-06-25-design.md) (Phase 1, shipped) and the existing `single-flip-check/src/bin/wmaxsat_pilot.rs` engine.

---

## 1. Goal

Find a **281-vertex monochromatic-8-clique-FREE graph with fewer than Paley(281)'s 5,979,680 mono-7-cliques.** Fewer mono-7s ⇒ fewer latent mono-8s when a 282nd vertex is added ⇒ a seed that can floor *below* the current 25,840 — the actual lever toward **R(8,8) ≥ 283**. (Reaching 0 stays the open prize; this is the credible path at it.)

## 2. Approach — same engine, constraint flipped

Phase 1 minimized mono-8 with all-soft clauses. Phase 2 keeps mono-8 = 0 as a **hard** constraint and minimizes mono-7 as the **soft** objective, over a small window `F` of free edges on a mono-8-free base (Paley(281)):

- **Hard clauses** = every *potential* mono-8 through `F` (the Phase-1 k=8 enumeration, marked `hard`). These forbid the assignment from *creating* any mono-8 → the result stays mono-8-free.
- **Soft clauses** = every *potential* mono-7 through `F` (the same enumeration at k=7). Minimizing them minimizes mono-7.
- **Feasibility is guaranteed:** the base coloring of `F` already satisfies every hard clause (the base is mono-8-free), so z3 always has ≥ the base as a fallback solution.

**Why it's genuinely new:** Paley(281) was shown *circulant*-locally-optimal (0/140 distance-class toggles preserve mono-8=0). That only tested symmetric moves. Windowed MaxSAT with the hard constraint explores **non-circulant** mono-8-free moves — a space never searched. A non-circulant mono-8-free 281-graph with fewer mono-7s would be a real, novel result.

## 3. Recount-as-truth extends to the constraint

Every reported hit is validated by full recount, including the constraint:
- **A hit requires `mono8_after == 0` AND `mono7_after < mono7_before`, both from `count_mono_k` (full recount).** z3 only proposes; if a parser/solver flaw ever produced a model that violates a hard clause, the `mono8_after == 0` recount rejects it. So a hit can never silently break mono-8-freeness, and a mono-7 "reduction" is never fabricated. Same guarantee Phase 1's opus review certified, now covering the constraint too.

## 4. Tractability — Phase 2 windows are smaller

Paley(281) has ~200× more mono-7s (5.98M) than graph 8644 has mono-8s (25.8k), so the soft-clause density per edge is far higher. Therefore:
- **Start with small windows, `|F| ≈ 8`,** and scale by measuring z3 wall-time. `|F|` remains the compute knob; it just starts smaller than Phase 1's 32–48.
- **Known bottleneck:** the clause builder reuses `get_all_cliques` (enumerate *all* mono-k, then filter to those touching `F`). At k=7 on Paley that materializes ~5.98M cliques per call — correct but slow (~tens of seconds/window) and memory-heavy. Acceptable for a first validated build at small `|F|`/modest counts. **Future optimization (out of scope here):** enumerate only cliques *through* `F` directly, avoiding the full materialization — a big speedup, deferred until correctness is proven.
- **`base-sweep` uses random windows.** Paley(281) is vertex-transitive (no hot spots), so uniform random windows are as good as clique-seeded ones and avoid an extra 5.98M-clique enumeration per window for selection.

## 5. Components / modes (added to `wmaxsat_pilot.rs`)

Reuses Phase-1 `enumerate_clauses`, `to_smtlib2` (hard path already built), `solve_z3`, `apply_assignment`, `count_mono_k`, `paley_bitstring`.

- `enumerate_base_clauses(base, n, vm, k_hard, k_soft)` — hard k_hard + soft k_soft clauses.
- `solve_base_window(base, n, k_hard, k_soft, vm) -> (new_bits, mono_hard_after, mono_soft_before, mono_soft_after)` — empty-window guard; both counts via full recount.
- `brute_force_base_window(...)` — exhaustive min mono_soft over assignments with mono_hard == 0 (small `|F|` only).
- `random_window(n, win_size, seed)` — distinct random edges, deterministic.
- Modes: **`base-anchor`** (Paley(17), k_hard=4, k_soft=3: solve == brute force, and mono_hard==0), **`base-window`** (one explicit window; verifies base mono-k_hard==0 first), **`base-sweep`** (sharded, random windows, `WMAXSAT_SAVE` on a recount-verified hit).

## 6. Validation discipline

1. **`base-anchor`:** Paley(17) is mono-4-free (the R(4,4)=18 witness). Minimize mono-3 subject to mono-4=0 on a small window; assert z3's optimum == exhaustive brute force, and the result is still mono-4-free.
2. **Hard-constraint-respected test:** after `solve_base_window` on a mono-k_hard-free fixture, assert `mono_hard_after == 0` (the new graph is still constraint-feasible).
3. **Recount every hit:** `mono8_after == 0` AND `mono7_after < mono7_before`, both full recounts, before saving.
4. **Save-on-improvement:** verified hits → `results/`, ready to re-count with `clique_census` and (next phase) extend with the vertex optimizer to measure the new floor.

## 7. Phasing / out of scope

- **In scope:** the `base-*` modes, the anchor, the hard-constraint tests, a first run on Paley(281) at small `|F|`.
- **Out of scope (future):** the through-`F` enumeration speedup; chaining windows into a constrained block-coordinate descent; automatically extending any improved base with the Phase-1/`rowopt` vertex optimizer to confirm a sub-25,840 floor (do that manually on the first hit).

## 8. Milestones

1. `base-anchor` green (combined hard+soft solve validated vs brute force).
2. `base-window` on Paley(281) at `|F|=8`: confirms base mono-8=0, reports a mono-7 delta or "locked," result still mono-8-free.
3. `base-sweep` (sharded, random windows) on Paley(281): first verdict — a non-circulant mono-8-free base with fewer mono-7s, or locked.
