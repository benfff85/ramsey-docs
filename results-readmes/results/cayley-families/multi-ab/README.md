# perm_sat_multi A/B 1

Does taking up to K cliques per colour per union (`src/bin/perm_sat_multi.rs`, `PERM_SAT_MULTI=K`) speed up
perm_sat on Cayley families? The 20 families are the relabel probe's sample (`sample.jsonl`): 10 that completed in
120–300 s at 300 s in `t300/` and 10 that timed out there. Each ran at K = 1, 4 and 16, 300 s, no certificates, 3 jobs on
the M1 (`sh run.sh 3 300 "1 4 16"`); a family's configurations run side by side. Results in `m1/`, summary from
`python3 analyse.py`.

Result (2026-10-30): K = 4 1.41× and K = 16 1.52× faster on the 10 completing families (geometric means), none of
the 10 timeouts completed at any K. Write-up: `docs/2026-10-26-prescribed-automorphism-screen.md`, "A/B 1 result".
