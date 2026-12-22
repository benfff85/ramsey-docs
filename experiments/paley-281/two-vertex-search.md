# Paley(281) − 0 + two vertices, symmetric rows

> **Finished** · 2026-10-30 to 2026-11-02 · [Paley(281) and its neighbourhood](README.md) · [Home](../../README.md)
>
> **In short:** Two-vertex extension of Paley(281)-0 with symmetric rows: every search restart ended with the second vertex equal to the Paley row (QR). Nothing below the 24,927 record was found.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

`scripts/two_vertex_min.py` (tests: `scripts/test_two_vertex_min.py`). Results and discussion are in
[`docs/2026-10-30-symmetric-row-record.md`](2026-10-30-record-24927.md), section "New family".

- `hH.jsonl`: one line per tabu restart. It holds the count, both rows (`x`, `y`: 280 characters over core vertices
  1..280, `1` = red), the x–y edge `e`, and whether x equals vertex 0's row (QR).
- `exact.jsonl`: proven optima (`exact H`, RC2).
- `hH-COUNT-*.bits`: any graph below 24,927, in edge_data layout. Vertex 0 = x, 1..280 = core, 281 = y, so a graph
  with x = QR is literally the Paley + 1 graph.
- `sweep1.sh` / `sweep1.log`: subgroup orders 140 down to 7.
- `sweep2.sh` / `sweep2.log`: the wtabu sweep (h = 35 down to 4). Finished 2026-10-31 04:29Z, nothing below 24,927.
- `h2-from-record-s61.log` (2026-10-31): h = 2 (281 variables, 15.8M clauses), 6 tabu restarts of 3,000 steps from the
  24,927 record. All stay at 24,927 with x = QR.
- `wcnf/tv2.wcnf` (2026-11-02): h = 2 as a WCNF (`scripts/two_vertex_wcnf.py 2 …`), 281 variables, 15,799,070
  mixed-size clauses, sha256 `dd6e6941…`; `wcnf/tv2-record.row` is the record as a start (count 24,927).
- `tv2q/seeds/` and `queue-tv2-m1.sh`: the M1 ILS queue on tv2.wcnf (record, 16 h = 2 classes, 16 random).
  Stopped 2026-11-02 after 5 jobs: every restart ended with x = QR, even from random starts, so local search in
  this family is the Paley + 1 search. Logs of the finished jobs: `tv2q/ils-*.log`.
