# Pair-move hoist: shipped kernel speedup and downstream fixes

> **Finished** · 2026-07-25 · [Working notes, 2026](README.md) · [Home](../../README.md)
>
> **In short:** Pair-move hoist, deployed 2026-07-25, gives about 13.5x per worker and cuts stage cadence from 186s to 23s. Full-stage replay over all 392M units showed zero mismatches.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

Proposal `ramsey-mw/docs/investigations/pair-move-hoist-proposal.md`; measured review in
`pair-move-hoist-review.md` (mw commit ffc89c9). **SHIPPED + DEPLOYED 2026-07-25** to the m4-max
fleet (worker commits cb1269b, 9fd8e6b; compose c732f75).

Implementation: `ramsey-worker-rust/src/hoist.rs`. `created = (C_b − X) + (D_r − Y)`; when the
cross pairs are MIXED both corrections provably vanish (86.3% of the space, exact over all 392M
pairs, flat across enumeration order). Correction needs no traversal AND no graph mutation — seed
the 3–4 forced vertices, count extensions; the pretended edge's endpoints are in the seed set and
cleared from P, so base adjacency is used unchanged.

**Tables are LAZILY memoised, not precomputed** — a precomputed table costs ~6 s/stage, fine in a
wall but ruinous mid-descent where stages advance in ~1 s. `HOIST_MIN_STAGE_UNITS` (1M) additionally
gates on EVALUATED units (not claimed): a fill is an UNCAPPED traversal (~7x an aborted one) that
only repays after ~19,810×7 uses. Counting evaluated units makes the gate regime-independent.
Kill switch `HOIST_ENABLED=false`.

**THE TRAP (cost me a live investigation): shared-vertex pairs.** The proposal's §2 pseudocode is
WRONG — the four {r-endpoint,b-endpoint} products do NOT degenerate to the one real cross pair. One
is a self-loop, another collapses onto r or b, so both all_red and all_blue read false and every
such pair is called MIXED with its correction silently dropped. 1.4% of the space, off by up to
+182 cliques. `cross_pairs()` excludes them explicitly.

**Validation:** full-stage replay over ALL 392,495,529 units of a real stage — 0 mismatches,
identical stream hashes; same on graph 8644 and on the live descent graph (33M of 40M bound-skipped).
Unit tests cover EVERY pair of 4 small graphs. Live end-to-end: adopted graph 60286 recounted
independently at 26,222 == DB value. Harness: `single-flip-check/src/bin/hoist_equiv_replay.rs`
(+ `pair_hoist_check.rs` for verify/fastpath/bench/profile/integrate/precompute).

**KEY OPS LESSON — the kernel win was invisible until the batch size was raised.** The worker makes
a fleet active-stage HTTP call EVERY cycle, measured 20–28 ms; plus three Redis round trips, ~22 ms
fixed per cycle. At 2500 units/batch that was 97% of the cycle, so the 29x kernel gain showed as
~1.4x. **Batching is now ADAPTIVE** (`next_fetch_size`, worker 018513d): targets ~200 ms of measured
work per cycle, 4x max growth per step; WORK_UNIT_FETCH_COUNT (25000) is the FLOOR and the reset
value on a stage change. Live: 25–42k while unhoisted (keeps stage-change reaction ~200 ms during
warmup and descents), ~740k in ~225 ms once hoisted = **3.29M units/s/worker** (+18% over fixed
250k, 2.44x over fixed 50k). HOIST_MIN_STAGE_UNITS lowered 1M → 250k (break-even is ~19,810x7).
Per-worker throughput is the trustworthy metric — stage cadence is too noisy to A/B (it varies with
whether the search is descending or walling).

**Redis-sharing the hoist table was ANALYSED AND REJECTED** (2026-07-25): the lazy fills already run
in PARALLEL across 14 workers (~3.2 s wall), whereas a single elected builder must build all 39,621
entries serially (~5.9 s) — strictly worse in wall-clock. A *sharded* build (each worker builds
1/14, publish + merge) would cut warmup ~4.25 s → ~1.5 s, worth ~20% of a sweep, but it puts the
correctness-critical table behind merge/partial-failure logic. Not done; revisit only if warmup
becomes the dominant cost.

Never benchmark this with a single window: cost is front-loaded 38x by the cardinality-descending
enumeration (159 µs/unit at the head, 4.2 in the tail), and three windows gave 6.8x / 17x / 363x.

**DOWNSTREAM FIXES the hoist forced (2026-07-25).** Making the kernel ~24x faster moved every
bottleneck; each was measured, not guessed:
- `stage` table had NO index beyond its PK, so the fleet active-stage lookup (every worker, every
  cycle) was a 64k-row full scan: 11.8 ms -> 0.135 ms with `(campaign_id,status)` +
  `(campaign_id,stage_id)`. Endpoint 25-43 ms -> 1.2-2.1 ms. DDL updated in all 3 schemas.
- mw caches the active-stage resolution 250 ms, evicting on update/setStatus so pause/repoint stay
  instant; controller resolves BEFORE the existence check (that check was an uncached query on
  every hot-path call).
- JDBC: added `useLocalSessionState`/`cacheServerConfiguration`; pool 20 -> 30 (Max_used_connections
  had hit 21). DB statements 204/s -> 105/s; MySQL CPU 44% -> ~18%.
- UI refetched the ENTIRE progression (8.1 MB, 54k points) on EVERY stage advance (~1.6/s in a
  descent) = ~13 MB/s. Now `?sinceStageId` + ProgressionCache: 8.56 MB/294 ms -> 2 bytes/9 ms.
- Throughput sampler re-baselined to 0.0 on every stage change, so it read ~60k u/s for a fleet
  doing 4.2M. Workers now keep `processed_total:{campaignId}` (never reset, pipelined with the
  per-stage incr); sampler differences that. Verified 0.08% against ground truth.
- units/sec chart y-axis clipped its leading digit once values passed 8 digits; ticks now compact.

**STILL OPEN (measured, not done):** `MAX_INCREMENTAL_FLIPS=2` is far too low — `apply_edge_flip`
is 0.82 ms vs `build_counts_only` 509 ms, and workers routinely skip >2 stages during a descent,
forcing the full rebuild. Raise to ~16. Also `create_enumerator` costs 16.18 ms per stage per
worker (incrementalizable), and the `graph` table grows ~6 GB/day at descent stage rates.

M1 fleet PAUSED 2026-07-25 (campaign-10 mapping kept) — the owner applying the new image manually;
`POST /api/ramsey/fleets/m1/resume` brings it back. See [[project_throughput_best_novel]].
