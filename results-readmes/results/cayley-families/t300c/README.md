# t300c: K = 4, 300 s over the 13,536 m ≥ 95 timeouts

All 13,536 families that timed out at 60 s (K = 1) in `../t60c/`, including the M1's share in `../t60c/m1/`.
- Gathered with `collect_timeouts.py --src t60c OUT t60c/bNNNN.jsonl t60c/m1/bNNNN.jsonl`.
- Sorted by m: m 95: 2,803; 96: 1,855; 97: 2,702; 98: 1,358; 99: 3,149; 100: 1,669.
- Split into `b0000`–`b0054`, 250 each (b0054 has 36).
- The md5 of the sorted union equals that of a fresh `collect_timeouts.py` run.

The time limit, 300 s, comes from `../k4-tail-probe/`: 8 of 40 complete by 292 s, none of the rest by 900 s.

Runs on the M4 through `chain-seq.sh`, after the t300b K = 4 runners finish:
- 14 jobs after `run-t300b-m4a-k4.log` and 2 jobs after `run-t300b-m4b-k4.log`;
- both with `PERM_SAT_BIN=target/release/perm_sat_multi PERM_SAT_MULTI=4 CLAIM_DIR=results/cayley-families/t300c/claims`;
- logs in `run-t300c-m4a.log` and `run-t300c-m4b.log`;
- `reap-timeout-certs.py t300c …` (log `reap-t300c-m4.log`) deletes zero-free timeout certificates as they appear.

There is no M1 share, because its disk is held by a staged macOS update. If it frees, pre-claim batches
for it here (`mkdir t300c/claims/bNNNN`) and copy them over.
