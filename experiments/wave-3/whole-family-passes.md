# Whole-family `sat` passes on the open wave-3 families, 282 first, then 283–286 (the "zero hunt", 2026-12-20)

> **Live page** · 2026-12-20 to 2026-12-22 · [Wave 3: the main search at 282–286](README.md) · [Home](../../README.md)
>
> **In short:** Each open family solved whole with CaDiCaL’s `sat` settings, at 300, 1,200 and 3,600 CPU-seconds. At 282 they refuted 34 of 259 families and at 283–286 the first two refuted 52 of 951, with no zeros. The cost per refutation at 282 rose from 1.6 to 73 CPU-hours.

**What this is.** Every open wave-3 family at 282 vertices gets whole-family SAT solves with CaDiCaL's `sat`
configuration (`PERM_UP_CONFIG=sat`), lex-leader symmetry breaking over 256 symmetries, **no seed**, and a CPU cap
that rises pass by pass: **300 → 1,200 → 3,600 CPU-s**. Each pass takes only the families the previous pass left
open (timed out). A solve either finds a zero (a K8-free colouring: the goal), refutes the family (UNSAT, with a
certificate that `check_perm_cert.py` checks independently) or times out (the family stays open). From run5 on, the
same ladder covers the 951 open families at 283–286, on the M4 and on cheap GB10s together (below).

**Why.** It began as a zero hunt (idea 1 of the Sonnet-swarm brainstorm, `ramsey/sonnet-swarm-brainstorm.md`,
approved by the owner with Codex's refinements). The only earlier hunt on these families (`../zerosweep`, 12-10) gave each
20 s wall. It found no zeros, but it **refuted families that the cube trees had parked**, and at about 30× less CPU
per closure than the trees now spend. So since 12-20 (plan §5 A0, the owner: "go right to the 3600s full family pass") the
pass ladder runs **before** an open 282 family gets more tree budget, with production paused.

| pass | cap (CPU-s) | families | refuted (UNSAT) | zeros | CPU-h | CPU-h per refutation | refutation times (CPU-s) | certified |
|---|---|---|---|---|---|---|---|---|
| run1 (M4, 06:02–07:25Z) | 300 | 259 (all open at 282) | **13** (5.0%) | 0 | 21.4 | 1.6 | 190–300 | **13 of 13** (09:57Z) |
| run2 (M4, 12:38–17:51Z) | 1,200 | 241 (open at 282 by then) | **18** (7.5%) | 0 | 77.9 | 4.3 | 340–1,109 | **18 of 18** (12-21 03:03Z) |
| run3-m1 (M1, 15:45Z–~01:50Z 12-21) | 3,600 | 56 of run2's timeouts | **0** | 0 | 56.0 | — | — | — |
| run4 (M4, 17:51Z – 12-21 morning) | 3,600 | the other 164 of run2's timeouts | **3** (1.8%) | 0 | 163.0 | 54 (73 with run3-m1's 56.0) | 2,030–2,882 | **3 of 3** |
| run5 (283–286; GB10s 20:53Z–23:39Z, the last 2 on the M4 after run4) | 300 | 951 (all open at 283–286) | **13** of 949 (1.4%) | 0 | 78.5 (GB10 CPU) | 6.0 | 12–289 | **13 of 13** (by 22:19Z) |
| run6 (283–286; GB10s from 12-21 04:29Z and the M4) | 1,200 | 909 of 913 (4 closed by restriction before their turn) | **39** (4.3%) | 0 | 297.3 | 7.6 | 238–1,144 | **39 of 39** (14:28Z) |
| run7 (283–286; GB10s and the M4, from 12-21 12:40Z) | 3,600 | 866 (2 closed by restriction before their turn) | **32** of 864 (3.7%); ended 12-22 23:23Z | 0 | 852.9 | 27 | 429–3,539 | 27 passed, the last 5 under way |
| run8, run8-m1, run9 (**below 282**, from 12-21 22:50Z) | 300 | see [the test below 282](../below-282.md) | | | | | | 5% sample |

