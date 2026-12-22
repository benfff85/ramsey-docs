# perm_sat_multi A/B 1

> **Finished** · 2026-10-30 · [The solver and the machines](README.md) · [Home](../../README.md)
>
> **In short:** A/B of perm_sat_multi at K=1, 4, 16 on 20 Cayley families, 300 s. K=4 ran 1.41x and K=16 1.52x faster on the 10 that completed; no timeout finished at any K.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

Does taking up to K cliques per colour per union (`src/bin/perm_sat_multi.rs`, `PERM_SAT_MULTI=K`) speed up
perm_sat on Cayley families? The 20 families are the relabel probe's sample (`sample.jsonl`): 10 that completed in
120–300 s at 300 s in `t300/` and 10 that timed out there. Each ran at K = 1, 4 and 16, 300 s, no certificates, 3 jobs on
the M1 (`sh run.sh 3 300 "1 4 16"`); a family's configurations run side by side. Results in `m1/`, summary from
`python3 analyse.py`.

Result (2026-10-30): K = 4 1.41× and K = 16 1.52× faster on the 10 completing families (geometric means), none of
the 10 timeouts completed at any K. Write-up: [`docs/2026-10-26-prescribed-automorphism-screen.md`](../symmetry-screens/2026-10-26-prescribed-automorphisms.md), "A/B 1 result".
