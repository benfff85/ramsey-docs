# Lex rerun of the open rerun900 coset families (plan v4, 2026-12-06)

> **Finished** · 2026-12-06 · [Symmetry screens (October to December 2026)](README.md) · [Home](../../README.md)
>
> **In short:** Lex-symmetry rerun of 1,249 open coset timeouts at 47-100 parts, 120 s each: 288 certified, 961 timeouts, 0 zeros. The 60 timeouts at 282-286 moved to long282.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

- `../rerun900/` held the 1,463 coset-family timeouts (42 at 300 s, 1,421 at 60 s), in 59 batches of 25.
  - 17 batches ran at 900 s plain: about 4 core-h each, with 211 timeouts again.
  - The other 42 were held at 0 lanes in `results/hunt-queue.txt`.
- `build.py` takes the 42 unrun batches whole, plus the 211 timeouts. That makes **1,249 families of 47–100 parts at
  282–300**, in 13 batches of 100 sorted by parts.
  - By order: 25 at 282, 2 at 283, 4 at 284, 18 at 285, 12 at 286, 4 at 287, 7 at 289, 23 at 290, 10 at 291,
    18 at 292, 1 at 293, 148 at 294, 3 at 295, 85 at 296, 39 at 297, 2 at 298, 5 at 299, 843 at 300.
  - Each line is `name n | gens | syms`.
- The run: the first entry of `results/hunt-queue-lex.txt` (tag `r900lex`). It uses fill-lanes8.sh's lanes:
  `perm_sat_up-20261206N`, `PERM_UP_LEX=1`, `PERM_UP_LEX_MAX=256`, 120 s, certificates.
- Why lex: on 12-06 it found Paley(281) in a 70-part circulant family in 190 s. Plain found nothing in 3,600 s
  ([`results/circ-exact/README.md`](circulants-near-282.md)).
- **Chunks:** every `bNNNN.jsonl.chunks` is a link onto the NVMe (`ramsey-scratch.noindex/r900lex/`).

**Result (lanes 601–606, 12-06 18:48–23:01Z, 35.6 core-h): 1,249 families, 288 complete and CERTIFIED, 961 timeouts
at 120 s, 0 zeros.** No batch log has an error line (REJECTED, UNCERTIFIED, FAILED, INCOMPLETE, MISSING, Traceback).
- By parts (complete / run): 40s 9/12, 50s 5/16, 60s 5/33, 70s 92/384, 80s 52/290, 90s 125/485, 100 0/29.
- Closures took a median of 37 s, a 90th percentile of 98 s and at most 119 s.
- By order (complete / run): 282 0/25, 283 0/2, 284 0/4, 285 1/18, 286 0/12, 287 1/4, 289 2/7, 290 1/23, 291 5/10,
  292 2/18, 293 0/1, 294 10/148, 295 0/3, 296 37/85, 297 1/39, 298 0/2, 299 2/5, 300 226/843.
- **The 60 timeouts at 282–286 went to [`../../long282/`](../wave-3/long-runs.md)** (`add.py`, 23:16Z): 36 new families. The other 24 were dropped as
  duplicates: each has the same edge partition as a family already queued there or already run by the circulant
  passes. They run there at 2 h each
  (`run2.sh 3 queue2.txt`, from 23:18Z).
- The lanes then moved to the g288big lex rerun (lanes 607–612 from 22:09Z).
