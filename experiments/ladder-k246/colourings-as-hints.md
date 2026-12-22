# Ladder colourings as hints for the SAT finder (2026-11-12, plan Track 2b)

> **Finished** · 2026-11-12 · [The repair ladder: a K8-free K246](README.md) · [Home](../../README.md)
>
> **In short:** Ladder colourings as SAT hints at orders 198-206 found nothing: every probe was refuted or timed out at 60-600 s. Relabellings and order-196 sources remain untried.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

The ladder (`cyclic-ladder/`) stops at order 197. The SAT finder alone stops between 170 and 180
(`results/recall-circulants/`). Here the ladder's colourings start the SAT finder at larger orders.

- `make.py LADDER.jsonl SRC_ORDER INDEX N2 OUTDIR` writes the plain circulant family on Z_N2 and a hint file: class d
  gets the colour distance d has in the source colouring.
- `perm_sat_up` (build `-20261112h`, md5 0915ac7e…; on the M1 `-m1-20261112h`, md5 75d82487…) reads it through
  `PERM_UP_HINT`. `PERM_UP_HINT_FIX=F` fixes classes 1…F and leaves the rest to the solver; without it the hint only
  sets the solver's first choice for each class. A run with fixed classes reports `complete-within-hint`, never
  `complete`.
- Sanity: an order-196 colouring, all 98 classes fixed at order 196, comes back as the zero in 0.01 s.

## Probes

| probe | sources | orders | hint | limit | result |
|---|---|---|---|---|---|
| 1 (`probe1.sh`, M4, 4 jobs) | the 43 of order 197 (run 4), identity labelling | 198–206 | low classes fixed, top 30, 50 or 70 free | 60 s | **nothing** (1,161 jobs): top 30 and top 50 free are refuted every time (774), top 70 free times out every time (387) |
| 2 (`probe2-m1.sh`, M1, 5 jobs) | the same 43 | 198, 200, 203 | phases only | 600 s | **nothing**: all 129 time out |

Not tried yet: the relabellings of each source (98 per colouring at order 197), sources of order 196.
