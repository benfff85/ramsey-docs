# perm_sat_multi A/B 4: K = 2, 3, 4 and 6

> **Finished** · 2026-10-30 · [The solver and the machines](README.md) · [Home](../../README.md)
>
> **In short:** K=2, 3, 4, 6 on 30 m=83 families to place the optimum. Certificates per core-hour were 4.51, 5.66, 5.81 and 4.48. K=4 stays.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

The 30 m = 83 families of `multi-ab2/` (same `fams/`), each at K = 2, 3, 4 and 6, 300 s, no certificates, 4 jobs on
the M1 (`sh run.sh 4 300 "2 3 4 6"`), to place the optimum around K = 4. Results go to `m1/`; `python3 analyse.py`
compares every K against K = 4. Started 2026-10-30 21:15Z.

Result (23:10Z): complete 9, 11, 11, 9 and 4.51, 5.66, 5.81, 4.48 certificates per core-hour at K = 2, 3, 4, 6.
K = 4 stays.
