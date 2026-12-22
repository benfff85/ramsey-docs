# K = 4 tail probe

> **Finished** · 2026-10-31 · [The solver and the machines](README.md) · [Home](../../README.md)
>
> **In short:** K=4 probe on 40 families that timed out at K=1: 8 of 40 (20%) completed, all by 292 s, none after. This sets a 300 s limit for the K=4 pass over 13,536 families.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

40 random families from the 13,536 that timed out at 60 s (K = 1) in `t60c/` (m 95–100), drawn with
`random.Random(5).shuffle` from `collect_timeouts.py --src t60c`. Each runs once through `perm_sat_multi` at K = 4
for 900 s, without certificates (`run.sh 4 900 "4"`, on the M1 after `multi-ab4/`). The completion times give the
fraction converted by 300, 600 and 900 s, which sets the time limit of the K = 4 pass over those 13,536.

## Result (2026-10-31 01:37Z, M1, 4 jobs)

**8 of 40 complete (20%), all by 292 s; none of the other 32 finished by 900 s. 0 zeros.**

| limit | 60 s | 120 s | 300 s | 600 s | 900 s |
|---|---|---|---|---|---|
| complete | 3 | 3 | 8 | 8 | 8 |

- Completion times: 3, 20, 38, 158, 170, 171, 200 and 292 s.
- All 40 had timed out at 60 s with K = 1, on the M4, whose cores are faster. K = 4 finished 3 of them inside 60 s
  even on the M1.
- Going from 300 to 900 s tripled the time spent on the 32 survivors and converted none of them. So **300 s is the
  limit for the K = 4 pass.**
- At 300 s the probe averaged 266 core-seconds per family. Over 13,536 families that is about 1,000 core-h for
  roughly 2,700 certificates (2.7 per core-hour on the M1's clock). The 95% interval for 8/40 is 9–36%.

The pass is queued as `../t300c/`: 55 batches of 250, sorted by m. On the M4 it chains behind t300b at K = 4.
