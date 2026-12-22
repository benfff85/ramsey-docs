# June 2026: exact search in small windows

> **Finished** · 2026-06-25 to 2026-07-18 · [Home](../../README.md)
>
> **In short:** About 1.1 million windows of up to 128 edges solved exactly around two colourings. No window held an improvement.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

**The question.** Every local search had stalled at 25,840 one-colour K8. Was that a real floor, or were the searches missing
moves? A complete solver can answer that for a small *window*: choose some lines, let only those change, and find the
provably best colouring of them.

**The answer: no window held an improvement.** The tool solved each window to a proven optimum with the MaxSAT solver Z3, and
any improvement would have been confirmed by two full recounts.

| Colouring | Aim | Lines per window | Windows solved | Improved |
|---|---|---|---:|---:|
| Graph 8644 (25,840 one-colour K8) | Fewer one-colour K8 | 32, 48 | about 102,000 | 0 |
| Paley(281) | Fewer one-colour K7, still no K8 | 8 to 64 | about 325,000 | 0 |
| Paley(281), faster version | The same | 32, 64, 128 | 672,139 | 0 |
| Graph 15491 (25,881) | Fewer one-colour K8 | 48 | 5,920 | 0 |

**What it does and does not show.** Each solved window is proven for exactly those lines. The windows are a random sample, so
this is strong evidence, not a proof, that no small change helps. Most sampled lines lay inside the Paley core, and a later
result says that no K8-free colouring on 282 vertices contains even that core minus a vertex ([how we know](../../experiments/paley-281/README.md)).

**What it led to.** Exact methods on *structured* families instead of windows, which is the work since October.

## Pages

| Page | Dates | In short |
|---|---|---|
| [Windowed MaxSAT: design](2026-06-25-design.md) | 2026-06-25 | Design for an exact windowed MaxSAT move-finder that re-optimises small sets of free edges on graph 8644 (25,840 floor), proving the best move per window or certifying a lock. |
| [Phase 2: a better 281-vertex base](2026-06-25-phase-2-design.md) | 2026-06-25 | Phase 2 design: keep mono-8 at zero as a hard constraint and minimise mono-7 with z3 over small windows on Paley(281), seeking a base below 5,979,680 mono-7s. |
| [Phase 3: a 100× faster window](2026-06-27-phase-3-design.md) | 2026-06-27 | Design to enumerate only cliques through window edges and recount fully only candidate hits, cutting per-window time from about 5 s to 10-50 ms. |
