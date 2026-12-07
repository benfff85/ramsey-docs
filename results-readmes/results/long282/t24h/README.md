# The 24 h tier (plan v5 A2, from 2026-12-07 11:28Z)

Each 282–286 class still open after its 8 h run gets one lex run at 86,400 s, from scratch.
- **Why from scratch:** a warm start from the 8 h certificate saved about 4% in the test (`../../preload-test/`), within
  noise.
- **The scripts** are copies of `../t8h/` with the cap raised: `job.sh NAME FAMFILE` and `run.sh LANES LIST`. Results go
  to `out/` and certificates to the NVMe (`long282-t24h/`).
- **The same rules as the 8 h tier:**
  - a closure is certified at once;
  - a zero is decoded, recounted by four counters, logged as ZERO, and stops the runner;
  - lists must not share a family.

| list | lanes | start | families |
|---|---|---|---|
| list1 | 6 (M4) | 11:28Z | z282_h4_p95, c285_1_3_m79, z286_h4_p83, z285_h4_p86, g285_s2_2_1_m86, c285_1_22_m95 |

**The CPU share:** the M4 runs about 37 jobs on 16 cores, so each run gets about 0.4 of a core, roughly 10 CPU-hours in
24 h. A 24 h run on the M1 gets about 0.9 of a core.
