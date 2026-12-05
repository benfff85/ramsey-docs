# Cayley families of orders 301–400, at most 40 parts (2026-11-20)

A K8-free colouring of K_n for any n ≥ 283 beats R(8,8) ≥ 282. The Cayley screen covered orders 281–300 only.
Here: every group of order 301–400 except 384 (20,169 groups), `scripts/gap_cayley_families.g` unchanged with
MLO = 1, MHI = 40 (the cyclic `<phi, inversion>` partitions, one per Aut-class of phi, symmetries from its
centraliser). Few parts means a large group, which is where the known islands sit, and these solve fast.

- `export.sh` → `cNNN.txt`, `export.log` (times per order; order 400: 7,560 families in 215 s; 320 slowest).
- 39,826 families without order 320 (m 1–10: 1,155; 11–20: 6,372; 21–30: 12,055; 31–40: 20,244), in
  `run1/bNNNN.txt`, 200 per batch by part count. `run-batches.sh` + `run-sat.sh`, `perm_sat_up-20261112h`, 60 s,
  every complete certified. Lanes from `results/coset-families/fill-lanes3.sh` (stage 2), plus one 1-job lane
  started by hand (`run-cay301-lane1.log`).
- Order 320 (10,703 families, 2,838 s to export): `run1/b0200`–`b0253`. In all 50,529 families.
- **Result (13:00Z): all 50,529 complete and CERTIFIED, 0 timeouts, 0 zeros.**

## 41 to 60 parts (2026-11-20)

- `export-m41-60.sh` (MLO = 41, MHI = 60, one GAP at a time, nice 15) → `m41-60/cNNN.txt`, `export-m41-60.log`, no
  GAP errors. **180,668 families**, 149,036 of them at orders 320–329 (mostly 320), 6,423 at order 400. `run2/`:
  904 batches of 200, by part count.
- Sample (`sample-run2/`, 8 families across the batches, 60 s): all 8 complete and CERTIFIED in 0.02–0.28 s.
- Queue entry `cay301b` (60 s, no lane cap), ahead of the degree-288 sub-families.
- **Result (done 2026-11-20 ~20:50Z, 4 lanes from 16:58Z): 180,668 families, 180,471 complete and CERTIFIED, 197
  timeouts at 60 s, 0 zeros.**

## 61 to 80 parts (2026-11-21)

- `export-m61-80.sh` (the same with MLO = 61, MHI = 80; its header comment misnamed run2 as run3, fixed after the
  run) → `m61-80/cNNN.txt`, `export-m61-80.log` (no GAP errors). Started 01:40Z, done ~03:15Z. **364,011 families**
  (m 61–80, odd m about 3× the even ones; order 320 most of them, 9,124 at order 400). `run3/`: 1,821 batches of 200,
  by part count.
- Sample (`sample-run3/`, 12 families at m 61, 62, 63, …, 79, 80, 60 s): all 12 complete and CERTIFIED, 0.0 core-h.
- Queue entry `cay301c` (60 s, no lane cap) after `cay301b`. All 8 lanes were busy, so one of the 3 w3sub lanes was
  retired after its batch (`results/coset-families/retire-w3sub-lane310.sh`) and w3sub capped at 2 lanes.
- Progress 09:45Z: 885 of 1,821 batches done (176,800 families: 176,627 complete and CERTIFIED, 173 timeouts at
  60 s, 0 zeros). Finished batches are gzipped (`bNNNN.txt.gz`).

## 81 to 100 parts (2026-11-21)

- `export-m81-100.sh` (MLO = 81, MHI = 100, one GAP at a time, nice 15) → `m81-100/cNNN.txt`,
  `export-m81-100.log`; then `run4/`, batches of 200 by part count. Started 09:46Z.
- Export done ~10:50Z: **133,843 families**, 670 batches in `run4/` (m 81–100). Sample (`sample-run4/`, 12 families
  at m 81–100, 60 s): 10 complete and CERTIFIED, 2 timeouts (m 95, m 100), 0 zeros. Queue entry `cay301d` (60 s,
  no lane cap) after `cay301c`.
