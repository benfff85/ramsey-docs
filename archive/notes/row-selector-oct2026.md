# Row selector and GPU workers: +108% campaign-10 throughput

> **Finished** · 2026-10-03 to 2026-10-06 · [Working notes, 2026](README.md) · [Home](../../README.md)
>
> **In short:** Exact row selector and GPU switches merged 2026-10-03. Campaign-10 A/B gave +108% (644 to 1342 M units/s), selector +116%; defaults now on, 154 graphs audited clean.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

Worker PR **#130**, **MERGED and DEPLOYED 2026-10-03** (merge 34bdd60; #129 superseded because CI only
runs on `feature/**`). The native fleet runs `target/release` built from develop 34bdd60, and the
6 Docker workers run the CI `:develop` image. The mw docs PR #208 (review Part 15, compose scale 6)
was still open.

- **Four switches, all default ON in both code and `scripts/gpu-fleet.sh`:** `GPU_BUCKETING`,
  `GPU_DENSE64`, `HOIST_GPU_CHUNK=65536`, and `ROW_SELECTOR` (new kill switch). Only an explicit
  `false`/`0` disables one. Defaults are on because the Oct 1 reboot restarted the supervisor with no
  env and the old script defaults were false.
- **Row selector** (`src/separable.rs`): exact by construction. Mixed pairs score exactly
  `base + Δr + Δb`; all-red/all-blue/shared-vertex pairs use lower bounds; insertion is strict
  `<` and the threshold only tightens. On campaign 10 it retires ~99.9% of pair units. It applies
  whenever `PUBLISH_RESULTS=false`, which includes the Docker workers. **Docker image A/B: +21.7% fleet
  (1258 → 1530 M u/s), per Docker worker 27 → 109 M u/s; both halves agree.** A notebook audit of
  the Docker-produced graphs ran too.
- **A/B, campaign 10, mirrored, m1 paused, `processed_total:10`, basin-only intervals:**
  - all on vs pre-selector build: **644.5 → 1341.6 M u/s (+108%)**, stages 1.84 → 3.49/s;
  - selector +116%;
  - inside the selector config, dense-64 +6.6% and the whole GPU set +4.1% (below the ~5–8%
    between-block spread; positive in both halves);
  - bucketing not resolvable;
  - **without the selector the GPU set is worth nothing on campaign 10.**
- **Correctness:** brute-force oracle test (2.47M decisions), legacy evaluator rejects all retired
  pairs on three campaign-10 graphs, Metal == CPU, mutations caught, and **154 DB graphs recounted
  with the notebook cell: 0 mismatches**.
- **Next bottleneck:** native workers are 45% idle (was 27%), and 99% of idle cycles are
  work-exhausted. "Work-exhausted" means every unit is CLAIMED (stragglers may still be running), so
  the idle is the stage tail plus QM turnover plus the cold start, not only the gap between stages.
  My #114 closing comment wrongly said a taper could not help. Batches cap at 4M units (~19 ms with
  the selector), so straggler tail is a small share; the cold start below is the bigger lead.

Harness + analysis scripts lived in the session scratchpad (`ab.py`, `ab_analyze.py`, `audit.py`);
the method is in review Part 15. Related: [[project_incremental_carry]],
[[feedback_perf_measurement]], [[project_codex_offline_sat_sep2026]].

- **Known inconsistency, not fixed:** native workers log "top-10" because `gpu-fleet.sh` does not set
  `TOP_RESULTS_COUNT` (worker default 10), while the Docker workers and the QM use 50. The best
  result is never trimmed, so adoption is unaffected, but the threshold the two sides prune against
  differs. All A/B arms had it. Aligning it is a behaviour change: measure before and after.
- **Stage cold start, fixed in worker PR #131 (`HOIST_EARLY_ENGAGE`, default on), 2026-10-03.**
  - The profile showed the seeded kernel at 11.4% of wall time (~30% of busy time): the [0, 50k)
    region every stage evaluated unhoisted.
  - The fix engages the hoist at unit 0 when the stage was derived from a tabled parent, and resumes
    the previous batch size instead of the 2,000 floor.
  - Two mirrored A/Bs: **+9.8% pooled**, all 4 pairs ≥ 0 (clean run +12.8%); stage active phase
    −13–15%.
  - Audit of 110 graphs: 0 mismatches. `tests/early_engage_singles.rs` checks all 39,621 carried
    singles against fresh counts.
- Settle window: 44% of stages end on improvement at a median of 209 ms (the 200 ms settle);
  exhaustive stages take a median of 247 ms. Lengthening settle past a full sweep is now cheap, but
  it is a trajectory change: judge on floor per kick cycle.
- **Production audit 2026-10-06 (campaign 10, ~4.6 stages/s):** 45 recent stage graphs recounted with
  the notebook cell, 0 mismatches. That covered 41 basin graphs, 4 mid-descent graphs (128K–388K
  cliques) and the newest stage. Of the last 3,000 stages, every step from the previous base was a
  legitimate 1-edge (586) or 2-edge (2,413) move, with 3,000 distinct graphs and no revisits. Script:
  scratchpad `audit_campaign10.py`; the method is reusable.
- **Best-move spot check 2026-10-06:** 3 live stages that ended by exhaustion (4668411, 4668415,
  4668416) were re-enumerated with the selector OFF (legacy bounded evaluator, all 392M moves).
  - In each, the adopted move appears at exactly the adopted count and reproduces the next stage's
    graph bit-for-bit.
  - Every strictly better move (22, 17 and 23 of them) is already in `processed_graph_hashes`, so
    novelty filtering correctly excluded it.
  - All adopted and better moves touch vertex 281 (the frozen core).
  - No missed moves. Tools: scratchpad `spot_check_best_move.py` plus `live_stage_best_moves.rs`
    (an integration test; copy into ramsey-worker-rust/tests/ to run).
