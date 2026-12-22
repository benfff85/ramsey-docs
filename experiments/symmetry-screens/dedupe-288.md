# Isomorphism dedupe of the 288 backlog (2026-12-07)

> **Finished** · 2026-12-07 · [Symmetry screens (October to December 2026)](README.md) · [Home](../../README.md)
>
> **In short:** Dedupe of about 42,000 backlog families ran 6.6 h on 5 workers, then was stopped with no saved output. Rebatch script never run; retry needs bounded per-group comparisons.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

**Goal.** Class the ~42,000 families of the g288big and Cayley lex reruns by isomorphism (`scripts/dedupe_batches.py`),
then rebatch the unclaimed batches to one family per class (`rebatch.py`). Two sample batches held 19% copies within
themselves.

**Attempt 1 (04:15–10:55Z): stopped without a result.**
- **The run:** 5 workers. Phase 1 (the invariants, about 33 min) finished. Phase 2 (explicit maps within each
  invariant group, largest groups first) was still running after 6 h, at 2.3 CPU-hours per worker. One worker held
  2.7 GB on a single large group.
- **Why it ran long:** inside a large invariant group, every family not isomorphic to an existing representative is
  compared with all of them. A pair the bounded search cannot decide costs the full budget (50,000 steps, then 30
  refinements), and then becomes a representative itself. So big groups of mutually undecided families cost
  quadratic time. The two-batch sample had no such group.
- **Why it was stopped:** the M4 was saturated (load 139, solvers at 0.31–0.35 of a core), and the dedupe only serves
  the backlog (Track B). Its CPU went to the 8 h tier.
- **The cost:** 6.6 h of 5 workers. Nothing was saved, since the script writes its output only at the end.

**Next time (on spare cores, weeks 3–4):**
- bound the work per group: compare each family with at most 3 representatives, and treat the rest as their own class
  (a missed merge costs only a run);
- lower the search budget;
- write results per group as they finish, so a stop keeps what was done;
- or skip the rebatch, if the backlog first passes are done by then anyway.

`rebatch.py` is written but has never run: it needs the classes file, which this attempt did not produce. Dry-run it
(`--dry`) before any real use.
