---
name: project-graph-delta-lineage
description: "Graph delta-lineage (parent+flips+hash instead of 40 KB edge_data per graph). DONE 2026-10-07: GRAPH_STORAGE_MODE=DELTA live since 16:30Z, review fix pass deployed 17:09Z. Deferred: reclaim ALTER, next-day verify, 10 minors. Fallback ladder + measured numbers"
metadata:
  node_type: memory
  type: project
  originSessionId: 52edb173-8eef-47b8-8b55-55b956d495e6
  modified: 2026-10-07T17:13:41.036Z
---

**Plan:** `ramsey/docs/superpowers/plans/2026-10-07-graph-delta-lineage.md`. Executed natively. The
plan workspace was deleted at close-out; the ledger (every ruling, measurement and fix) is archived at
`~/Ramsey/Backups/2026-10-07-pre-delta-lineage/rollout-ledger.md`.

**Live (2026-10-07):**
- QM `GRAPH_STORAGE_MODE=DELTA`, `GRAPH_CHECKPOINT_INTERVAL=1000` (compose). Ordinary graphs store
  only `parent_graph_id`, `flipped_edges`, `graph_hash`, `lineage_depth`. Snapshots (depth 0, full
  bits) are written for: base without lineage, every 1,000 hops, a new incumbent, an unknown
  incumbent (e.g. right after a QM restart, until the first history read completes), kicks, SA.
- mw rebuilds on GET (`?reconstruct=stored` default, `none`, `force`) and refuses (409) on a broken
  chain OR rebuilt bits not matching `graph_hash`. `PUT /graphs/{id}/materialize` persists bits.
- PRs: mw #215 #217 #218 #219 #220 #221; qm #92 #93.
- Soak: SHADOW 6 h (the owner shortened from 24 h), verify-lineage 10,000 rows, 0 mismatches.
- Stage rate: baseline 6.11/s → DELTA 6.52/s. QM restart gap 22 s → 2.2 s (qm#93).
- MySQL writes: 83 GB/day baseline → **13.7 GB/day** DELTA at +1 h (10.2 data + 3.5 redo; target
  ≤15 met; the first 20.6 reading still had SHADOW dirty pages flushing). Device 122 → 79.8 GB/day.
- +1 h verify: all 24,684 delta rows since the flip rebuilt through the live mw, 0 hash mismatches.
  Measurements in `~/Ramsey/Backups/2026-10-07-pre-delta-lineage/*measure*.txt`.

**Deferred to the owner:** `ALTER TABLE graph FORCE` (~20 GB reclaim; take a fresh backup first, long
online rebuild), and a next-day `python3 ramsey-mw/database/verify-lineage.py 10000`.

**Deferred minors (reviewer, not fixed):**
1. ~~The UI polls the active base in stored mode.~~ **FIXED** 2026-10-07 by ui#26 (`?reconstruct=none`,
   1 ms/294 B instead of 21 ms/40 KB), deployed.
2. The QM doesn't cache a GET'd base.
3. The checkpoint interval isn't validated against mw MAX_HOPS (10k).
4. A prune/rebuild race gives a 500 instead of a 409.
5. An unknown `reconstruct` value is treated as stored; `edgesToFlip` with `none` NPEs.
6. The `RamseyConfig.GraphStorage` Javadoc is misplaced.
7. The ramsey-mysql and pilot-tools skills still `SELECT edge_data`, which is NULL on delta rows.
   Use the mw GET.
8. `lineage-integration-check.py` doesn't refuse port 36000.
9. Prune rule 5 has no index on `lineage_depth`.
10. Checkpoints are only self-checked.

**Fallback ladder, lowest first:**
- L0: compose mode back to OFF and recreate the QM.
- L1: QM image `:rollback-pre-delta-lineage`.
- L2: only after L0/L1 plus one OFF-mode advance, run `ramsey-mw/database/materialize-graphs.sh`
  (it refuses otherwise), then the mw rollback image.
- L4: restore from `~/Ramsey/Backups/2026-10-07-pre-delta-lineage/` (README runbook; MySQL restore
  verified, Dragonfly drill LOSSLESS).

**Gotchas found:**
- Flips commute, so replay-order mutants are equivalent.
- Backticking `ramsey-dev` inside `sh -c "..."` is command-substituted. Use `-D ramsey-dev`.
- `bash script.sh` via the Bash tool can return empty `docker exec` output (command rewriting).
  Run scripts via python subprocess.

Related: [[project_ssd_wear]], [[project_deps_update_oct2026]].
