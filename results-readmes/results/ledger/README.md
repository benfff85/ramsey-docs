# The certified ledger (plan v5 D2)

**`ledger-per-family-v1.tsv` (`scripts/ledger.py`, 2026-12-07):** one row per CERTIFIED closure at n ≥ 282 from the
per-family runs.
- **The sources:** pass 4, lex4, lex4b, pass 5, long282 (2 h runs, the 8 h tier, the M1 mirror), Track N (the semi
  and bicay queues, and the per-family `.check` files of `repair/gspace/dcirc/`) and X1 (`sl2/`).
- **A row needs** the run's closure (complete, 0 zeros) and the checker's verdict naming the same family. Only
  CERTIFIED closures count (plan v5 §8).
- **The columns:** source, family, n, parts, status, lazy clauses, seconds, clauses in all, scope (lex and ties),
  class representative (from `../long282/iso/`, else the family itself) and the log.

**12-07 04:59Z: 195 certified closures at n ≥ 282.**
- **By source:** pass 4 151, lex4 7, lex4b 1, pass 5 1, long282 16, Track N 15 and X1 4.
- **By n:**

| n | 282 | 283 | 284 | 285 | 286 | 287 | 288 | 289 | 290 | 291 | 292 | 294 | 295 | 296 | 297 | 299 | 300 | 320 | 336 | 360 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| closures | 14 | 1 | 12 | 22 | 16 | 11 | 19 | 4 | 13 | 8 | 7 | 6 | 2 | 19 | 10 | 8 | 12 | 1 | 1 | 1 |

**The parsing has to cope with:**
- verdicts that job scripts cut to 90 characters, so only the name, clause count and "0 zeros" are required;
- the checker's older form "CERTIFIED within ties, lex over N symmetries: NAME, …";
- certificate re-runs (`NAME.k8.cert-run.out`).

A family certified by two sources appears once.

**Version 2** will add the lex-rerun batch logs (`run-sat.sh`), which hold most of the closures: 18,254 logs with
CERTIFIED lines, mostly at 288 and 301–400. Every class needs its isomorphism information: the long282 and 288
classifications are in `../long282/iso/` and `../dedupe-288/`.
