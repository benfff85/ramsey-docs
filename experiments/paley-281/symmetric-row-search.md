# Symmetric-row minimisation of Paley(281) + 1

> **Finished** · 2026-10-30 to 2026-11-02 · [Paley(281) and its neighbourhood](README.md) · [Home](../../README.md)
>
> **In short:** Symmetric-row local search on Paley(281)+1: the 24,927 record stands after tabu, ILS, tempering and census sweeps. No row below 24,927 was found; best non-record row is 24,993.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

`scripts/symmetric_row_min.py` and [`docs/2026-10-30-symmetric-row-record.md`](2026-10-30-record-24927.md).

- `paley281-h7-24927.bits`: **record graph, 24,927 mono K8** (2026-10-30). This is Paley(281) plus vertex 281, whose
  row is invariant under the order-7 multiplier subgroup. Bits are in the DB's edge_data layout.
  sha256 ed1754a2ea6baca3a3ecb4d367bb49e2616207c435b3f27c3356b3fd0e6dbd6f.
- `h7-24927.row`: that row, 281 characters, `1` = red neighbour.
- `graph3334326-25439.bits`: the previous record, from the DB, used as the counting control.
- `hH.jsonl`: one line per tabu restart at subgroup order H (H = 1 is unrestricted), with the count and expanded row.
- `sweep1.sh` / `sweep1.log`: the first sweep over every subgroup order.
- `p281-r7.npz`: the extension CNF cached as numpy arrays. It can be regenerated from
  `results/paley-extension-pilot/p281-r7.cnf`.
- `hHa.jsonl` (e.g. `h8a.jsonl`): rows ANTI-invariant under an order-h group containing non-squares (x_cz = 1 − x_z).
- `exact.jsonl`: proven optima from `symmetric_row_min.py exact H` (pysat RC2Stratified), one line per family.
- `sweep2.sh` / `sweep2.log`: anti families, the non-square-invariant families, and exact optima from the smallest
  family up.
- `single-flips-24927.csv` / `.log`: every single edge flip of the record graph (`target/release/single-flip-check`).
  None improves; 1 is neutral.
- `rowopt-24927.log`: SATLike on the record row (`rowopt_pilot vertex … 281 600`), 439,136 moves, no gain.
- Results so far: [`docs/2026-10-30-symmetric-row-record.md`](2026-10-30-record-24927.md), section "Follow-ups (2026-10-31)".
- `sweep3.sh` / `sweep3.log`: the wtabu sweep (h = 4, 2, 1 random, 1 from the record, 5). Finished 2026-10-31, nothing below 24,927.
- Pair-flip scan of the record: `../pair-scan/record-24927-slack100.log` (0 improving of 392.5M units). Offline fleet descent from it: [`../offline-descent/`](offline-descent.md).
- `sweep4.sh` / `sweep4-A/B/C.log`: iterated local search (`ils`) from the record at h = 1 and 2, and from the h = 5,
  h = 4 and random h = 1 bests. Finished 2026-10-31 08:15Z: nothing below 24,927. Up to 25 random flips always come
  back to the record.
- `h5-25345.row`, `h4-26032.row`, `h1-25545.row`: best rows of those families, used as ILS seeds.
- `h1-25119.row`: **best known row that is not the record** (25,119), from ILS on the h = 5 row. It is 122 bits from
  the record and not an image of it.
- `top-hH.jsonl` (from `symmetric_row_min.py top H K`): the K lowest H-invariant rows, merged into classes of images,
  one recounted row per class.
- The M1 runs random h = 2 restarts in `~/ramsey-sat/rowmin/` (`run-h2.sh`, `lane1-4.log`, one line per restart with
  its row). Stop it with `touch ~/ramsey-sat/rowmin/STOP`.
- `top-h14.jsonl`: the 4,000 lowest order-14 rows in 203 classes. After the record (24,927) come 25,886, 27,006 and
  28,833, then ≥ 29,456.
- `sweep5.sh` / `sweep5-s1.log`, `sweep5-s2.log`: memetic tabu (`wtabu memetic`) at h = 2, the calibration against
  random restarts. Finished 2026-10-31 10:12Z: nothing below 24,927. Seed 2 reached the record after 42k steps and its
  population filled with images of it; seed 1 stuck at 25,409. No better than random restarts at these settings.
- The M1's h = 2 sweep was stopped at 10:23Z after about 2 h (780 restarts, 7 hits of 24,927) (results in the record doc, section "Breadth"). Every
  24,927 it found is the record or its neutral-bit twin; the next basins are 25,409, 25,455, 25,496, ….
- M1 `~/ramsey-sat/rowmin/run-h1.sh` (from 2026-10-31): ILS on the full h = 1 instance (`h1.wcnf`, 281 variables,
  5,979,680 clauses, sha256 `59372859…`) from each seed row in `seeds/`, 4 lanes, one `ils-SEED.log` per seed. The
  first 16 seeds are the deep h = 2 basins (`h2-COUNT-NN.row`, one per class, all recounted). Lanes claim seeds with
  `mkdir claimed/SEED`, so more seeds can be dropped in while it runs. Stop with `touch ~/ramsey-sat/rowmin/STOP1`.
