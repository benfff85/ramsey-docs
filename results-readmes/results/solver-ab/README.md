# Track S: solver settings A/B (plan v5, from 2026-12-07 04:18Z)

**Question.** Does an existing perm_sat_up setting close lex families at least 1.3× faster in CPU time, with no
closure or zero lost? If so it becomes the default (Gate 2, 12-10). If one is 3× faster, every 2 h-open family at
282–286 is rerun with it first (§11).

**Why the design changed on 12-07.** Isomorphic copies of one family took 193–626 s and 1,700–3,244 s
(`../long282/iso/README.md`). The labelling alone moves the solve time up to 3.2×, so one run per setting cannot
resolve 1.3×. So:
- every family runs under three labellings: r0, the file as it was, and r1, r2 from `scripts/fam_relabel.py` (seeds
  1 and 2, each checked ISOMORPHIC to the original before use);
- every arm runs **paired with a base run on the same file at the same time**, so load and drift hit both alike;
- the M4 is oversubscribed, so the measure is CPU seconds (`/usr/bin/time -l`, user + sys), not wall time.

**The panel (`panel.txt`).** Ten families from distinct isomorphism classes:
- nine CERTIFIED closures that took 94–3,244 s wall when first run (z291_h8_1, z283_h6_0, c284_4_3_m71,
  c286_3_13_m82, z285_h8_4, g282_s4_31_1_m71, g286_s4_32_2_m65, z300_h8_1, c282_1_135_m71);
- the positive control z281_h4_0: lex found Paley(281) in it in 190 s.

The cap is about 3× the slowest known run of the class.

**The arms** (existing settings only, no code change), each against the base (`PERM_UP_LEX=1`,
`PERM_UP_LEX_MAX=256`):
- `unsat`: `PERM_UP_CONFIG=unsat`, CaDiCaL's preset for unsatisfiable instances;
- `len16`: `PERM_UP_LEX_LEN=16`, which cuts each lex comparison after 16 positions;
- `m64` and `m1024`: `PERM_UP_LEX_MAX`. These only matter with more than 64 symmetries, so they run on
  c286_3_13_m82 alone (440 symmetries). The other panel families have 10–73.

**Files.**
- `pairs.txt`: 66 pairs, cheapest families first.
- `pair.sh PAIRID FAMFILE CAP ARM` runs one pair. `run.sh LANES PAIRS` runs the list; it is rerunnable, and finished
  pairs are skipped.
- `out/PAIRID.{base,ARM}.{jsonl,time}` hold the results. Certificates go to the NVMe (`solver-ab/`) and are not used,
  since these closures are already CERTIFIED.
- `summarize.py` gives, per arm, the geometric mean, median and bootstrap 95% interval of arm CPU / base CPU, and the
  pairs lost. It also gives two noise floors:
  - the machine's: the base runs of one labelling. The solver is deterministic, so their clause and check counts must
    also agree;
  - the labelling's: the base across r0, r1 and r2.

**Cost.** About 11 CPU-hours. From 04:18Z it runs one pair at a time (2 processes).

**The second list (`pairs2.txt`, queued 04:54Z).** Early pairs showed len16 at 0.85× and unsat at 0.91× of the base's
CPU (5 pairs each). So the arm "both" (unsat + len16) runs on all 30 family–labelling pairs, through `pair2.sh` (pair.sh
plus that arm; pair.sh was running, so it was not edited) and `run2.sh`. It starts when `run.sh 1 pairs.txt` ends.

**Interim, 12-07 05:45Z (17 pairs; see `summarize.py`):**
- **len16:** 0.915× the base's CPU over 8 pairs (95% CI 0.81–1.04), none lost.
- **unsat:** lost 2 pairs. It timed out on c284_4_3_m71 r1 and r2, where the base finished, at ratios of at least 1.09
  and 1.21. Counted conservatively it runs at 1.04× (slower) over 9 pairs, so it fails the adoption rule unless the
  larger families reverse it.
- **The noise floors:**
  - run to run: 1% (identical clause and check counts);
  - labelling: up to 3.24× (c284_4_3_m71: 65, 211 and 190 CPU-s for r0, r1 and r2).
- **A caveat on the caps.** The caps were set from the original labelling's time. Relabelled copies can be 3× slower,
  so "lost" can mean "slower than a tight cap" rather than "cannot close". The summary therefore counts a lost pair at
  its lower-bound ratio instead of dropping it.