- **12-21 ~03:25Z, the owner: "Yea do the 1200s pass once ready" → run6.** `mklist6.py` → `run6/list.txt`: 913 families
  (run5's 951 less its 13 refutations and 25 closed by restriction since). `zq.json` → `{"dir": "run6", "cap": 1200}`,
  so every GB10 that passes its gate from now takes run6 claims. A box already on trees kept them until 04:28Z,
  when gb10q learned to move it to the pass ([`../gb10q-20261218/README.md`](../solver-and-machines/gb10-queue.md)); both GB10s are on run6 since
  04:29–04:31Z. `run6.sh`
  (pid 8111) replaced `run5.sh`'s main shell (stopped by hand at 03:25Z in its run4 wait loop): after run4 it runs
  hunt5.py on run5 (its 2 unsolved families, 300 s), then hunt5.py on run6 (18 jobs, 1,200 CPU-s), certifies
  run2–run6, and removes PAUSE-PRODUCTION when run6 ends on the M4. Log `run6.log`; `health_check.py` now watches
  `run6.sh`. The M1 stays on its cube trees.
- **12-21 02:05Z read.** At 282 the ladder is near its stopping point: 3,600 s refuted 2 of 165 (run3-m1 0 of 56,
  run4 2 of 109 so far), so (108.2 M4 CPU-h + 56.0 M1 CPU-h) / 2 refutations = **82.1 CPU-h per refutation**, against
  the trees' ~100 per closure. (Corrected 12-21: first written as ~54, which is the M4 alone and left out the M1's
  zero-yield 56.0 CPU-h; the table's run4 row is M4-only and stays 54.) At 283–286 the
  first 300 s pass refuted 13 of 949 for 6 CPU-h each, all certified. run2's checks: 16 of 18 certified, 2 in the
  queue (y465_155-93-31_f3_a404 checking, y336_168-112_f2_a239 next); both were CERTIFIED by 03:03Z, so all 31
  refutations of the 300 s and 1,200 s passes at 282 are independently checked. The M1 moved to cube trees on 16 run3-m1
  families at 01:56Z (`../cube-tree/a3/m1/assign-run3m1-20261221.txt`).
- **Against the cube trees.** The M1's last 8 fresh trees (the cheapest unclaimed) closed 2 in ~230 CPU-h, about
  115 per closure, and 5% sample-checked only. Of the 31 families the first two passes refuted, 18 were parked trees
  that had already spent 191 CPU-h between them (73.1 + 118.0) without closing.
- **The rate has not fallen yet:** 5% at 300 s, then 7.5% of what was left at 1,200 s. No run2 refutation came
  below 340 s (run1 had taken everything up to 300 s) or between 1,109 and 1,200 s.
- **Zeros: none in any pass.** That says less than we thought (12-21). The Paley(281) control below has 70 parts. In
  families of 120–282 parts the same settings missed all nine known Paley colourings in 300 CPU-s
  ([controls](../below-282.md)), and 185 of the 217 open 282 families have 120 parts or more (they range from 102 to 200). Refutations are unaffected.
- **283–284 mostly repeats 282 (12-21).** In run6, all 19 refutations at 283–284 fell among the 102 families whose 282
  parent a cube tree had already refuted (5% sample). The other 383 gave none in ~127 CPU-h. In run7 by 12-22 00:45Z: 3 of
  25 against 0 of 79. The lists should have left out families whose parent was solved.
- **Where the ladder stopped (decided 12-21).** The rule was to stop when a pass costs more CPU per refutation than the trees
  (~100 CPU-h per closure) or refutes nothing. At 282 the 3,600 s pass reached 73, so there is no longer one. At 283–286 run7
  (3,600 s) is the last pass. After it, all machines run [the test below 282](../below-282.md).

## run1 (300 CPU-s)

**Result: no zeros. 13 families refuted (UNSAT) within the cap, and all 13 CERTIFIED** by `check_perm_cert.py`
(LRAT, 09:57Z; table below). 282 open went 259 → 246. 21.4 CPU-h, 18 jobs, production paused.

### The seed was dropped: random decisions wreck zero finding (smoke test)

Codex proposed one new seed per family. Before the pass, the Paley(281) control `z281_h4_0` (three labellings, from
`../solver-ab/fam`) was solved with solver 20261218S, `sat`, lex 256 and a 300 CPU-s cap (`smoke/`):

| control | unseeded | `PERM_UP_SEED=1` |
|---|---|---|
| r0 | zero in 0.4 s | zero in 6.9 s |
| r1 | zero in 0.1 s | **missed** (300 CPU-s) |
| r2 | zero in 0.2 s | **missed** (300 CPU-s) |

The seed switch turns on CaDiCaL's random decisions and variable shuffles, which break the `sat` configuration's
phase-driven search. **The hunt therefore ran unseeded**, 15x the 12-10 budget (300 CPU-s against about 20 s). Most
likely, the first ~20 s of each solve repeated the 12-10 search, so this pass searched deeper, not differently. A
different search path that keeps `sat` strong would need a relabelled copy of the family (valid for whole families; the
three controls are relabellings and all were fast unseeded).

Side effect for production: the retry rule (`--retry-seeds 1`) retries timed-out cubes seeded. That is fine for
closing empty cubes, and trees stay complete. But a seeded retry is a weaker zero finder than the first attempt.

### The refutations are the surprise

Seven of the 13 refuted families are **parked cube trees** that had used 7.0–24.5 CPU-h each (73.1 CPU-h in all)
without closing (an earlier draft said eight). The whole-family `sat` solve refuted each in 190–300 CPU-s:

| family | whole-family `sat` CPU-s | cube tree CPU-h before (state) |
|---|---|---|
| y1680_140-80-60_f2_a881 | 299.9 | 24.5 (parked twice) |
| y420_140-105-35_f2_a379 | 203.2 | 11.4 (parked) |
| y420_140-105-35_f2_a239 | 189.9 | 8.0 (parked) |
| y420_140-105-35_f2_a169 | 230.9 | 7.6 (parked) |
| y420_140-105-35_f2_a29 | 254.5 | 7.3 (parked) |
| y420_140-105-35_f2_a391 | 223.9 | 7.3 (parked) |
| y420_140-105-35_f2_a251 | 270.0 | 7.0 (parked) |
| y840_140-60-40-40_f2_a449 | 296.2 | none before; a fresh tree then closed it 08:05–08:59Z (2.8 CPU-h, 5% sample), duplicate work |
| y1680_140-80-60_f2_a1441, y840_140-84-56_f2_a589 | 264.7, 254.5 | none (still in the fresh queue) |
| y560_140-112-28_f2_a169, y840_140-84-56_f2_a29, y840_140-84-56_f2_a449 | 280.4, 282.0, 285.4 | none (claimed for the M1 on 12-10, never run) |

This fits [`journal/03-insights.md`](../../journal/03-insights.md) §21: the two configurations are complementary. The cube trees run the default
configuration, and some families that defeat it fall to `sat` in minutes. All 13 sit in three family types (orbit sizes
140-105-35, 140-84-56 and 140-80-60, plus one 140-112-28 and one 140-60-40-40).

The completions are spread over 190–300 CPU-s with none faster, so the cap, not the families, set the count: a longer
cap would very likely refute more of the 246. Measure that curve before spending on it (open question below).

### Certification (12-20 07:27–09:57Z)

`certify.py run1` ran `check_perm_cert.py LINEFILE CERT 8` on each certificate: an independent clause rebuild of the
family plus cadical `--lrat` and lrat-check. All 13 lines read `CERTIFIED: NAME, N clauses in all, 0 zeros, UNSAT
verified by lrat-check (lex over S symmetries)`:

| family | clauses | lex symmetries |
|---|---|---|
| y1680_140-80-60_f2_a1441 | 301,610 | 256 |
| y1680_140-80-60_f2_a881 | 445,148 | 192 |
| y420_140-105-35_f2_a169 | 301,142 | 96 |
| y420_140-105-35_f2_a239 | 256,145 | 96 |
| y420_140-105-35_f2_a251 | 305,706 | 96 |
| y420_140-105-35_f2_a29 | 262,808 | 96 |
| y420_140-105-35_f2_a379 | 260,193 | 96 |
| y420_140-105-35_f2_a391 | 238,734 | 96 |
| y560_140-112-28_f2_a169 | 392,271 | 96 |
| y840_140-60-40-40_f2_a449 | 277,689 | 256 |
| y840_140-84-56_f2_a29 | 395,453 | 48 |
| y840_140-84-56_f2_a449 | 385,473 | 96 |
| y840_140-84-56_f2_a589 | 453,388 | 96 |

**Bookkeeping (10:0xZ).** Each family got a code `C` row in `cube-tree/a3/ytrees.tsv` ("closed elsewhere: whole-family
sat refutation ... CERTIFIED (...check); tree retired"; backup `ytrees.tsv.bak-20261220-zerohunt`). The fresh queue
skips any named family, and the tier passes, gb10q and the reopener take only last code B or 2, so no runner restarts
them. `tally.py` now leaves any family with a CERTIFIED `.check` out of NEEDS ATTENTION and DEFERRED (backup
`tally.py.bak-20261220`). `family_index.py` and `build_inventory.py` already count a CERTIFIED `.check` as closed.

**Lesson:** mark a refuted family in `ytrees.tsv` as soon as the solve completes (code `C` pending), not after
certification: a fresh M4 tree spent 2.8 CPU-h on y840_140-60-40-40_f2_a449 in the 2.5 h between.

## run2 (1,200 CPU-s; the owner 12:3xZ: "Yea try it")

- **Driver:** `run2.sh` (brace group). Production paused 12:37Z (`touch a3/PAUSE-PRODUCTION`, SIGTERM to the four
  `cube_tree.py run` processes: they saved state, code 5). The 241 then-open 282 families from
  [`ledger/family-index.tsv`](../../ledgers/family-index.tsv), shuffled with seed 20261220 (`run2/list-all.txt`).
- **Early stop (agreed):** phase A = the first 36 (two waves, 12 CPU-h); phase B (the other 205) only if phase A
  refuted at least 2. Phase A refuted 6 (13:23Z), so phase B ran.
- **Result (17:51Z): 241 solved, 18 complete (UNSAT), 223 timeouts, 0 zeros; 77.9 CPU-h.** Refuted, by CPU-s:

| family | CPU-s | clauses | cube tree before |
|---|---|---|---|
| y480_160-120_f2_a209 | 339.6 | 132,225 | parked, 7.3 CPU-h |
| y480_160-120_f2_a271 | 342.3 | 132,138 | parked, 8.1 CPU-h |
| y480_160-120_f2_a431 | 351.3 | 131,664 | parked, 8.5 CPU-h |
| y465_155-93-31_f3_a61 | 545.5 | 174,455 | none |
| y620_155-124_f3_a61 | 545.6 | 171,764 | none |
| y465_155-93-31_f3_a371 | 651.9 | 171,815 | none |
| y620_155-124_f3_a249 | 678.4 | 176,334 | none |
| y310_155-62-62_f3_a61 | 687.3 | 177,599 | parked, 17.9 CPU-h |
| y620_155-124_f3_a371 | 696.2 | 171,904 | none |
| y465_155-93-31_f3_a404 | 700.5 | 193,443 | none |
| y620_155-124_f3_a559 | 716.5 | 188,900 | none |
| y480_160-120_f2_a191 | 726.8 | 205,764 | parked, 8.4 CPU-h |
| y480_160-120_f2_a289 | 746.4 | 208,826 | parked, 7.1 CPU-h |
| y480_160-120_f2_a449 | 757.3 | 208,159 | parked, 7.5 CPU-h |
| y336_168-112_f2_a239 | 1,011.7 | 254,270 | parked, 24.1 CPU-h |
| y336_168-112_f2_a97 | 1,089.7 | 256,495 | parked, 11.5 CPU-h |
| y336_168-112_f2_a265 | 1,093.1 | 252,722 | parked, 11.3 CPU-h |
| y336_168-112_f2_a71 | 1,108.6 | 260,345 | parked, 6.5 CPU-h |

- **Clustered by type again,** none of them run1's types: 160-120 (6), 168-112 (4), 155-124 (4), 155-93-31 (3) and
  155-62-62 (1). Within a type the clause count tracks the solve time.
- **Marked at once:** `mark_c.py run2 pending` wrote 18 code `C` "certification PENDING" rows at 17:51Z, before
  anything restarted (run1's lesson). No runner's `.current` named a refuted tree.
- **Certification:** `certify.py run2`, one check at a time, alongside run4 (`run4.sh`). The verdicts become FINAL rows
  (`mark_c.py run2 final`) when run4 ends.
- **Duplicate work:** none on the M4 (production paused). A rented GB10 (gb10q) was resuming parked trees meanwhile;
  y480_160-120_f2_a79 was among them and is a run4 family, so a refutation there would make that box's work moot.

## run3-m1 and run4 (3,600 CPU-s; the owner ~16:5xZ: "once ready go right to the 3600s full family pass")

- **Split:** run2's 223 timeouts, less 3 closed by trees since (5% sample checks: y1680_140-80-60_f2_a839,
  y1200_100-80-60-40_f2_a1049, y440_220-40-20_f2_a109), go to two machines with no overlap:
  - **run3-m1 (M1):** the first 56 of run2's timeouts (6 jobs, ~5.5 families/h);
  - **run4 (M4):** the other 164 (`mklist4.py` → `run4/list.txt`; 18 jobs, ~15.6 families/h).
  Both should end around 03:00–04:00Z on 12-21.
- **Driver `run4.sh`** (started 16:51Z; `run2.sh` was stopped by hand, shell only, so that it would not resume
  production): it waited for run2, marked run2's refutations pending, built the list and started run4. Every 5 min
  it pulls the M1's results and certificates (`pull_m1.py`) and marks new refutations pending; certification runs
  alongside, one at a time (run2 first). When run4 ends it removes PAUSE-PRODUCTION, finishes certifying and marks
  FINAL rows, then follows the M1 to the end of its share. Log: `run4.log`.
- **The M1's copy** (`~/ramsey-sat/lexkit/zerohunt/hunt.py`) differs only in the solver and scratch paths. The
  Paley(281) control was found in 0.5 s there first (`zerohunt/smoke/`). It started at 15:45Z on 4 jobs (8 GB of
  RAM; solves reach ~0.5–0.8 GB), which left the 4 E-cores idle, so it was restarted on 6 jobs at 16:36Z
  (`relane.sh`), then trimmed to its 56 at 16:48Z. With 6 jobs, solves share P- and E-cores, so a CPU-second there
  buys somewhat less search than on the M4.
- **`health_check.py`** reports both passes and flags a zero claim, an idle M1, and a paused M4 with no pass running.

## run5: the open 283–286 families (300 CPU-s; the owner ~20:30Z: "Yes")

- **Why.** The ladder had only been tried at 282. At 283–286, 951 families were still open (286: 414, 285: 23,
  284: 235, 283: 279; `tally.py` 20:40Z) and nothing was running on them. At 300 s the whole pass costs ~80 CPU-h,
  ~4.4 h of the M4 or ~4–5 h of one GB10 (~$0.15). If they refute at run1's 5%, that is ~45 closures, several times
  what trees close per hour. 283 and 284 go last in the list: restriction keeps closing them for free as 282
  refutations are certified (`hunt5.py` skips a family once it is in the implied ledger).
- **List:** `mklist5.py` → `run5/list.txt` (md5 16ff14a92d23c94c24d2c097422941c2): every wave-3 family at 283–286
  that is open by tally.py's rule, as its batch line, n = 286 first.
- **Shared between the M4 and the GB10s, never solved twice.** A family is claimed by creating `run5/claims/NAME`
  (O_EXCL) before its solve: the M4 writes `m4 PID UTC`, gb10q `gb10 IID UTC`. `hunt5.py` (hunt.py plus claims, the
  implied-ledger skip and a final sweep for released families) runs on the M4; gb10q (`../gb10q-20261218`, mode added
  12-20) runs `kit/zdrive.py` on a box: 19 one-thread solves with hunt.py's settings, fed 152 claimed families at a
  time. Every 5 min gb10q pulls the box's records and the certificates of UNSAT results (then deletes them there),
  appends the records to `run5/results.jsonl` (flock; `host` "gb10 IID mMACHINE"), puts the certificates on the NVMe
  and runs `certify.py run5`. A lost or stopped box's unfinished families are released and solved later. A box
  with nothing left in the pass switches to parked trees. `zq.json` names the pass gb10q joins (`{"dir": "run5",
  "cap": 300}`).
- **Cap on a GB10** is 300 of the GB10's own CPU-s (its lanes measured 0.85–1.28 M4 lanes), so a GB10 solve searches
  about as far as an M4 one. Every record says where it ran.
- **Driver `run5.sh`** (from 20:46Z) took over from `run4.sh`, whose main shell was stopped by hand before it could
  remove PAUSE-PRODUCTION; run4's hunt.py and certification subshell were left running. It keeps run4.sh's 5-minute
  pulls and marks, starts run5 on the M4 when run4 ends, certifies run2/run3-m1/run4/run5 one check at a time
  (`certify.py` now holds a per-directory lock, so gb10q and run5.sh never check the same family at once), removes
  PAUSE-PRODUCTION when run5 ends on the M4, then follows the M1's share to its end. Log: `run5.log`.
- **Tested before use (12-20 20:41–20:47Z):** zdrive on the Mac with the Paley(281) control (zero found in 0.5 s,
  files kept), a quick UNSAT family (certificate moved to `zdone/`) and a 5 s timeout (cleaned up); gb10q's claim →
  feed → pull → record → NVMe → certify (CERTIFIED) → release cycle against a fake box, with the zero alarm (ZEROS.txt,
  Desktop line, notification, ALERT, halt); hunt5.py skipping a GB10-claimed family and taking over a stale M4 claim.
  Test files were removed from the NVMe.

## Files
- `hunt.py LIST OUTDIR JOBS CPU_CAP SEED|none`: the pass driver (CPU cap via `PERM_UP_SPLIT_CPU`, results keyed by family
  and seed and resumable, the solve's CPU from the kernel, timeouts' certificates deleted, alarms only for n ≥ 282).
- `certify.py OUTDIR`: one `check_perm_cert.py LINEFILE CERT 8` per complete family into `OUTDIR/certified/`; one
  attempt per family (a REJECTED check is left for a person).
- `mark_c.py OUTDIR pending|final`: code `C` rows in `cube-tree/a3/ytrees.tsv` (pending at once; FINAL after
  certification, or an `R` row "restore the tree by hand").
- `run2.sh`, `run4.sh`, `run5.sh`: the drivers (brace groups; never edit while running). `mklist4.py`: run4's list.
  `mklist5.py`: run5's list. `hunt5.py`: hunt.py with shared claims (run5). `zq.json`: the pass gb10q joins.
  `pull_m1.py`: the M1's results and certificates. `relane.sh`: the M1's one-off restart on 6 jobs.
- `open282.txt`: run1's 259 family lines. `run1/`, `run2/`, `run3-m1/`, `run4/`, `run5/` (+ `claims/`): `list*.txt`,
  `results.jsonl`, `certified/`. `smoke/`: the control runs. Logs: `run2.log`, `run4.log`, `run5.log`, `*.out`.
- Certificates and family files: NVMe `ramsey-scratch.noindex/zerohunt-20261220/<pass>/` (the M1's are copied there
  for certification).

## run7: 3,600 CPU-s at 283–286 (from 12-21 ~12:20Z; first on the cheap GB10s only, from 12:40Z on the M4 too)

- **Why:** the owner 12-21: "Raise the cap $2, use both GB10s for the 3600 pass only if you can get them cheap".
- **List:** `mklist7.py` writes `run7/list.txt`: run6's 870 timeouts, less 4 closed since, gives 866 families
  (286: 381, 285: 23, 284: 213, 283: 249).
  - The restriction table was refreshed first (`implied_closures.py`).
  - A family whose smaller version still has a refutation awaiting its check goes last; there were none.
- **Machines:** `zq.json` = `{"dir": "run7", "cap": 3600}`. Only gb10q's GB10s run it, at the $0.03/h all-in
  ceiling. (Until 12:40Z the M4 stayed on production; see below.)
- **Checks:** gb10q certifies run7's refutations at home (ZCERT → `certify.py run7`).
- **Yield so far:**
  - run5 (300 s): 13 refutations, 6.0 CPU-h each;
  - run6 (1,200 s): 39 refutations from 913 families (4.3%), 7.6 CPU-h each;
  - run6 left 870 timeouts.
- **Cost:** a full run7 needs up to about 850 CPU-h, about 27 h of two GB10s.
- **12:19Z:** run7 began with no box rented. Both cheap GB10s had been outbid (m156024 at 11:52Z, m156025 at
  12:19Z). The other GB10s cost $0.053–0.072/h all-in.
- **12:40Z: the M4 joins run7** (the owner: "Yes", after comparing it with the trees).
  - **Why the trees were losing:** the queue had reached families triaged at 51–55 CPU-h. M4 tree closures fell from
    25 to 15 to 3 a day (median triage 32 → 40 → 50 CPU-h), and today's trees parked early with no estimate.
  - **Expected run7 cost:** 23–50 CPU-h per refutation. That is run6's yield at the low end, and the 282 drop from
    the 1,200 s to the 3,600 s rung at the high end.
  - **Driver:** `run7.sh`. It pauses production the run2–run6 way (PAUSE-PRODUCTION, SIGTERM the trees; state
    saved), then runs `hunt5.py run7/list.txt run7 18 3600 none` and runs `certify.py run7` every 5 min.
  - **Checkpoint (agreed):** at 200 families with results, fewer than 4 refuted (2%) stops the M4's share. It
    releases the M4's unfinished claims for the GB10s and resumes production.
  - **At the end** it removes PAUSE-PRODUCTION. Log: `run7.log`. `health_check.py` now watches `run7.sh`.
  - **12-21 19:00Z: checkpoint passed** (200 results, 9 refuted), so the M4 stays on run7.
  - **12-21 ~20:35Z, the owner:** "Let's let run7 finish, if any GB10 become available within our .03 budget throw them at it as
    well." Claude had suggested stopping after 286 (see "283–284 mostly repeats 282" above).
  - **23:21Z:** `run8.sh` took over from `run7.sh`'s main shell. The end of run7 on the M4 starts the test below 282, not
    the 282 trees.
  - **12-22:** the M4 ran out of unclaimed families at 02:41Z and did the below-282 census. Two GB10s then left (03:15Z) and returned 227 families, so the
    M4 came back to run7 at 06:16Z. GB10s came and went all night, and an hour-long solve dies with its machine. From 12:30Z the
    GB10s do 300 s solves instead and the M4 finished run7 alone: 133 families, 13:28–23:23Z.
  - **Result:** 283: 10 of 249 refuted, 284: 3 of 211, 285: 0 of 23, 286: 19 of 381. No zeros. 27 CPU-h per refutation, the low end of the 23–50 expected.
    The GB10s solved 458 (10 refuted), the M4 406 (22). Whole-family passes stop here.

## run8, run8-m1 and run9: the test below 282

Same solver and settings, 300 CPU-s, on families with 140–281 vertices. A zero there is a result, not an alarm: `hunt5.py`,
gb10q, the health check and the console treat only n ≥ 282 as a candidate. Design, controls and results:
[`../below282-20261221/README.md`](../below-282.md). Files here: `filler9.py` (12-22: gives run7's idle M4 lanes to run9, and takes them back when run7 needs them), `mklist8.py`, `mklist9.py`, `run8.sh`,
`pull_m1b.py`; `SAMPLE5` in a pass folder makes `certify.py` check a random 5% of its refutations.

