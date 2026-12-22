# Where the member-tree CPU goes (2026-12-10)

> **Finished** · 2026-12-10 · [Wave 3: the main search at 282–286](README.md) · [Home](../../README.md)
>
> **In short:** Five read-only scripts measuring where cube-tree CPU goes in wave 3: certification share, split waste, clause-count AUC (circular), capped-leaf CPU distribution, and checker cost. Writes nothing.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

Read-only analyses of the wave-3 cube-tree logs in `results/cube-tree/a3/`. Findings: [`docs/journal/03-insights.md`](../../journal/03-insights.md) §20.

| script | measures |
|---|---|
| `certshare.py` | certification's share of each closure's wall time (run.log end vs the tree log's solve end) |
| `splitwaste.py` | solve CPU by depth: closed leaves vs capped attempts that were split |
| `clausepred.py` | AUC of clause count for capped vs closed cubes. **Circular:** `clauses` grows with run time |
| `capcdf.py` | the closed-leaf CPU distribution by depth, against what a lower wall cap would allow |
| `checkprof.py FAM LIST N` | per-leaf check CPU: Python rebuild vs `cadical --lrat` vs `lrat-check` (re-checks N certified leaves) |

Run from anywhere with `python3 -B`; they read the logs in place and write nothing in the tree.
