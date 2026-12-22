# Windowed MaxSAT — Phase 3: Through-F Enumeration Speedup — Design Spec

> **Finished** · 2026-06-27 · [June 2026: exact search in small windows](README.md) · [Home](../../README.md)
>
> **In short:** Design to enumerate only cliques through window edges and recount fully only candidate hits, cutting per-window time from about 5 s to 10-50 ms.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

**Date:** 2026-06-27 · **Status:** Approved (design), pending build · **Builds on:** the shipped `wmaxsat_pilot.rs` engine (Phases 1–2).

---

## 1. Motivation

Each window the tool solves currently pays a cost that is **independent of the window size and ~99.6% wasted**: to build the clauses, `enumerate_clauses` calls `get_all_cliques`, which materializes **all ~5,979,680 mono-7-cliques** of Paley(281) and then filters to the **~25,000** that actually touch the window's edges. The before/after `count_mono_k` recounts add ~2 more full censuses. That full-census cost pins each window at **~4–5 s** regardless of |F|.

**The fix has two halves:**
1. **Enumerate *through F* directly** — only the cliques that pass through the window's edges, never touching the other ~5.98M. ~200–240× less enumeration.
2. **Screen, then confirm** — compute the per-window mono-7 delta from the clause set (no full census), and run the authoritative `count_mono_k` recount **only when a window screens as a candidate hit**.

Net: per-window cost drops from ~5 s to **~10–50 ms (~100–400×)**, letting future hunts cover *millions* of windows and much larger |F| in the same wall-clock. It does **not** change the odds of a hit at a given window size — it lets us search vastly more of the space per compute-hour.

## 2. Through-F enumeration (must be clause-identical to the current path)

For a color `c`, the current path enumerates *all* mono-`c` k-cliques of the optimistic graph `G_c^opt` (free edges forced to `c`) and keeps those touching F. The through-F path produces the **same set** directly:

> A mono-`c` k-clique containing free edge `(a,b)` = `{a,b} ∪ Q`, where `Q` is a `(k−2)`-clique in the **common `c`-neighborhood** `N_c(a) ∩ N_c(b)`. For each free edge `(a,b) ∈ F` (all are color `c` in `G_c^opt`), enumerate `(k−2)`-cliques in that common neighborhood; each yields a k-clique through `(a,b)`. **Deduplicate** (a clique with several free edges is found once per free edge), then map each unique clique `S` to a `Clause{ vars: clique_free_vars(S), color_red: c, hard }` — exactly as today.

**Completeness/identity argument:** any clique touching F contains a free edge `(a,b) ∈ F`; its other `k−2` vertices are pairwise `c`-adjacent and `c`-adjacent to both `a,b`, hence form a `(k−2)`-clique in `N_c(a) ∩ N_c(b)` — so it is found via `(a,b)`. Conversely every clique produced is a genuine mono-`c` k-clique touching F. The two color passes (red on `G_red^opt`, blue on `G_blue^opt`/complement) and the all-edges-free double-emit case behave exactly as the current code. Done as a **drop-in** `enumerate_clauses_through_f` with the same signature/output as `enumerate_clauses`.

## 3. Screen, then confirm (preserves the no-false-positive guarantee)

The full `count_mono_k` recount is the source of truth that makes a saved hit impossible to fake (opus-certified). Phase 3 keeps it — only moves it off the hot path:

- **Once per sweep:** `base_soft = count_mono_k(base, k_soft)` (the base mono-7 count; constant for all windows). Base is mono-8-free → `mono_hard` at base = 0.
- **Per window (fast):** through-F clauses → z3 → compute, from the clause set, the **soft-violation delta** `Δ = soft_violations(model) − soft_violations(base_assignment)` and `hard_violations(model)`. The screened result is `mono_soft_after = base_soft + Δ`, `mono_hard_after = hard_violations(model)` (expected 0).
- **Only if it screens as a candidate** (`Δ < 0 && hard_violations(model) == 0`): splice and run the **full `count_mono_k`** recount for `k_hard` and `k_soft` to *confirm* `mono8_after == 0 && mono7_after < base_soft` before saving.

So the common case (locked window — the overwhelming majority) never runs a full census; a real hit is still certified by the exact recount. The guarantee is unchanged.

## 4. Validation — the slow path is the oracle

Phase 3 is uniquely safe to validate because the current correct-but-slow code is a perfect reference:

1. **Differential clause test (keystone):** on sample graphs/windows, `enumerate_clauses_through_f(...)` must produce a clause set **identical** (as a set of `(sorted vars, color_red)`) to `enumerate_clauses(...)`. Include Paley(17) and small random graphs at several k and window shapes (single-edge, shared-vertex, disjoint, all-free).
2. **Differential solve test:** `solve_base_window_fast` must return the same `(mono_hard_after, mono_soft delta)` as the slow `solve_base_window` on sample windows — on both locked windows (screen path) and any improving window (confirm path).
3. **Anchors still pass:** the existing `anchor` and `base-anchor` (which use the slow path) are untouched; add a fast-path `base-anchor` check too.
4. **Seeded collector unit test:** the new restricted clique collector matches a brute-force/`get_all_cliques` count on small graphs.

Keep the slow `enumerate_clauses` / `solve_base_window` in the binary as the oracle and for the anchors.

## 5. Components (added to `wmaxsat_pilot.rs`)

- `collect_cliques_in_subset(adjacency, candidates: BitMatrix, size) -> Vec<Vec<usize>>` — restricted Bron–Kerbosch collecting `size`-cliques among a candidate vertex set.
- `enumerate_clauses_through_f(base_bits, n, vm, k) -> Vec<Clause>` — drop-in for `enumerate_clauses` via §2.
- `soft_violations(clauses, assignment)` / clause-violation counting under an assignment (for the screen delta).
- `solve_base_window_fast(base_bits, n, k_hard, k_soft, vm, base_soft) -> (String, i32, i32, i32)` — §3 screen-then-confirm; identical return contract to `solve_base_window`.
- `run_base_sweep` rewired to precompute `base_soft` once and call `solve_base_window_fast`.

## 6. Out of scope / future

- Rewiring the Phase-1 `sweep` (mono-8 minimization on 8644) to the fast path — same `enumerate_clauses_through_f` applies; do after the Phase-2 base-sweep is fast (Phase-2 is the active hunt).
- A `THROUGH_F=0` env toggle to fall back to the slow path is optional (the differential tests already gate correctness).

## 7. Milestones

1. Seeded clique collector green (unit-tested vs brute force).
2. `enumerate_clauses_through_f` ≡ `enumerate_clauses` (differential clause test) — the keystone.
3. `solve_base_window_fast` ≡ `solve_base_window` (differential solve test) + `run_base_sweep` rewired; base-sweep on Paley(281) confirms `mono-8=0, base mono-7=5,979,680` and runs **≫ faster per window** (target ~10–50 ms vs ~5 s), same locked/hit verdicts.