- `sweep6.sh` / `sweep6-A.log`, `sweep6-B.log`: `symmetric_row_min.py census H RESTARTS STEPS SEED TENURE` at
  h = 5, 8, 10, 4, 7 and 8a. Random restarts, merged into classes of images; one `census-hH-sSEED.jsonl` per family
  (count, hits, row, each recounted). These are the next seeds for the h = 1 queue.
- `h1-25021.row`: **best known row that is not the record, 25,021** (2026-10-31). It came from h = 1 ILS on the M1,
  seeded with the h = 5 census class 26,240. It is asymmetric, 105 bits from the record and 45 from 25,119. (The
  "122 bits" given for 25,119 above was wrong: it is 110 bits under z ↦ az + b and 112 under multipliers alone.)
- `m1-h1-ils/`: the M1's h = 1 ILS logs, one `ils-SEED.log` per seed. `bests-from-h2.txt` / `bests-from-h45.txt`
  hold each seed's best row, and `classes-*.txt` is `scripts/row_classes.py` on them (recount, classes of affine
  images, bits from the record and from 25,119). The folder also has copies of `run-h1.sh`, `run-h1f.sh` and
  `subcheck.sh`.
- `../../src/bin/wtabu_flat.rs` (test `scripts/test_wtabu_flat.py`): `wtabu` for one-size, one-target instances, i.e.
  the h = 1 row instance. Its output is identical to `wtabu`'s and it is about 10–12× faster per step. M1
  `~/ramsey-sat/rowmin/run-h1f.sh` (from 11:38Z) uses it: seeds first, random-row chunks
  (`rand-TAG-LANE-CHUNK.log`) when the queue is empty. Stop with `touch ~/ramsey-sat/rowmin/STOP2`.
- `rand-h1.sh` / `rand-h1/`: 100,000-step random-row h = 1 restarts on the M4 (`wtabu_flat.run`, a copy of the
  binary). It was stopped after 3 chunks (`rand-h1/STOP`) in favour of `sweep7.sh`.
- `sweep7.sh` / `sweep7-census.log`, `census-h5-s7.jsonl`, `sweep7-ils-*.log`: the h = 5 region. A short-polish h = 5
  census for more seeds, then ILS from 25,021 (25 and 40 flips) and from 25,119 (25 flips).
- `h1-24993.row`: **best known row that is not the record, 24,993** (2026-10-31, 66 above it). It was found twice: by
  M1 seed `h5r-10` (a random h = 5-invariant row) and by `sweep7` ILS from 25,119. `h1-25082.row`, `h1-25164.row` and
  `h1-25274.row` are the other elites of this "h = 5 region" (13–42 bits from 24,993, 105–111 from the record).
  `m1-h1-ils/bests-h5r-sweep7.txt` ranks every result so far.
- `sweep8.sh` / `sweep8-ils-*.log`: ILS inside the region, from 24,993 (15/25/40 flips) and from the other elites (25 flips).
- `queue-h1.sh WCNF LANES` / `queue/`: the M1's seed queue on the M4 (claim by mkdir in `queue/claimed`, logs
  `queue/ils-*.log`, writes `queue/done` when the queue is empty). It ran the 42 h = 5 census seeds (`h5s-*`, nothing
  below 24,993), then `fam-h7` and `fam-h8a` (random rows from those families) for the family breadth test.
- `m1-h1-ils/ils-c5x-*.log`: the 45 crossover children of the region's elites (17 → 24,993, none lower).
- `m1-h1-ils/fam/`: the family breadth test, 24 random rows each from h = 1 (control), 2, 4, 7, 10, 14 and 8a, run
  through the same h = 1 ILS. `bests.txt` ranks them. `h1-25113.row` is a third funnel's floor (from `fam-h7-00`).
  `h1-25265.row` and `h1-25384.row` are other starts; `sweep9.sh` / `sweep9-ils-*.log` is the deeper ILS from them.
- Large family run (from 13:05Z): M1 `g-h7/h4/h10-NNN` seeds, and in the M4 `queue/` `g-h20/h28-NNN` plus
  `t14-RANK-COUNT` (every non-record class of `top-h14.jsonl`). M4 half finished 15:34Z, nothing below 24,927: `queue/bests-g-t14.txt`
  ranks it. `h1-25008.row` is a new h = 5 region elite (from `g-h20-031`, 19 bits from 24,993).
- `queue/` `e-RANK-hFAMILY-COUNT` (from 15:40Z): one seed per class of every row of the small families (h = 28, 35,
  70, 140, 40a, 56a, 280a, 40, 56, 280; 310 classes), from `../../scripts/family_seeds.py`
  (test `scripts/test_family_seeds.py`).
