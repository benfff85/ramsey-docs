# perm_sat_multi A/B 2: K = 1 against K = 4 on the target population

> **Finished** · 2026-10-30 · [The solver and the machines](README.md) · [Home](../../README.md)
>
> **In short:** K=1 vs K=4 on 30 m=83 timeouts: K=4 completed 11 to 6, median 7.7x faster where both finished. Five K=4 certificates, all zero-free, included one K=1 cannot finish.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

30 families from `t300b/b0006` (all m = 83, 60 s timeouts awaiting the 300 s pass), drawn with
`random.Random(2).shuffle`, in `fams/`. Each ran at K = 1 and K = 4, 300 s, no certificates, 4 jobs on the M1
(`sh run.sh 4 300 "1 4"`). Results in `m1/`, summary from `python3 analyse.py`.

Result (2026-10-30 19:20Z): K = 1 completed 6 of 30, K = 4 completed 11 (5 only at K = 4, none only at K = 1), and
K = 4 was faster on all 6 that both completed (1.9–209×, median 7.7×).

`certtest/`: 5 of those families (`list.txt`) through `results/perm-screen/run-sat.sh` at K = 4 with certificates
(`PERM_SAT_BIN=target/release/perm_sat_multi PERM_SAT_MULTI=4`, 2 jobs, 300 s). All 5 CERTIFIED with 0 zeros,
including c288_639_245, which K = 1 cannot finish in 300 s. On this, t300b switched to K = 4 (see the doc's
"t300b switched to K = 4").
