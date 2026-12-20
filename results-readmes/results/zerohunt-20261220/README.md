# Zero hunt on the 259 open 282 families (2026-12-20)

**Why.** Idea 1 of the Sonnet-swarm brainstorm (`ramsey/sonnet-swarm-brainstorm.md`), approved by the owner with Codex's
refinements. Most compute goes to proving families empty; the only zero hunt on these families was the 12-10 sweep
(`../zerosweep`, `w3-282-286`), which gave each 20 s wall with CaDiCaL's `sat` configuration and solver 20261207D. All
259 timed out there.

**Result: no zeros. 13 families refuted (UNSAT) within the cap, and all 13 CERTIFIED** by `check_perm_cert.py`
(LRAT, 09:57Z; table below). 282 open goes 259 → 246.

| | count |
|---|---|
| families | 259 (every open wave-3 family at 282 in the 12-20 ledger) |
| zeros | **0** |
| timeouts at 300 CPU-s | 246 (stay open) |
| complete (UNSAT within the cap) | **13, all CERTIFIED** (`certify-run1.out`: 13 newly CERTIFIED, 0 not; `run1/certified/*.check`) |
| certification | 07:27–09:57Z, one check at a time (~11.5 min each), temp files on the NVMe |
| CPU | 21.4 CPU-h, 18 jobs, 06:02–07:25Z, production paused (`cube-tree/a3/PAUSE-PRODUCTION`) |

## The seed was dropped: random decisions wreck zero finding (smoke test)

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

## The refutations are the surprise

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

This fits `journal/03-insights.md` §21: the two configurations are complementary. The cube trees run the default
configuration, and some families that defeat it fall to `sat` in minutes. All 13 sit in three family types (orbit sizes
140-105-35, 140-84-56 and 140-80-60, plus one 140-112-28 and one 140-60-40-40).

The completions are spread over 190–300 CPU-s with none faster, so the cap, not the families, set the count: a longer
cap would very likely refute more of the 246. Measure that curve before spending on it (open question below).

## Certification (12-20 07:27–09:57Z)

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

## Open question: the cap curve

No completion came below 190 CPU-s, and 13 came in 190–300. Running a random sample of the 246 timeouts at 1,200 CPU-s
(e.g. 36 families, 12 CPU-h) would give the completion curve to 1,200 s and price a full pass at a longer cap before
committing 60+ CPU-h to it. Not started: it displaces tree work, so it is the owner's call.

## Files
- `hunt.py LIST OUTDIR JOBS CPU_CAP SEED|none`: the driver (CPU cap via `PERM_UP_SPLIT_CPU`, results keyed by family
  and seed, the solve's CPU from the kernel, timeouts' certificates deleted, alarms only for n >= 282).
- `open282.txt`: the 259 family lines. `run1/results.jsonl`: one line per family. `smoke/`: the control runs.
- `certify.py OUTDIR`: `../zerosweep/certify.py` with this layout's certificate paths.
- Certificates and family files: NVMe `ramsey-scratch.noindex/zerohunt-20261220/run1/`.
