# The 8 h tier (plan v5 A2, from 2026-12-07 03:00Z)

> **Finished** · 2026-12-07 · [Wave 3: the main search at 282–286](README.md) · [Home](../../README.md)
>
> **In short:** 8 h lex tier: 2 of 15 runs closed (13%, below Gate 3's quarter), g285_s4_16_1_m59 and g282_s6_18_1_m94, both certified. The rest went to cube trees.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

Each 282–286 isomorphism class still open after its 2 h first pass gets one lex run at 28,800 s.

- **The run:** `job.sh NAME FAMFILE` (FAMFILE relative to `single-flip-check/`):
  - `perm_sat_up-20261206N`, `PERM_UP_LEX=1`, `PERM_UP_LEX_MAX=256`, k = 8, stop at the first zero;
  - the certificate goes to the NVMe (`ramsey-scratch.noindex/long282-t8h/`);
  - output goes to `out/NAME.jsonl.part` and moves to `out/NAME.jsonl` at the end, and a family with a real result
    (a `"seconds"` field) is skipped;
  - a closure is certified at once (`check_perm_cert.py`);
  - a zero is decoded (`fam_decode.py`), recounted by four counters (`promote.sh --dry`) and logged as ZERO, and the
    job exits 255, which stops the runner.
- **The runner:** `run.sh LANES LIST` takes LIST's lines (`NAME FAMFILE n m SOURCE`) in file order: 282 first, then
  fewest parts. `started.log` has one line per start, and `run.log` one line per result.
- **Lists must not share a family.** Two runners on one family would both run it, because the skip sees only finished
  results.
- **Copies:** run one member per isomorphism class ([`../iso/`](isomorphism-classes.md)). A copy gets a `"status": "duplicate"` placeholder in
  `out/`, which the job skips.
- **The CPU share:** the M4 ran about 35 jobs on 16 cores at the start (about 0.45 of a core each), and nice levels
  barely change that. So "8 h" is wall-clock time, about 3.6–4 CPU-hours.

| list | lanes | start | families |
|---|---|---|---|
| list1 | 4 | 03:00Z | c285_1_3_m79, z286_h4_p83, z285_h4_p86, g285_s2_2_1_m86, g285_s4_16_1_m59 (c286_1_3_m83 and c286_2_41_m83 stopped as copies of z286_h4_p83; g285_s2_6_1_m86 skipped as a copy of z285_h4_p86) |
| list2 | 2 | 03:09Z | z282_h4_p95, c285_1_22_m95 |
| list3 | 1 | 04:55Z | z285_h4_0 (pass 4's circulant, 79 parts; taken from lex4b's queue, whose dispatcher was stopped) |
| list4 | 2 | 05:40Z | g286_s2_5_1_m80, g286_s2_6_1_m85 (the last two long282 classes, open at 2 h in run3) |

**The M1 (from 04:15Z; `~/ramsey-sat/lexkit/long282/`, `job-m1-t8h.sh` + `run-m1-t8h.sh`, results in `out-t8h/`, log
lines prefixed `t8h`):**
- **t8h-list1, 1 lane, 04:15Z:** g285_s4_16_1_m59, moved from the end of list1 here (an `"assigned-to-m1"`
  placeholder is in `out/`).
- **t8h-list2:** `chain-t8h.sh` waits for the M1's 2 h runs of c282_1_5_m94, g282_s2_6_1_m94 and g282_s6_18_1_m94 (all
  282, about 05:09Z). Any of them still open then gets an 8 h run there, one lane each.

**Results so far:**
- **g285_s4_16_1_m59 (M1, t8h-list1): CLOSED and CERTIFIED.** It closed in 6,812.54 s with 561,066 lazy clauses
  (563,893 in all, lrat-check). It had been open at 7,200 s on the M4's 2 h tier, at about 0.45 of a core; the M1 ran
  it at about 0.9. The check ended 08:55Z.
- **g282_s6_18_1_m94 (M1, t8h-list2): CLOSED, 0 zeros, certificate check running.** It closed in 13,748 s (282
  vertices, 94 parts, 629,253 lazy clauses, 2,162 symmetries, lex over 256), and the check started about 08:58Z. It is
  the first 282-vertex closure of the 8 h tier.
- **list1 on the M4 (03:00–11:08Z): all four open at 28,800 s.** z286_h4_p83 (1,355,792 clauses), c285_1_3_m79
  (3,518,665), z285_h4_p86 (1,284,184) and g285_s2_2_1_m86 (2,328,413).
  - The M4 was saturated, so each got about 0.31–0.35 of a core: roughly 2.6 CPU-hours.
  - The M1's two closures ran at about 0.9 of a core.
- **The tier so far: 2 closed of the 6 runs finished.** That passes Gate 3's quarter, so the 24 h tier comes next for
  the four open here.

**List 5 (z285_h4_p95, z284_h4_p107; 12-07 13:10–21:10Z): both open at 8 h, 0 zeros.**
- z285_h4_p95: 1,703,926 clauses; z284_h4_p107: 1,246,640.

**The 8 h tier's final record: 2 of 15 closed, 13%**, against Gate 3's bar of a quarter.
- Closed and CERTIFIED: g285_s4_16_1_m59 and g282_s6_18_1_m94.
- The whole-run depth ladder ends here. Families open at 8 h go to lex cube trees once they are screened
  ([`../../cube-tree/README.md`](cube-trees.md)). The |H| = 4 circulants look expensive: z282_h4_p95 priced at about 446 CPU-h.
