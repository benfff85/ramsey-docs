# The 24 h tier (plan v5 A2, from 2026-12-07 11:28Z)

> **Finished** · 2026-12-07 · [Wave 3: the main search at 282–286](README.md) · [Home](../../README.md)
>
> **In short:** 24 h lex tier at 282–286, stopped 12-07 after 7.5–9.6 h: all 9 open classes, 0 zeros. Leftover CPU went to cube trees, which beat whole runs.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

Each 282–286 class still open after its 8 h run gets one lex run at 86,400 s, from scratch.
- **Why from scratch:** a warm start from the 8 h certificate saved about 4% in the test ([`../../preload-test/`](../solver-and-machines/warm-starts.md)), within
  noise.
- **The scripts** are copies of [`../t8h/`](long-runs-8h.md) with the cap raised: `job.sh NAME FAMFILE` and `run.sh LANES LIST`. Results go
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

**Stopped 12-07 21:06Z, all 9 open with 0 zeros** (list1 after 9.6 h, list2 after 8.2 h, list3 after 7.5 h). The
`ERROR IndexError` lines in `run.log` mean only that the killed solver wrote no final JSON line. The certificates
are intact on the NVMe (`long282-t24h/`), hold no zero line, and serve as `--prior` for cube splits:

| family | clauses at the stop |
|---|---|
| c285_1_22_m95 | 5,208,482 |
| c285_1_3_m79 | 4,246,657 |
| g286_s2_5_1_m80 | 3,339,458 |
| g285_s2_2_1_m86 | 2,872,173 |
| z282_h4_p95 | 1,901,758 |
| g286_s2_6_1_m85 | 1,577,995 |
| z285_h4_p86 | 1,572,502 |
| z286_h4_p83 | 1,558,818 |
| z285_h4_0 | 1,201,870 |

**Why stopped.** Cube trees with lex beat whole runs by large factors ([`../../cube-tree/README.md`](cube-trees.md)). z282_h4_p95 needs
about 446 CPU-h even as cubes, so its 24 h run could not close it, and the 283–286 runs likewise. Their remaining
~10 h × 9 lanes (about 31 CPU-h) goes to cube trees for the cheap doubled families. That is also Gate 3's "no"
branch, under which 283–286 stop at 8 h.
