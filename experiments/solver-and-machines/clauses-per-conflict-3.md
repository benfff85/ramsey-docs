# perm_sat_multi A/B 3: K = 4 against K = 8 and K = 16

> **Finished** · 2026-10-30 · [The solver and the machines](README.md) · [Home](../../README.md)
>
> **In short:** K=4 against K=8 and K=16 on 30 m=85 families. K=8 ran 0.89x and K=16 0.78x of K=4's speed where both finished; K=16 lost one family. K=4 stays.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

30 families from `t300b/b0013` (all m = 85), drawn with `random.Random(3).shuffle`, in `fams/`. Each ran at K = 4, 8
and 16, 300 s, no certificates, 4 jobs on the M1 (`sh run.sh 4 300 "4 8 16"`). Results in `m1/`, summary from
`python3 analyse.py` (K = 4 is the baseline).

Result (2026-10-30 21:10Z): 6, 6 and 5 complete; K = 8 0.89× and K = 16 0.78× of K = 4's speed when both
complete; K = 16 lost c288_24_138. Clause counts at 300 s grow with K. K = 4 stays.