- `queue/bests-e.txt`: the small-family seeds' bests (finished 17:54Z: the record ×2, nothing new). `m1-h1-ils/g/`:
  the M1's 400 `g-h7/h4/h10` logs and `bests.txt` (finished 17:06Z: the record ×2, nothing new).
- `pattern-rows.jsonl` (`../../scripts/pattern_rows.py`, test `scripts/test_pattern_rows.py`): rows that are functions of
  Paley adjacency to a random core set T. The optimum is a copy of one vertex's row (31,360). A dead end.
- `mixed-census.log` (`../../scripts/mixed_rows.py`, test `scripts/test_mixed_rows.py`): families with order a on the
  residues and order b on the non-residues. Poor: each family's best is a symmetric row it contains, or worse.
- `../../scripts/projection_seeds.py` (test `scripts/test_projection_seeds.py`): majority-vote projections of a deep
  row's nearest images onto another family. A dead end, because a deep row is near only one symmetry (doc table).
- `../../scripts/cross_seeds.py` (test `scripts/test_cross_seeds.py`): crossover and path seeds between funnels,
  `queue/ils-x-*.log` on the M4 and `ils-x-*.log` on the M1. Children return to the nearer parent.
- `long-h1.sh` / `long-h1/L-N.log`: 400-restart ILS from fully random rows (10× the control's budget). L-4 reached
  the 24,993 class at restart 280, so deep funnels do not need a symmetric start (finished 18:47Z).
- `queue-h1n.sh WCNF LANES RESTARTS QDIR` / `lqueue/`: `queue-h1.sh` with the restart count and queue directory as
  arguments. `lqueue/seeds/A-NN-COUNT-SOURCE.row` are the 48 lowest mid-level endpoints of the earlier 40-restart runs,
  continued to 400 restarts. The M1 runs 40 random rows the same way (`~/ramsey-sat/rowmin/queue-h1n-m1.sh`, `lqueue/`).
  Results (10-31/11-01): deep results are only the record (A-37, and random B-03), 24,993 and 25,021, all exact known
  classes; nothing below 24,927. The M1 queue was restarted 11-01 after a reboot (B-12 to B-15 partial).
- `m1-h1-ils/lqueue2/`: the M1's 100 further random rows (C-000 … C-099, 400 restarts), with `ranking.txt` and the
  classified `top16.txt`. Two reached the record; nothing went lower.
- `deep-ils.sh WCNF LANES QDIR` / `deep/`: improvement-only ILS, lines "NAME ROW KICK RESTARTS" of `QDIR/jobs.txt`
  (each restart kicks the best so far). `deep/jobs.txt`: record, 24,993 and 25,021, 2,000 restarts, kicks 10–50.
  M1 copy `~/ramsey-sat/rowmin/deep-ils-m1.sh`, `deep/`: 25,113 (kicks 15, 35), record (100), 24,993 (70).
- `h10top.sh PARTDIR OUTDIR LANES TOP` / `h10top/`: exhaustive h = 10 enumeration in 32 parts
  (`scripts/split_wcnf.py`, parts of 2^24 rows in `h10parts/`, regenerable), `wexhaust PART 2000` per part. The h = 1
  instance used by the queue scripts is kept at `wcnf/h1.wcnf` (sha256 59372859…; also on the M1).
  Merge with `scripts/top_parts.py 10 5 results/symmetric-row-min/h10top 2000` → `top-h10.jsonl` (renamed
  `top-h10-2000.jsonl`; `h10top20k/` → `top-h10-20000.jsonl`). Polish: `t10q/` (40 restarts per class, ranks 0–72) and `t10b/` (ranks 73–718 of the 719 classes in `top-h10-20000.jsonl`).
  `t10b/` finished 2026-11-02 07:40Z: `ranking-all.txt` (all 646 ends), `top.txt` + `classes.txt` (the 14 ends at
  or below 25,232). The record from t10-542; nothing below it.
- `pt/` (2026-11-02): parallel tempering (`src/bin/wpt.rs`, tests `scripts/test_wpt.py`) on `wcnf/h1.wcnf`. `cal1.log`, `cal2.log` (ladder calibration), `long1.log` (40,000 sweeps). `wpt.run` is the copy the runs use, so `target/release/wpt` can be rebuilt. `pq-m4-s5.log`, `pq-m1-s6.log`: tempering with a tabu quench every 500 sweeps; both reached the record from a random row (sweeps 18,500 and 7,000) and stayed in its funnel 85% of the time after; `quench-rows.txt` / `quench-classes.txt` hold all 160 quench floors and their classes. Nothing below 24,927.
- `core-rowopt/` (2026-11-02): SATLike re-optimisation of one Paley vertex's full row on the record graph (`rowopt_pilot vertex`), one vertex per orbit of the order-14 group (21 vertices, 300 s each): `lane1–3.log`, 0 of 21 improve. `flip-A-B.bits` / `.log`: the record with one cheap core edge flipped, then row 281 re-optimised (600 s). Every core flip creates exactly 784 core-only K8s, and the row gains nothing back.
