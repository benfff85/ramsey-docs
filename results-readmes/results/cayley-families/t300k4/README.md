# t300k4: K = 4, 300 s over the K = 1 300 s timeouts (2026-11-07)

1,809 families that timed out at 300 s with plain perm_sat (K = 1):
- 590 from `../t300b/` b0000–b0002, the three batches run before t300b switched to K = 4
  (`collect_timeouts.py --src t300b part1.txt t300b/b000{0,1,2}.jsonl`);
- 1,219 from `../t300/` b0000–b0011, the m ≤ 80 residue (`collect_timeouts.py --src t300 part2.txt t300/b00*.jsonl`).

`all.txt` = part1 then part2 (no duplicate names), split into `b0000`–`b0007`, 250 each (b0007 has 59). The md5 of the
concatenated batches equals `all.txt`'s.

Expected yield: A/B 2 (`../multi-ab2/`) converted 5 of 24 fresh K = 1 300 s timeouts at K = 4 (part 1's kind); A/B 1
(`../multi-ab/`) converted 0 of 10 residue timeouts (part 2's kind).

Runs:
- M4: `run-batches-guarded.sh` (9 GB free-disk guard; the data volume had 13 GB free), 12 jobs
  (`run-t300k4-m4a.log`) and 2 jobs (`run-t300k4-m4b.log`), `PERM_SAT_BIN=target/release/perm_sat_multi` (md5
  e206c6eb…) `PERM_SAT_MULTI=4`, reaper `reap-t300k4-m4.log`. Watcher `.tmp/watchers/wait-m4-t300k4.sh` stops these
  runners if the volume drops below 5 GB free.
- M1: b0006 and b0007, pre-claimed here (`claims/HANDED-TO-M1-20261107.txt`), copied with matching md5s; they run
  through `chain-guarded.sh` once its t300c runner c finishes (5 jobs, `run-t300k4-m1.log`, reaper `reap-t300k4-m1.log`).
