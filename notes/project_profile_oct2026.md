---
name: project-profile-oct2026
description: "Fleet profile 2026-10-08 — NOT compute-bound (45% CPU idle, GPU 53%, 0% iowait); coordination/turnover-bound. Two worker-code fixes identified (per-cycle mw HTTP poll; 25 ms un-wakeable idle sleep). +2 GPU workers measured +5%, +2 Docker ~0"
metadata:
  node_type: memory
  type: project
  originSessionId: 52edb173-8eef-47b8-8b55-55b956d495e6
  modified: 2026-10-08T01:54:09.467Z
---

**Profile 2026-10-08 ~01:00–01:53Z** (6 Docker + 10 GPU workers, campaign 10, ~7.1 stages/s,
~2,770 M u/s):

- **Host:** 45% CPU idle, load avg ~10/16, GPU Device Utilization 53%.
- **I/O:** disk ~0.5 MB/s; the OrbStack VM showed 0% iowait and 74% idle. Memory 52% free.
- **Workers:**
  - Docker workers: ~52% CPU each, but they report 72% busy and 27% idle, and 99% of the idle is
    "work-exhausted", i.e. waiting for the next stage.
  - Native GPU worker main thread (macOS `sample`, idle frames excluded): 32% compute,
    8% `MTLCommandBuffer waitUntilCompleted`, 60% parked in tokio (network round trips plus sleeps).
- **CPU hot spots inside compute (native):**
  - `separable::add_slow_blue_edges_induced_by`, the row selector's per-row scan: 45%
  - inlined cycle code: 13%
  - `count_dense`, the BK kernel: 12%
  - `hoist::cross_pairs`: 5%; `count_through_seeds`: 4%; `carry_forward`: 3%
  - per-stage setup in total: ~5%
- **The bottleneck MOVED again: from compute to stage turnover and coordination.** Stages are
  ~141 ms, and the QM advance is 9 ms median.

**Two concrete worker-code causes (not yet fixed):**
1. **[SHIPPED worker#136, 2026-10-08 02:10Z]** **Each cycle called the mw `GET /fleets/{p}/active-stage`** (`get_or_fetch_stage_id`, fleet mode
   re-resolves every cycle).
   - ~87 cycles/s per worker, so ~1,300 req/s fleet-wide, which is the mw's 17% CPU.
   - Each call is ~1.3 ms, ~11% of worker wall time; batches are only ~8 ms now.
   - Fix idea: trust the `stage_advanced` announcement and re-resolve with the mw on a timer
     (~0.5–1 s) for repoints and pauses.
2. **[SHIPPED worker#137, 2026-10-08 02:32Z]** **An exhausted worker slept a fixed 25 ms** (`TRANSIENT_RETRY_MILLIS`). `StageAnnouncements` is a
   bare AtomicI64 with no Notify, so an announcement can't wake the sleep. Average overshoot is
   ~12.5 ms of a ~141 ms stage, an upper bound of ~+8%. Fix: `tokio::select!` on sleep vs a
   `Notify` set in `StageAnnouncements::set`.

**Worker-count A/B** (5-min windows, 2-min warm-up, A/B1/B2/A, no kicks, A1→A2 drift +0.8%):

| Config | Stages/s | Change |
|---|---|---|
| 6 Docker + 10 GPU (A1 / A2) | 7.07 / 7.13 | baseline |
| +2 Docker (8 + 10) | 7.19 | +1.3%, noise |
| **+2 GPU (6 + 12)** | 7.46 | **+4.9%** (single pair) |

- Adding Docker workers cut each Docker worker's rate by 11% (205 → 183 M u/s): they split the same
  work. GPU workers add real capacity; why Docker doesn't is not established.
- Temporary extra GPU workers: run `./target/release/ramsey-worker-rust` with the `gpu-fleet.sh`
  env vars. The permanent count is `GPU_WORKERS` in `scripts/gpu-fleet.sh` (default 10, launchd).

Related: [[project_incremental_carry]] (the old "16 workers = cores" rule is superseded),
[[feedback_perf_measurement]], [[project_jdbc_chatter]].

**Fix #1 result (worker#136; native binary backup is
`~/Ramsey/Backups/2026-10-08-worker-native/ramsey-worker-rust.pre-fleet-cache`, sha 374cc88c):**

