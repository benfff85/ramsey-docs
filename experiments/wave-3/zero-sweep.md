# Zero sweeps with CaDiCaL's `sat` configuration (2026-12-10)

> **Finished** · 2026-12-10 · [Wave 3: the main search at 282–286](README.md) · [Home](../../README.md)
>
> **In short:** Zero-search sweeps of 19,461 open families with CaDiCaL's sat configuration (12-10) found 0 zeros; 518 refuted families certified as closures.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

**Why.** Every open family here was searched for zeros only with CaDiCaL's default configuration. Zero-finding
depends on the configuration, and neither one dominates:
- **Paley(281)** (`results/solver-ab/fam/z281_h4_0_r0..r2`, lex 256): `sat` found the zero in all three labellings in
  0.2–0.6 CPU-s. The default took 1.3 s and 106 s, and missed it within 900 s on r2.
- **Five circulants with known zeros at 180–217** (`results/recall-circulants/mult`): both configurations found every
  zero, and the default was faster (0.00–2.35 s against 0.01–24 s).

So a short `sat` pass is the missing half of a portfolio ([`docs/journal/03-insights.md`](../../journal/03-insights.md) §21).

**How.** `sweep.py LIST OUTDIR JOBS CAP`:
- **Settings:** production binary `perm_sat_up-20261207D`, lex 256, `PERM_UP_CONFIG=sat`, CAP seconds of wall time
  per family, stopping at the first zero.
- **Outputs:** results in `OUTDIR/results.jsonl` (resumable); any zero in `OUTDIR/ZEROS.txt` and printed as `ZERO`,
  to be checked with the four counters before anything else.
- **Completes:** UNSAT within the cap. They are certified with `scripts/check_perm_cert.py` (`OUTDIR/certified/`)
  before they count.

| sweep | families | cap | result |
|---|---|---|---|
| `w3-282-286` | all 1,756 open wave-3 families at 282–286 | 20 s, 6 jobs | done 06:46Z: 0 zeros, 1,754 timeouts; 2 refuted, both CERTIFIED (below) |
| `g288-timeouts` | the 3,977 open g288 coset families (120 s lex timeouts) | 10 s, 4 jobs | done 15:27Z: **0 zeros**; 1 refuted (CERTIFIED), 3,976 timeouts |
| `g288-timeouts-2` | the 157 coset timeouts from the rerun's last batches | 10 s, 4 jobs | done 15:34Z: 0 zeros, 0 refuted |
| `cay288-timeouts` | the 5,643 Cayley 288 timeouts of the lex rerun so far | 10 s, 4 jobs | done 19:32Z: **0 zeros**; 2 refuted |
| `big282` | 6 hard 282-level families: z282_h4_p95, g282_s2_6_1_m94, semi28x5i, semi35x4i, semi47x3, semi47x3i | 900 s | 0 zeros |
| `w3-287-300` | the 7,921 open wave-3 families at 287–300 | 10 s, 2 jobs, then 4 from 07:5xZ | done 12:36Z: **0 zeros**; 513 refuted (certified by `certloop.sh`), 7,332 timeouts, 76 skipped as already closed |

**Closures it produced:**
- y104_104-52-26-26-26-26-26_a23 (286): CERTIFIED, lrat-check, lex over 256 symmetries.
- y104_104-52-52-26-26-26_a23 (286): CERTIFIED, lrat-check, lex over 96 symmetries.

Their `.check` files are in `w3-282-286/certified/`, where the ledger tools pick them up.

**Next:** the timeouts of the g288 coset and Cayley 288 lex reruns, once their default passes finish.

**The 287–300 sweep closes families as well (12-10 07:5xZ).**
- About 6% of these families, all timeouts at 300 s under the default, are refuted by `sat` within 10 s.
- `certify.py OUTDIR` certifies each one. It runs in every `bookkeep.sh` pass, before restriction.
- Restriction then closes their siblings that have more fixed points: the first 52 certified brought 60 more, and the
  restriction total went from 699 to 759.
- **Per CPU-hour,** that is about 100 closures, against under 1 for the 282 cube trees. These are 287–300 families, so
  the sweep stays a small slice (4 jobs).

**12-10 10:1xZ: skip what restriction has already closed.**
- **The waste:** the sweep works up by n, so from 289 on it re-proved siblings that restriction had already closed
  using its own certified 287/288 families. The certifier then spent time on them too, and a bookkeeping pass grew to
  30+ minutes.
- **`sweep.py`** now reloads [`results/ledger/implied-fixedpoint-all.tsv`](../../ledgers/implied-fixedpoint-all.tsv) every 100 families and records those it skips
  as status `implied`.
- **`certify.py`** skips them as well (backups `.bak-20261210-preskip`).
- **Certification now runs in `certloop.sh`,** every 10 minutes in the background, and no longer inside `bookkeep.sh`.

**First round complete (12-10 19:32Z): 19,461 open families swept with `sat`, and 0 zeros.**
- The families: wave 3 at 282–286 (1,756), the six hard 282-level families, wave 3 at 287–300 (7,921), the g288
  cosets (4,134) and Cayley 288 (5,643).
- 518 were refuted and certified as closures.
- **Still to sweep:** the Cayley 288 timeouts of the batches still running, after the default pass ends (about 12-12).
