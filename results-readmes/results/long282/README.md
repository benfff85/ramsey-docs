# Long lex runs for open families at 282–286 (plan v4, 2026-12-06)

**What.** These are the families at orders 282–286 that time out in a short lex pass: the Cayley, coset and wave-3
lex reruns run at 30–120 s. Each gets one long lex run here.
- 282–286 is the band nearest the known frontier (Paley(281)).
- A zero anywhere at 282–300 would prove R(8,8) ≥ 283, but the prior odds are best here.

**Queueing (`add.py SRC_JSONL SRC_BATCH [NMIN NMAX MMAX]`).** It takes a finished batch's timeouts with 282 ≤ n ≤ 286
and m ≤ 100.
- **It skips duplicates**: any family whose edge partition equals one already run by pass 4, lex4 or pass 5
  (`../recall-circulants/mult/`), or one already queued here.
  - If a generator is a single n-cycle, the vertices are first relabelled along it, so a Cayley family on Z_n compares
    equal to the matching circulant family however its table labels the elements.
- It writes `fam/NAME.txt` and appends `NAME n m SOURCE` to `families.txt`.

**Running (`run.sh LANES`, `job.sh NAME`).**
- Settings: `perm_sat_up-20261206N`, `PERM_UP_LEX=1`, `PERM_UP_LEX_MAX=256`, 7,200 s, stop at the first zero, and a
  certificate on the NVMe (`ramsey-scratch.noindex/long282/`).
- A closure is certified at once by `check_perm_cert.py`.
- A zero is decoded (`fam_decode.py`), recounted by four counters (`promote.sh --dry`) and logged as ZERO in
  `run.log`. The queue then stops (exit 255).
- A family that already has a result is skipped, so `run.sh` can be rerun after `add.py` adds families.

**12-06 16:28Z, first fill, from the Cayley lex rerun's b0000.**
- b0000 had 18 timeouts at 282–286 at 120 s. Six are duplicates:
  - c282_4_2_m95 (on Z282) = pass 5's z282_h4_p95;
  - c283_1_44_m47 = pass 4's z283_h6_0, closed and certified by lex4;
  - c285_2_13_m86 = z285_h4_p86, c285_2_17_m79 = z285_h4_0, c285_2_2_m95 = z285_h4_p95;
  - c286_4_46_m83 = z286_h4_p83.
- **12 new families, all on non-cyclic groups, with 71–95 parts:**
  - at 282: c282_1_135_m71, c282_3_96_m71, c282_1_5_m94, c282_1_2_m95, c282_2_5_m95;
  - at 284: c284_4_3_m71;
  - at 285: c285_1_3_m79, c285_1_20_m86, c285_1_22_m95;
  - at 286: c286_3_13_m82, c286_1_3_m83, c286_2_41_m83.
- One lane.

**Results** (`run.log`):
- **c282_1_135_m71 (282 vertices, 71 parts): closed in 1,709 s, CERTIFIED** (187,028 clauses, lrat-check, 0 zeros;
  16:28–17:34Z with the check).
- **c282_3_96_m71 (282, 71 parts): closed in 1,700 s** (194,631 lazy clauses, 0 zeros, 17:34–18:03Z). Its certificate
  check started 18:03Z.
- Both are 71-part families that b0000 left open at 120 s; with lex they close in under 30 min of wall time.