| | Before | After, warmed |
|---|---|---|
| mw CPU | 19% | **4%** |
| Host CPU idle | 45% | 50% (~0.8 core freed) |
| Stages/s | 7.16 | 7.11 (noise) |
| Docker worker rate | 207 M u/s | 207 M u/s |
| Docker worker idle | 27% | 29% |

- Pause took effect in 0.38 s.
- A window only 90 s after a restart read −3.5%. That was cold hoist tables; wait ≥4 min.
- **No stage-rate gain:** the freed worker time turned into more idle at stage boundaries, which
  confirms the fleet is turnover-bound. Fix #2 (wake on announcement) attacks the idle directly.
  There is also now more CPU headroom for extra GPU workers.

**Fix #2 result (worker#137; native backup `…/2026-10-08-worker-native/ramsey-worker-rust.pre-wake`, sha b136a2f5):**
4-min windows with a full 4-min warm-up discarded, no kicks:

| | #136 | #137 |
|---|---|---|
| Stages/s | 6.98 | 7.09 (+1.6%, within noise) |
| Throughput | 2,713 M u/s | 2,764 M u/s (+1.9%) |
| Docker worker idle | 29% | 25% |
| mw CPU | 4% | 4% (no spin) |

- Pause took effect in 0.40 s.
- The work split shifted: Docker workers dropped to 176 M u/s each, and native workers took
  correspondingly more.
- **Conclusion: both coordination fixes are real at the worker level but below the fleet-level
  noise floor.** The remaining turnover is the QM advance (~9 ms), the tail (the slowest in-flight
  batch must report before exhaustion), and per-stage setup.
- The measured lever left is +2 GPU workers (+4.9%).
- Minor finding: "Stage config not found in Redis" happens ~5–6 times per 12 min fleet-wide, the
  same before and after (counted in Loki). Each sends the worker to the Err branch and costs a
  1 s poll sleep, ~0.1% of capacity.
- Loki query API: `http://localhost:35001/loki/api/v1/query` (published port; the container has
  no wget).

**GPU worker sweep, 2026-10-08 02:46–04:20Z → DEPLOYED 16 (worker#138, `GPU_WORKERS` default in
`scripts/gpu-fleet.sh`).**

| GPU workers (+6 Docker) | Stages/s |
|---|---|
| 10 | 6.98, 7.07, 6.96 |
| 12 | 7.41 |
| 14 | 7.64 |
| 16 | 7.83; **7.84 back-to-back with 10, both via the launch agent: +12.6%** |
| 18 | 7.77 |
| 20 | 7.99 / 8.00 / 7.82 |

- The knee is 16; 18–20 add less than noise.
- Host CPU idle goes from 52% to 36% across the sweep while the GPU stays ~50%.
- Per Docker worker the rate falls as natives take more of the work (178 → 141 M u/s).
- **Unexplained anomaly:** the first two windows after switching to 16 (03:50 and 03:56) read
  6.93 and 7.16, i.e. 10-worker levels.
  - Ruled out: launchd priority (ProcessType Interactive, nice 0), env (identical), thermal
    (no warnings), power (AC, High Power), launch method (shell-started and launchd workers
    both use ~27–30% CPU).
  - A clean back-to-back via launchd 15 min later reproduced +12.6%.
  - Treat single 4-min windows as ±10% outliers sometimes. Confirm any decision with an
    adjacent pair under identical launch conditions.
- **Script gotcha:** macOS `/bin/bash` is 3.2, so `${arr[-1]}` silently fails. A sweep "drop
  workers" step did nothing, and two windows ran at 20 instead of 16/10. Check the per-window
  worker count in the output.
- Temporary count change: `launchctl setenv GPU_WORKERS N` + `kickstart -k`, then
  `launchctl unsetenv`.
