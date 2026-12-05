# Graph Delta Lineage Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Stop writing a full 39,621-character `edge_data` string for every stage's graph. Store each
ordinary descent graph as a small delta from its parent: parent id, the 1–2 flipped edges, and its
hash. Full edge data is kept only for snapshots. The middleware rebuilds full edge data on demand.

**Architecture:**
- **Schema.** `graph` gains four nullable columns. Old code ignores them.
- **Middleware.** It learns to rebuild a graph by replaying flips from the nearest snapshot, so the
  API keeps returning the same `0`/`1` string to every caller.
- **Queue manager.** It derives graphs locally and decides snapshot versus delta behind a three-way
  flag: `OFF` is today's behaviour, `SHADOW` stores everything in full and also records lineage,
  and `DELTA` stores lineage only. Rollout goes OFF → SHADOW (verified) → DELTA.
- **Unchanged:** the workers, the UI, the Redis key formats and the hash scheme.

**Tech Stack:** Java 27 / Spring Boot 4.1 (ramsey-mw, ramsey-queue-manager), MySQL 9.5, Dragonfly,
Docker Compose on OrbStack, bash + Python 3 for ops scripts.

**Spec:** the design agreed in conversation on 2026-10-07 ("option 3"), restated in the
[Design](#design) section below. Measurements it rests on are in
`~/.claude/projects/-Users-<user>-IdeaProjects-ramsey/memory/project_ssd_wear.md`.

## Global Constraints

- **Hash scheme is frozen.** A graph's hash is SHA-256 hex of its 39,621-character `0`/`1` string.
  `processed_graph_hashes` holds 4.7M such entries, so any other scheme silently breaks novelty.
- **API contract is frozen.** `GET /api/ramsey/graphs/{id}` returns `edgeData` as the full `0`/`1`
  string (stored or rebuilt). `stage_config:{id}` in Redis keeps its exact JSON shape. No worker or
  UI change.
- **Schema changes are additive only:** `ADD COLUMN ... ALGORITHM=INSTANT`, with no drops or type
  changes while any new code is live. Production runs the `dev` profile (`ddl-auto: none`), so
  every ALTER is applied by hand. Each one is logged in `ramsey-mw/database/README.md` and mirrored
  in `init-script.ddl`, in both the `ramsey-dev` and `ramsey-test` blocks.
- **Edge index:** for `a < b` on `n` vertices, `index = a*(2n - a - 1)/2 + (b - a - 1)`, which is
  identical to `a*(n-1) - a*(a+1)/2 + b - 1`. Both the middleware `deriveGraph` and the QM
  `GraphHashUtil` already use it.
- **Flag values:**
  - `GRAPH_STORAGE_MODE` ∈ `OFF | SHADOW | DELTA`, default `OFF`.
  - `GRAPH_CHECKPOINT_INTERVAL`, default `1000`.
  - Middleware rebuild walk cap `MAX_HOPS = 10_000`.
- **Ops rules:**
  - Never push compose to Portainer (its copy of stack 7 is stale); deploy with local compose.
  - Recover `MYSQL_PASSWORD` from the running mw; never store or print it.
  - Never `git add -A`.
  - Any throughput A/B follows the perf protocol
    (`memory/feedback_perf_measurement.md`): m1 paused, 4-minute ramp discarded, 10-minute
    windows, baseline re-measured adjacently.
- **Build/test:** there is no local `mvn`. Run tests in the JDK 27 container (Appendix B) or
  `brew install maven`.

## Review Focus

1. **A delta chain that reaches a pre-cutover graph whose `edge_data` was pruned** would be
   impossible to rebuild. Expected: never. Every chain starts at a snapshot, because a base with a
   null `lineage_depth` forces a snapshot, and the prune never nulls a snapshot. Pinned in Task 9
   (`deltaModeSnapshotsWhenBaseHasNoLineage`) and Task 12 (prune dry-run assertion).
2. **A QM restart mid-chain** (cache empty): the next check must GET the base, let the mw rebuild
   it, and continue the chain with depth `parent + 1`. Pinned in Task 9
   (`deltaModeAfterRestartUsesRebuiltBaseAndItsDepth`).
3. **A mw rollback while delta rows exist:** the old mw returns null `edgeData` for them, and the
   old QM needs the ACTIVE base in full. Expected: the fallback runs the materialize script first.
   Pinned in Task 5 (materialize endpoint test) and Task 14 (script dry run).
4. **A broken lineage** (missing parent row, missing flips, runaway chain) must fail loudly with
   409 and must never return wrong bits. Pinned in Task 4 (`brokenChainThrows`,
   `runawayChainThrows`).
5. **The same edge flipped twice across a chain, or within one delta,** must toggle exactly like
   `deriveGraph`. Pinned in Task 3 (`doubleFlipIsNoOp`) and Task 4 (the random chain test includes
   repeats).

---

## Design

### What needs full edge data today, and how each need is met after the change

| Need | Reads | After the change |
|---|---|---|
| Workers, including restarts | Redis `stage_config` | The QM still writes the full bits into Redis; it derived them itself |
| Next-stage derive | ACTIVE base graph | The QM caches the base it just created; on a restart it GETs it and the mw rebuilds it |
| Perturbation kick | Campaign incumbent | GET; the mw rebuilds it if needed. New incumbents are snapshots anyway |
| `processed_graph_hashes` reseed | 5,000 recent bases | `graph_hash` column, with no edge data needed |
| Redis lost → `checkAndInitializeStage` | ACTIVE base | GET; the mw rebuilds it |
| Audits / exports | Any graph | GET; the mw rebuilds it. Integrity check: `sha256(rebuilt) == graph_hash` |
| UI | Clique count only | Unchanged |

### Graph row shapes

| Kind | `edge_data` | `parent_graph_id` | `flipped_edges` | `graph_hash` | `lineage_depth` |
|---|---|---|---|---|---|
| Pre-cutover (existing rows) | full or NULL (pruned) | NULL | NULL | NULL | NULL |
| Snapshot | full | parent or NULL | flips or NULL | set | 0 |
| Delta (DELTA mode) | NULL | parent | 1–2 edges | set | parent + 1 |
| Shadow (SHADOW mode) | full | parent | 1–2 edges | set | parent + 1 |

**A new graph is a snapshot when any of these hold:**
- its base has no lineage (`lineage_depth` null)
- `base.lineage_depth + 1 >= GRAPH_CHECKPOINT_INTERVAL`
- it beats the campaign incumbent the QM knows about, or the QM doesn't know the incumbent yet
- it is a kick seed or an SA-style full-bitstring result

At ~5.5 graphs/s that is ~480 snapshots a day.

**Rebuild:** walk `parent_graph_id` until a row has stored edge data, then apply each delta's flips
in ancestor → descendant order. In `FORCE` mode, stored edge data on rows with
`lineage_depth > 0` is ignored. That is how SHADOW rows are verified against what they store.

### Expected effect
- **MySQL writes:** ~67 GB/day of InnoDB writes, mostly graph LOB pages, drop to an estimated
  ~5 GB/day.
- **Turnover:** the QM drops the mw derive call (~2 ms) and the 40 KB base GET (1.3 ms), and its
  POST shrinks from 40 KB to ~150 bytes (it was 3–7 ms). A stage advance takes ~13 ms of a ~145 ms
  stage, so the plausible gain is +3–5% stage rate. **Measure it; don't assume it.**

---

## Fallback Strategy (read before Phase 1)

Use the lowest level that resolves the problem. L2 depends on L0/L1 having run first (see its row).

| Level | Action | Time | Data impact |
|---|---|---|---|
| **L0** | Set `GRAPH_STORAGE_MODE: "OFF"` in compose and recreate the QM | ~10 s | None. The QM goes back to mw derive and full POSTs, and the new mw keeps rebuilding any delta rows already written |
| **L1** | Roll the QM image back: `docker tag <user>/ramsey-queue-manager:rollback-pre-delta-lineage <user>/ramsey-queue-manager:develop`, then recreate | ~10 s | None. Same as L0 |
| **L2** | Roll the mw back. **Only after L0 or L1** (QM on OFF) **and one OFF-mode advance**: the rollback mw ignores lineage fields, so a SHADOW/DELTA QM's next POST would be stored with no bits and no lineage, a graph nobody can rebuild. `materialize-graphs.sh` (Task 14) refuses otherwise. Then it writes full edge data for every ACTIVE base and each campaign's last 5,000 stage bases. Then retag `:rollback-pre-delta-lineage` to `:develop` and recreate the mw | ~5 min | None, IF the precondition holds. Older delta rows return null `edgeData`, exactly like rows pruned today. *(Corrected after the final review: as first written, "each level is safe on its own" was false for L2.)* |
| **L3** | Drop the four columns (`ALTER TABLE graph DROP COLUMN ..., ALGORITHM=INSTANT`) | ~1 s | Optional. Only after L2 and a week of stability. The columns are harmless if left |
| **L4** | Full restore from the Phase 0 backups (Task 15 runbook) | ~30 min | Loses everything after the backup point. The search resumes from that state; hashes added since are lost, so a few revisits are possible |

**Abort triggers:**
- **SHADOW:** any FORCE-rebuild mismatch or any `graph_hash ≠ sha256(edge_data)` → L0, investigate.
- **DELTA → back to SHADOW:**
  - any `LineageBrokenException` in the mw log (WARN)
  - any QM progression error
  - stage rate more than 5% below the SHADOW window under the perf protocol
- **After an L4 restore:** stop and re-plan before retrying.

---

## Phase 0 — Backups and safety net (BEFORE touching anything)

### Task 1: Pre-flight snapshot, MySQL backup with restore drill, Redis backup with restore drill, baseline metrics

**Files:**
- Create: `ramsey-mw/database/backup-mysql.sh`
- Create: `ramsey-mw/database/ssd_write_sampler.py` (content in Appendix A)
- Modify: `ramsey/.claude/skills/ramsey-redis/redis_fingerprint.py` (optional port argument)
- Output dir (not in git): `~/Ramsey/Backups/<YYYY-MM-DD>-pre-delta-lineage/`

**Interfaces:**
- Produces:
  - rollback image tags `:rollback-pre-delta-lineage` for ramsey-mw and ramsey-queue-manager
  - `mysql.sql.zst` plus `mysql-checksums.txt`
  - `dragonfly-data/` plus `redis-pre.json`
  - `baseline.txt`
  - the drill container `ramsey-db-drill`, which Task 6 reuses

Run it **just after the nightly prune** (launchd `<launchd-label>.ramsey.graph-prune`, 04:15 local).
At that point only ~20k graphs still hold edge data, so the dump is ~1–2 GB uncompressed instead
of ~15 GB. Free disk on 2026-10-07: 219 GiB.

- [ ] **Step 1: Record what is running and tag rollback images**

```bash
B=~/Ramsey/Backups/$(date +%F)-pre-delta-lineage; mkdir -p "$B"
for c in ramsey-ramsey-mw-1 ramsey-ramsey-queue-manager-1 ramsey-ramsey-ui-1 ramsey-ramsey-worker-rust-3 ramsey-redis-1 ramsey-db-mysql; do
  echo "$c $(docker inspect $c --format '{{.Config.Image}} {{.Image}}')"; done | tee "$B/images.txt"
docker tag "$(docker inspect ramsey-ramsey-mw-1 --format '{{.Image}}')" <user>/ramsey-mw:rollback-pre-delta-lineage
docker tag "$(docker inspect ramsey-ramsey-queue-manager-1 --format '{{.Image}}')" <user>/ramsey-queue-manager:rollback-pre-delta-lineage
for r in ramsey-mw ramsey-queue-manager ramsey-worker-rust ramsey-ui; do
  echo "$r $(git -C ~/IdeaProjects/ramsey/$r rev-parse HEAD)"; done | tee "$B/git-heads.txt"
df -h / | tee "$B/disk.txt"
```
Expected: six image lines, two tags created, four SHAs, and free space ≥ 50 GiB.

- [ ] **Step 2: Create `ramsey-mw/database/backup-mysql.sh`**

```bash
#!/bin/bash
# Consistent logical backup of `ramsey-dev` while the fleet keeps running (InnoDB + --single-transaction),
# plus immutable-aggregate checksums so a restore can be verified exactly.
#   ./backup-mysql.sh <output-dir>
set -euo pipefail
OUT="${1:?output dir}"; mkdir -p "$OUT"
DB=ramsey-db-mysql; SCHEMA=ramsey-dev
docker exec "$DB" sh -c 'command -v mysqldump' >/dev/null || { echo "mysqldump missing in $DB"; exit 1; }
# High-water marks first: rows at or below them are immutable apart from stage.status/updated_date
# and graph.edge_data (prune), so the aggregates below must match a restore exactly.
q "select 'graph_max', max(graph_id) from graph; select 'stage_max', max(stage_id) from stage;" > "$OUT/hwm.txt"
GM=$(awk '$1=="graph_max"{print $2}' "$OUT/hwm.txt"); SM=$(awk '$1=="stage_max"{print $2}' "$OUT/hwm.txt")
  --routines --triggers --events --hex-blob --set-gtid-purged=OFF --databases $SCHEMA" 2>/dev/null \
  | zstd -T0 -10 -q -o "$OUT/mysql.sql.zst"
q "select 'graph', count(*), sum(clique_count), min(graph_id) from graph where graph_id <= $GM;
   select 'stage', count(*), sum(base_graph_id), sum(campaign_id) from stage where stage_id <= $SM;
   select 'campaign', count(*), sum(campaign_id) from campaign;
   select 'fleet', count(*) from fleet;" > "$OUT/mysql-checksums.txt"
ls -la "$OUT/mysql.sql.zst"; cat "$OUT/hwm.txt" "$OUT/mysql-checksums.txt"
```
`chmod +x ramsey-mw/database/backup-mysql.sh`

- [ ] **Step 3: Run the backup**

Run: `ramsey-mw/database/backup-mysql.sh "$B"`
Expected: `mysql.sql.zst` of a few hundred MB, plus four checksum lines. If `zstd` is missing,
`brew install zstd`.

- [ ] **Step 4: Restore drill into a throwaway MySQL**

The drill runs on an isolated network. The `ramsey-db-mysql` alias exists only so that Task 6's mw
side-container resolves it; it can never reach production.

```bash
docker network create drill-net
MWENV="$(docker inspect ramsey-ramsey-mw-1 --format '{{range .Config.Env}}{{println .}}{{end}}')"
docker run -d --name ramsey-db-drill --network drill-net --network-alias ramsey-db-mysql \
until docker exec ramsey-db-drill mysqladmin -uroot -pdrill ping 2>/dev/null | grep -q alive; do sleep 2; done
zstd -dc "$B/mysql.sql.zst" | docker exec -i ramsey-db-drill mysql -uroot -pdrill 2>/dev/null
docker exec ramsey-db-drill mysql -uroot -pdrill -e "CREATE USER '$DBUSER'@'%' IDENTIFIED BY '$DBPASS'; GRANT ALL ON \`ramsey-dev\`.* TO '$DBUSER'@'%';" 2>/dev/null
unset DBUSER DBPASS
GM=$(awk '$1=="graph_max"{print $2}' "$B/hwm.txt"); SM=$(awk '$1=="stage_max"{print $2}' "$B/hwm.txt")
docker exec ramsey-db-drill mysql -uroot -pdrill -N ramsey-dev -e "
  select 'graph', count(*), sum(clique_count), min(graph_id) from graph where graph_id <= $GM;
  select 'stage', count(*), sum(base_graph_id), sum(campaign_id) from stage where stage_id <= $SM;
  select 'campaign', count(*), sum(campaign_id) from campaign;
  select 'fleet', count(*) from fleet;" 2>/dev/null | diff - "$B/mysql-checksums.txt" && echo "MYSQL RESTORE VERIFIED"
```
Expected: `MYSQL RESTORE VERIFIED`. **Leave `ramsey-db-drill` running for Task 6.**

- [ ] **Step 5: Give the fingerprint script an optional port, for the Redis restore drill**

In `ramsey/.claude/skills/ramsey-redis/redis_fingerprint.py`, replace
`HOST, PORT = "127.0.0.1", 36002` with:
```python
HOST = "127.0.0.1"
PORT = int(sys.argv[2]) if len(sys.argv) > 2 else 36002  # 2nd arg: port of a restore-drill instance
```

- [ ] **Step 6: Redis backup (lossless procedure from the ramsey-redis skill)**

```bash
S=~/IdeaProjects/ramsey/.claude/skills/ramsey-redis
curl -s -X POST localhost:36000/api/ramsey/fleets/m4-max/pause   # and m1 / vast-ai if RUNNING
# wait until these two stop changing (3 identical reads, 3 s apart):
docker exec ramsey-redis-1 redis-cli get processed_total:10; docker exec ramsey-redis-1 redis-cli scard processed_graph_hashes
python3 $S/redis_fingerprint.py "$B/redis-pre.json"
docker exec ramsey-redis-1 redis-cli SAVE
docker exec ramsey-redis-1 sh -c 'ls /data/*.tmp 2>/dev/null | wc -l'      # must print 0
docker cp ramsey-redis-1:/data "$B/dragonfly-data"
curl -s -X POST localhost:36000/api/ramsey/fleets/m4-max/resume
ls -la "$B/dragonfly-data"   # dump-summary.dfs + dump-0000..0015.dfs
```

- [ ] **Step 7: Redis restore drill**

The drill uses a copy, so the throwaway instance can never write into the backup.
```bash
cp -R "$B/dragonfly-data" /tmp/dragonfly-drill && chmod -R a+rwX /tmp/dragonfly-drill
docker run -d --name dragonfly-drill -p 36012:6379 -v /tmp/dragonfly-drill:/data \
  docker.dragonflydb.io/dragonflydb/dragonfly:latest dragonfly --dbfilename dump --dir /data
sleep 5
python3 $S/redis_fingerprint.py /tmp/redis-drill.json 36012
python3 $S/compare_fingerprints.py "$B/redis-pre.json" /tmp/redis-drill.json
docker rm -f dragonfly-drill && rm -rf /tmp/dragonfly-drill /tmp/redis-drill.json
```
Expected: `LOST: 0  CHANGED: 0` and `VERDICT: LOSSLESS`. Keys whose TTL lapsed in between are
reported as expired, which is expected.

- [ ] **Step 8: Baseline metrics**

```bash
python3 ramsey-mw/database/ssd_write_sampler.py 600 | tee "$B/baseline.txt"
```
Expected: about 128 GB/day device, MySQL ~40 GB/day data plus ~27 GB/day redo, ~5.5–6.3
stages/s, 0 stalls.

- [ ] **Step 9: Optional off-machine copy**

The backups live on the same SSD they protect. Copy `"$B"` to the M1 or another disk:
`rsync -a "$B" <host>:Ramsey/Backups/`.

- [ ] **Step 10: Commit the two new database scripts**

```bash
cd ~/IdeaProjects/ramsey/ramsey-mw && git switch -c feature/graph-delta-lineage
git add database/backup-mysql.sh database/ssd_write_sampler.py
git commit -m "Add MySQL backup script and SSD write sampler"
```

---

## Phase 1 — Schema (additive, instant)

### Task 2: Add the lineage columns

**Files:**
- Modify: `ramsey-mw/database/init-script.ddl:30-38` (`ramsey-dev`) and `:116-124` (`ramsey-test`)
- Modify: `ramsey-mw/database/README.md`, table "Applied so far"
- Live DB: one `ALTER TABLE`

**Interfaces:**
- Produces: columns `parent_graph_id INT NULL`, `flipped_edges VARCHAR(512) NULL`,
  `graph_hash CHAR(64) NULL`, `lineage_depth INT NULL` on `graph`, both schemas.

- [ ] **Step 1: Rehearse on the drill DB**

```bash
docker exec ramsey-db-drill mysql -uroot -pdrill -e "ALTER TABLE \`ramsey-dev\`.graph
  ADD COLUMN parent_graph_id INT NULL, ADD COLUMN flipped_edges VARCHAR(512) NULL,
  ADD COLUMN graph_hash CHAR(64) NULL, ADD COLUMN lineage_depth INT NULL, ALGORITHM=INSTANT;" 2>/dev/null && echo ok
```
Expected: `ok` in well under a second. An error mentioning ALGORITHM means INSTANT isn't possible:
**stop**, because INPLACE on the 22 GB table would be a long rebuild.

- [ ] **Step 2: Apply live**

```bash
  ADD COLUMN parent_graph_id INT NULL, ADD COLUMN flipped_edges VARCHAR(512) NULL,
  ADD COLUMN graph_hash CHAR(64) NULL, ADD COLUMN lineage_depth INT NULL, ALGORITHM=INSTANT;"' 2>/dev/null && echo ok
```
Expected: `ok`, then ten columns including the four new ones. Stages keep advancing; check
`select max(stage_id)` twice, 10 s apart.

- [ ] **Step 3: Mirror in `init-script.ddl`**

In both `graph` CREATE TABLE blocks, add after `` `edge_data` text, ``:
```sql
                         `parent_graph_id` int DEFAULT NULL,
                         `flipped_edges` varchar(512) DEFAULT NULL,
                         `graph_hash` char(64) DEFAULT NULL,
                         `lineage_depth` int DEFAULT NULL,
```

- [ ] **Step 4: Log it in `database/README.md`**

Append a row to the "Applied so far" table:
```markdown
| 2026-10-XX | `graph`: `parent_graph_id`, `flipped_edges`, `graph_hash`, `lineage_depth` (ALGORITHM=INSTANT) | Delta lineage: ordinary graphs store parent + flips + hash instead of 40 KB of edge data. See `../../docs/superpowers/plans/2026-10-07-graph-delta-lineage.md`. |
```

- [ ] **Step 5: Commit**

```bash
git add database/init-script.ddl database/README.md
git commit -m "Add graph lineage columns (applied live with ALGORITHM=INSTANT)"
```

---

## Phase 2 — Middleware (backward compatible with the current QM)

### Task 3: Lineage fields on `Graph`, and one shared flip routine

**Files:**
- Modify: `ramsey-mw/src/main/java/com/<private-domain>/ramsey/mw/entity/Graph.java`
- Create: `ramsey-mw/src/main/java/com/<private-domain>/ramsey/mw/utility/GraphBits.java`
- Modify: `ramsey-mw/src/main/java/com/<private-domain>/ramsey/mw/service/GraphService.java`
  (`deriveGraph`)
- Test: `ramsey-mw/src/test/java/com/<private-domain>/ramsey/mw/utility/GraphBitsTest.java`

**Interfaces:**
- Produces:
  - `Graph.get/setParentGraphId(Integer)`, `get/setFlippedEdges(String)`,
    `get/setGraphHash(String)`, `get/setLineageDepth(Integer)`
  - `GraphBits.edgeIndex(int v1, int v2, int vertexCount): int`
  - `GraphBits.flip(char[] bits, int vertexCount, String edges): void`

- [ ] **Step 1: Write the failing test**

```java
package <launchd-label>.ramsey.mw.utility;

import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.*;

class GraphBitsTest {

    /** The index the QM's GraphHashUtil uses: a*(n-1) - a*(a+1)/2 + b - 1. Must agree for every edge. */
    private static int qmIndex(int a, int b, int n) {
        return a * (n - 1) - a * (a + 1) / 2 + b - 1;
    }

    @Test
    void indexMatchesTheQueueManagerForEveryEdgeOf282() {
        int n = 282, seen = 0;
        for (int a = 0; a < n; a++) {
            for (int b = a + 1; b < n; b++) {
                assertEquals(qmIndex(a, b, n), GraphBits.edgeIndex(a, b, n));
                assertEquals(qmIndex(a, b, n), GraphBits.edgeIndex(b, a, n), "vertex order must not matter");
                seen++;
            }
        }
        assertEquals(39_621, seen);
    }

    @Test
    void flipsListedEdgesInPlace() {
        char[] bits = "0000000000".toCharArray(); // n = 5
        GraphBits.flip(bits, 5, "{{0:1},{3:4}}");
        assertEquals("1000000001", new String(bits));
    }

    @Test
    void doubleFlipIsNoOp() {
        char[] bits = "0110100101".toCharArray();
        GraphBits.flip(bits, 5, "{{1:3},{3:1}}");
        assertEquals("0110100101", new String(bits));
    }

    @Test
    void outOfRangeEdgeIsIgnoredAsDeriveGraphAlwaysDid() {
        char[] bits = "0000000000".toCharArray();
        GraphBits.flip(bits, 5, "{{7:9}}");
        assertEquals("0000000000", new String(bits));
    }
}
```

- [ ] **Step 2: Run it to verify it fails**

Run (from `ramsey-mw`): `docker run --rm -v "$PWD":/app -v "$HOME/.m2":/root/.m2 -w /app ramsey-jdk27-maven:local mvn -B -q test -Dtest=GraphBitsTest`
Expected: compilation failure, `cannot find symbol GraphBits`.

- [ ] **Step 3: Create `GraphBits.java`**

```java
package <launchd-label>.ramsey.mw.utility;

import java.util.regex.Matcher;
import java.util.regex.Pattern;

/** The one place the middleware maps edges to positions in a graph's '0'/'1' edge string. */
public final class GraphBits {

    private static final Pattern EDGE = Pattern.compile("\\{(\\d+):(\\d+)\\}");

    private GraphBits() {
    }

    /** Position of edge (v1, v2) in the upper-triangle edge string; vertex order does not matter. */
    public static int edgeIndex(int v1, int v2, int vertexCount) {
        int a = Math.min(v1, v2);
        int b = Math.max(v1, v2);
        return a * (2 * vertexCount - a - 1) / 2 + (b - a - 1);
    }

    /**
     * Toggle every edge in {@code edges} ("{{v1:v2},{v3:v4}}") in place, in order. An edge outside
     * the string is skipped, exactly as {@code GraphService.deriveGraph} always behaved.
     */
    public static void flip(char[] bits, int vertexCount, String edges) {
        Matcher m = EDGE.matcher(edges);
        while (m.find()) {
            int i = edgeIndex(Integer.parseInt(m.group(1)), Integer.parseInt(m.group(2)), vertexCount);
            if (i < bits.length) {
                bits[i] = bits[i] == '0' ? '1' : '0';
            }
        }
    }
}
```

- [ ] **Step 4: Use it in `GraphService.deriveGraph`**

Replace everything from `// Parse edges from string format` through the end of the `while` loop
with:
```java
        char[] edgeData = baseGraph.getEdgeData().toCharArray();
        GraphBits.flip(edgeData, baseGraph.getVertexCount(), edgesToFlip);
```
Delete the now-unused `Pattern`/`Matcher` imports and add
`import <launchd-label>.ramsey.mw.utility.GraphBits;`.

- [ ] **Step 5: Add the lineage fields to `Graph.java`**

Insert after `private String edgeData;`:
```java
    /** Graph this one was derived from by applying {@link #flippedEdges}. Null on pre-lineage rows and kick seeds. */
    private Integer parentGraphId;
    /** Edges flipped from the parent, "{{v1:v2},{v3:v4}}". Null when the row has no parent. */
    @Column(length = 512)
    private String flippedEdges;
    /** SHA-256 hex of the '0'/'1' edge string: the processed_graph_hashes key. Null on pre-lineage rows. */
    @Column(length = 64)
    private String graphHash;
    /** Delta hops to the nearest snapshot: 0 = this row stores its edge data; null = written before lineage. */
    private Integer lineageDepth;
```

- [ ] **Step 6: Run all mw tests**

Run: `docker run --rm -v "$PWD":/app -v "$HOME/.m2":/root/.m2 -w /app ramsey-jdk27-maven:local mvn -B -q test`
Expected: BUILD SUCCESS, with the 4 new tests passing alongside the existing 20.

- [ ] **Step 7: Commit**

```bash
git add src/main/java/com/<private-domain>/ramsey/mw/utility/GraphBits.java src/main/java/com/<private-domain>/ramsey/mw/service/GraphService.java src/main/java/com/<private-domain>/ramsey/mw/entity/Graph.java src/test/java/com/<private-domain>/ramsey/mw/utility/GraphBitsTest.java
git commit -m "Add graph lineage fields and a shared edge-flip routine"
```

### Task 4: Rebuild edge data by replaying lineage

**Files:**
- Modify: `ramsey-mw/src/main/java/com/<private-domain>/ramsey/mw/repository/GraphRepo.java`
- Create: `ramsey-mw/src/main/java/com/<private-domain>/ramsey/mw/service/GraphLineageService.java`
- Create: `ramsey-mw/src/main/java/com/<private-domain>/ramsey/mw/service/LineageBrokenException.java`
- Test: `ramsey-mw/src/test/java/com/<private-domain>/ramsey/mw/service/GraphLineageServiceTest.java`

**Interfaces:**
- Consumes: `GraphBits.flip`, plus the `Graph` lineage getters (Task 3).
- Produces:
  - `GraphRepo.findLineageStep(Integer id): Optional<GraphRepo.LineageStep>`
  - `GraphRepo.findEdgeData(Integer id): String`
  - `GraphLineageService.edgeData(Graph target, GraphLineageService.Mode mode): String`
  - `enum Mode { STORED, FORCE }`
  - `LineageBrokenException`, a `RuntimeException` mapped to 409

- [ ] **Step 1: Write the failing test**

```java
package <launchd-label>.ramsey.mw.service;

import <launchd-label>.ramsey.mw.entity.Graph;
import <launchd-label>.ramsey.mw.repository.GraphRepo;
import <launchd-label>.ramsey.mw.utility.GraphBits;
import org.junit.jupiter.api.Test;

import java.util.*;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.ArgumentMatchers.anyInt;
import static org.mockito.Mockito.*;

class GraphLineageServiceTest {

    private static final int N = 20; // 190 edges: small enough to be fast, big enough for collisions

    private record Step(Integer getGraphId, Integer getParentGraphId, String getFlippedEdges,
                        Integer getLineageDepth, Boolean getHasEdgeData) implements GraphRepo.LineageStep {}

    /** A repo over an in-memory table, counting edge-data loads so tests can see what was read. */
    private static GraphRepo repoOver(Map<Integer, Graph> rows, Map<Integer, Integer> edgeLoads) {
        GraphRepo repo = mock(GraphRepo.class);
        when(repo.findLineageStep(anyInt())).thenAnswer(inv -> Optional.ofNullable(rows.get((Integer) inv.getArgument(0)))
                .map(g -> new Step(g.getGraphId(), g.getParentGraphId(), g.getFlippedEdges(), g.getLineageDepth(), g.getEdgeData() != null)));
        when(repo.findEdgeData(anyInt())).thenAnswer(inv -> {
            Integer id = inv.getArgument(0);
            edgeLoads.merge(id, 1, Integer::sum);
            return rows.get(id).getEdgeData();
        });
        return repo;
    }

    /**
     * A 2,500-graph chain from one stored root, with a snapshot every 100 hops. Each delta
     * flips 1-2 random edges, sometimes the same edge twice. Returns the true bits of every graph.
     * storeAll=true is the SHADOW layout (every row stores its bits); false is DELTA.
     */
    private static Map<Integer, String> chain(Map<Integer, Graph> rows, boolean storeAll, long seed) {
        Random rng = new Random(seed);
        Map<Integer, String> truth = new HashMap<>();
        char[] bits = new char[N * (N - 1) / 2];
        for (int i = 0; i < bits.length; i++) bits[i] = rng.nextBoolean() ? '1' : '0';
        rows.put(1, graph(1, null, null, 0, new String(bits)));
        truth.put(1, new String(bits));
        int depth = 0;
        for (int id = 2; id <= 2_500; id++) {
            // Distinct endpoints only: a self-loop {{v:v}} is not an edge (it maps to a negative index).
            int a = rng.nextInt(N), b = (a + 1 + rng.nextInt(N - 1)) % N;
            int c = rng.nextInt(N), d = (c + 1 + rng.nextInt(N - 1)) % N;
            String edges = rng.nextInt(10) == 0 ? "{{" + a + ":" + b + "},{" + b + ":" + a + "}}"      // repeat: a no-op
                    : rng.nextBoolean() ? "{{" + a + ":" + b + "}}"
                    : "{{" + a + ":" + b + "},{" + c + ":" + d + "}}";
            GraphBits.flip(bits, N, edges);
            depth = (id % 100 == 0) ? 0 : depth + 1;
            String stored = (storeAll || depth == 0) ? new String(bits) : null;
            rows.put(id, graph(id, id - 1, edges, depth, stored));
            truth.put(id, new String(bits));
        }
        return truth;
    }

    private static Graph graph(int id, Integer parent, String edges, Integer depth, String bits) {
        Graph g = new Graph();
        g.setGraphId(id);
        g.setVertexCount(N);
        g.setParentGraphId(parent);
        g.setFlippedEdges(edges);
        g.setLineageDepth(depth);
        g.setEdgeData(bits);
        return g;
    }

    @Test
    void storedModeRebuildsEveryDeltaGraphExactly() {
        Map<Integer, Graph> rows = new HashMap<>();
        Map<Integer, String> truth = chain(rows, false, 1);
        GraphLineageService lineage = new GraphLineageService(repoOver(rows, new HashMap<>()));
        for (int id = 1; id <= 2_500; id++) {
            assertEquals(truth.get(id), lineage.edgeData(rows.get(id), GraphLineageService.Mode.STORED), "graph " + id);
        }
    }

    @Test
    void forceModeIgnoresStoredBitsOnDeltaRowsAndReadsOnlySnapshots() {
        Map<Integer, Graph> rows = new HashMap<>();
        Map<Integer, String> truth = chain(rows, true, 2);
        Map<Integer, Integer> loads = new HashMap<>();
        GraphLineageService lineage = new GraphLineageService(repoOver(rows, loads));
        for (int id = 1; id <= 2_500; id++) {
            assertEquals(truth.get(id), lineage.edgeData(rows.get(id), GraphLineageService.Mode.FORCE), "graph " + id);
        }
        assertTrue(loads.keySet().stream().allMatch(id -> rows.get(id).getLineageDepth() == 0),
                "FORCE must load edge data only from snapshots, got " + loads.keySet());
    }

    @Test
    void brokenChainThrows() {
        Map<Integer, Graph> rows = new HashMap<>();
        chain(rows, false, 3);
        rows.remove(1_250); // a parent row vanishes
        GraphLineageService lineage = new GraphLineageService(repoOver(rows, new HashMap<>()));
        assertThrows(LineageBrokenException.class, () -> lineage.edgeData(rows.get(1_260), GraphLineageService.Mode.STORED));
    }

    @Test
    void deltaRowWithoutFlipsThrows() {
        Graph orphan = graph(5, null, null, 3, null);
        GraphLineageService lineage = new GraphLineageService(repoOver(Map.of(5, orphan), new HashMap<>()));
        assertThrows(LineageBrokenException.class, () -> lineage.edgeData(orphan, GraphLineageService.Mode.STORED));
    }

    @Test
    void runawayChainThrows() {
        Map<Integer, Graph> rows = new HashMap<>();
        chain(rows, false, 4);
        GraphLineageService lineage = new GraphLineageService(repoOver(rows, new HashMap<>()), 10);
        assertThrows(LineageBrokenException.class, () -> lineage.edgeData(rows.get(2_499), GraphLineageService.Mode.STORED));
    }
}
```

- [ ] **Step 2: Run it to verify it fails**

Run: `docker run --rm -v "$PWD":/app -v "$HOME/.m2":/root/.m2 -w /app ramsey-jdk27-maven:local mvn -B -q test -Dtest=GraphLineageServiceTest`
Expected: compilation failure (`GraphLineageService`, `LineageStep` and `findEdgeData` are
missing).

- [ ] **Step 3: Add the repository queries to `GraphRepo.java`**

```java
    /** One hop of a lineage walk, without loading the (possibly 40 KB) edge data. */
    interface LineageStep {
        Integer getGraphId();
        Integer getParentGraphId();
        String getFlippedEdges();
        Integer getLineageDepth();
        Boolean getHasEdgeData();
    }

    @Query("select g.graphId as graphId, g.parentGraphId as parentGraphId, g.flippedEdges as flippedEdges, "
            + "g.lineageDepth as lineageDepth, case when g.edgeData is null then false else true end as hasEdgeData "
            + "from Graph g where g.graphId = :id")
    Optional<LineageStep> findLineageStep(@Param("id") Integer id);

    @Query("select g.edgeData from Graph g where g.graphId = :id")
    String findEdgeData(@Param("id") Integer id);
```
Imports: `org.springframework.data.jpa.repository.Query`,
`org.springframework.data.repository.query.Param`, `java.util.Optional`.

- [ ] **Step 4: Create `LineageBrokenException.java`**

```java
package <launchd-label>.ramsey.mw.service;

import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.ResponseStatus;

/** A graph's edge data cannot be rebuilt: its chain hits a missing row, a row with no flips, or the hop cap. */
@ResponseStatus(HttpStatus.CONFLICT)
public class LineageBrokenException extends RuntimeException {
    public LineageBrokenException(Integer target, Integer at, String why) {
        super("cannot rebuild edge data of graph " + target + ": " + why + " at graph " + at);
    }
}
```

- [ ] **Step 5: Create `GraphLineageService.java`**

```java
package <launchd-label>.ramsey.mw.service;

import <launchd-label>.ramsey.mw.entity.Graph;
import <launchd-label>.ramsey.mw.repository.GraphRepo;
import <launchd-label>.ramsey.mw.utility.GraphBits;
import lombok.extern.slf4j.Slf4j;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;

import java.util.ArrayDeque;
import java.util.Deque;

/**
 * Rebuilds a graph's '0'/'1' edge string from its lineage: walk parent links to the nearest row
 * that stores its edge data, then replay each descendant's flips in order.
 *
 * Most graphs written in DELTA mode store only parent + flips (see the graph-delta-lineage plan),
 * so this is how every caller still gets a full edge string from GET /graphs/{id}.
 */
@Slf4j
@Service
public class GraphLineageService {

    /** 10x the default checkpoint interval: a longer chain means checkpoints stopped being written. */
    static final int MAX_HOPS = 10_000;

    public enum Mode {
        /** Stop at the first ancestor that stores edge data. */
        STORED,
        /** Use stored edge data only on snapshots (lineage_depth 0 or null): verifies SHADOW rows. */
        FORCE
    }

    private final GraphRepo graphRepo;
    private final int maxHops;

    @Autowired
    public GraphLineageService(GraphRepo graphRepo) {
        this(graphRepo, MAX_HOPS);
    }

    GraphLineageService(GraphRepo graphRepo, int maxHops) {
        this.graphRepo = graphRepo;
        this.maxHops = maxHops;
    }

    public String edgeData(Graph target, Mode mode) {
        Deque<String> flips = new ArrayDeque<>();
        Integer id = target.getGraphId();
        boolean hasBits = target.getEdgeData() != null;
        Integer depth = target.getLineageDepth();
        Integer parent = target.getParentGraphId();
        String edges = target.getFlippedEdges();
        for (int hops = 0; ; hops++) {
            if (hasBits && (mode == Mode.STORED || depth == null || depth == 0)) {
                String stored = hops == 0 ? target.getEdgeData() : graphRepo.findEdgeData(id);
                char[] bits = stored.toCharArray();
                for (String f : flips) {
                    GraphBits.flip(bits, target.getVertexCount(), f);
                }
                return new String(bits);
            }
            if (parent == null || edges == null) {
                throw broken(target, id, "no usable edge data and no parent");
            }
            if (hops == maxHops) {
                throw broken(target, id, "chain longer than " + maxHops + " hops");
            }
            flips.addFirst(edges);
            Integer parentId = parent;
            GraphRepo.LineageStep step = graphRepo.findLineageStep(parentId)
                    .orElseThrow(() -> broken(target, parentId, "parent row missing"));
            id = step.getGraphId();
            hasBits = Boolean.TRUE.equals(step.getHasEdgeData());
            depth = step.getLineageDepth();
            parent = step.getParentGraphId();
            edges = step.getFlippedEdges();
        }
    }

    private static LineageBrokenException broken(Graph target, Integer at, String why) {
        LineageBrokenException e = new LineageBrokenException(target.getGraphId(), at, why);
        log.warn(e.getMessage()); // WARN: the mw logs at WARN, and this must be seen
        return e;
    }
}
```

- [ ] **Step 6: Run the tests**

Run: `docker run --rm -v "$PWD":/app -v "$HOME/.m2":/root/.m2 -w /app ramsey-jdk27-maven:local mvn -B -q test`
Expected: BUILD SUCCESS; all 5 `GraphLineageServiceTest` tests pass.

- [ ] **Step 7: Mutation check: the tests must catch a wrong replay order**

Temporarily change `flips.addFirst(edges)` to `flips.addLast(edges)` and run the test class.
Expected: `storedModeRebuildsEveryDeltaGraphExactly` FAILS. Order matters only in the toggle sense,
so the failure may come from the repeat-edge cases: if it passes, the test is too weak, so add a
chain where two consecutive deltas share an edge. Then revert.

- [ ] **Step 8: Commit**

```bash
git add src/main/java/com/<private-domain>/ramsey/mw/repository/GraphRepo.java src/main/java/com/<private-domain>/ramsey/mw/service/GraphLineageService.java src/main/java/com/<private-domain>/ramsey/mw/service/LineageBrokenException.java src/test/java/com/<private-domain>/ramsey/mw/service/GraphLineageServiceTest.java
git commit -m "Rebuild graph edge data by replaying lineage"
```

### Task 5: Serve rebuilt edge data from `GET /graphs/{id}`, and add a materialize endpoint

**Files:**
- Modify: `ramsey-mw/src/main/java/com/<private-domain>/ramsey/mw/service/GraphService.java`
- Modify: `ramsey-mw/src/main/java/com/<private-domain>/ramsey/mw/controller/GraphController.java`
- Test: `ramsey-mw/src/test/java/com/<private-domain>/ramsey/mw/service/GraphServiceTest.java`

**Interfaces:**
- Consumes: `GraphLineageService.edgeData`, `Mode` (Task 4).
- Produces:
  - `GET /api/ramsey/graphs/{id}?reconstruct=none|stored|force`, default `stored`. `none` returns
    the row as stored.
  - `PUT /api/ramsey/graphs/{id}/materialize` persists rebuilt edge data and returns the graph.
  - `GraphService.getGraphByGraphId(Integer id, String reconstruct): Graph`
  - `GraphService.materialize(Integer id): Graph`

- [ ] **Step 1: Write the failing test**

```java
package <launchd-label>.ramsey.mw.service;

import <launchd-label>.ramsey.mw.entity.Graph;
import <launchd-label>.ramsey.mw.repository.GraphRepo;
import org.junit.jupiter.api.Test;

import java.util.Optional;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.eq;
import static org.mockito.Mockito.*;

class GraphServiceTest {

    private final GraphRepo repo = mock(GraphRepo.class);
    private final GraphLineageService lineage = mock(GraphLineageService.class);
    private final GraphService service = new GraphService(repo, lineage);

    private Graph delta() {
        Graph g = new Graph();
        g.setGraphId(9);
        g.setVertexCount(5);
        g.setParentGraphId(8);
        g.setFlippedEdges("{{0:1}}");
        g.setLineageDepth(3);
        return g;
    }

    @Test
    void storedRebuildsDeltaRowsWithoutTouchingTheEntity() {
        Graph row = delta();
        when(repo.findById(9)).thenReturn(Optional.of(row));
        when(lineage.edgeData(row, GraphLineageService.Mode.STORED)).thenReturn("1000000000");

        Graph out = service.getGraphByGraphId(9, "stored");

        assertEquals("1000000000", out.getEdgeData());
        assertNull(row.getEdgeData(), "the managed entity must not be modified (it could be flushed)");
        assertEquals(3, out.getLineageDepth());
    }

    @Test
    void noneReturnsTheRowAsStored() {
        when(repo.findById(9)).thenReturn(Optional.of(delta()));
        assertNull(service.getGraphByGraphId(9, "none").getEdgeData());
        verifyNoInteractions(lineage);
    }

    @Test
    void preLineageRowsAreReturnedUnchanged() {
        Graph old = new Graph();
        old.setGraphId(7);
        old.setEdgeData("0101010101");
        when(repo.findById(7)).thenReturn(Optional.of(old));
        assertSame(old, service.getGraphByGraphId(7, "stored"));
        verifyNoInteractions(lineage);
    }

    @Test
    void forceRebuildsEvenWhenTheRowStoresBits() {
        Graph shadow = delta();
        shadow.setEdgeData("1111111111");
        when(repo.findById(9)).thenReturn(Optional.of(shadow));
        when(lineage.edgeData(shadow, GraphLineageService.Mode.FORCE)).thenReturn("1000000000");
        assertEquals("1000000000", service.getGraphByGraphId(9, "force").getEdgeData());
    }

    @Test
    void materializePersistsRebuiltBits() {
        Graph row = delta();
        when(repo.findById(9)).thenReturn(Optional.of(row));
        when(lineage.edgeData(row, GraphLineageService.Mode.STORED)).thenReturn("1000000000");
        when(repo.save(any())).thenAnswer(inv -> inv.getArgument(0));

        Graph out = service.materialize(9);

        assertEquals("1000000000", out.getEdgeData());
        verify(repo).save(eq(row));
    }
}
```

- [ ] **Step 2: Run it to verify it fails**

Run: `docker run --rm -v "$PWD":/app -v "$HOME/.m2":/root/.m2 -w /app ramsey-jdk27-maven:local mvn -B -q test -Dtest=GraphServiceTest`
Expected: compilation failure, because the constructor takes one argument and the methods are
missing.

- [ ] **Step 3: Implement in `GraphService`**

Add the field `private final GraphLineageService graphLineageService;`. The existing
`@lombok.RequiredArgsConstructor` then makes the constructor `(GraphRepo, GraphLineageService)`.
Replace `getGraphByGraphId(Integer id)` with:
```java
    public Graph getGraphByGraphId(Integer id) {
        return getGraphByGraphId(id, "stored");
    }

    /**
     * reconstruct = "none": the row as stored (delta rows have no edge data).
     *               "stored": rebuild edge data for delta rows from their nearest stored ancestor.
     *               "force": rebuild every lineage row from its snapshot, ignoring its own stored bits.
     * The returned object is a detached copy whenever edge data is rebuilt.
     */
    public Graph getGraphByGraphId(Integer id, String reconstruct) {
        Graph g = graphRepo.findById(id).orElse(null);
        if (g == null || "none".equals(reconstruct)) {
            return g;
        }
        boolean force = "force".equals(reconstruct);
        boolean isLineageRow = g.getLineageDepth() != null && g.getLineageDepth() > 0;
        boolean rebuild = (g.getEdgeData() == null && g.getParentGraphId() != null) || (force && isLineageRow);
        if (!rebuild) {
            return g;
        }
        Graph copy = copyOf(g);
        copy.setEdgeData(graphLineageService.edgeData(g, force
                ? GraphLineageService.Mode.FORCE : GraphLineageService.Mode.STORED));
        return copy;
    }

    /** Persist rebuilt edge data onto a delta row: the prerequisite for rolling the middleware back. */
    public Graph materialize(Integer id) {
        Graph g = graphRepo.findById(id).orElse(null);
        if (g == null || g.getEdgeData() != null) {
            return g;
        }
        g.setEdgeData(graphLineageService.edgeData(g, GraphLineageService.Mode.STORED));
        return graphRepo.save(g);
    }

    private static Graph copyOf(Graph g) {
        Graph c = new Graph();
        c.setGraphId(g.getGraphId());
        c.setSubgraphSize(g.getSubgraphSize());
        c.setVertexCount(g.getVertexCount());
        c.setEdgeData(g.getEdgeData());
        c.setCliqueCount(g.getCliqueCount());
        c.setIdentifiedDate(g.getIdentifiedDate());
        c.setParentGraphId(g.getParentGraphId());
        c.setFlippedEdges(g.getFlippedEdges());
        c.setGraphHash(g.getGraphHash());
        c.setLineageDepth(g.getLineageDepth());
        return c;
    }
```

- [ ] **Step 4: Wire the controller**

In `GraphController.getGraphByGraphId`, add the parameter
`@RequestParam(defaultValue = "stored") String reconstruct` and change the lookup to
`graphService.getGraphByGraphId(id, reconstruct)`. Derive keeps working because it receives the
rebuilt base. Add:
```java
    @PutMapping("/{id}/materialize")
    public Graph materializeGraph(@PathVariable Integer id) {
        Graph graph = graphService.materialize(id);
        if (graph == null) {
            throw new ResponseStatusException(NOT_FOUND, "Graph not found");
        }
        return graph;
    }
```

- [ ] **Step 5: Run all mw tests**

Run: `docker run --rm -v "$PWD":/app -v "$HOME/.m2":/root/.m2 -w /app ramsey-jdk27-maven:local mvn -B -q test`
Expected: BUILD SUCCESS.

- [ ] **Step 6: Commit**

```bash
git add src/main/java/com/<private-domain>/ramsey/mw/service/GraphService.java src/main/java/com/<private-domain>/ramsey/mw/controller/GraphController.java src/test/java/com/<private-domain>/ramsey/mw/service/GraphServiceTest.java
git commit -m "Serve rebuilt edge data from GET /graphs/{id}; add materialize"
```

### Task 6: Integration check against the restore-drill DB, then deploy the mw

**Files:**
- Create: `ramsey-mw/database/lineage-integration-check.py`

**Interfaces:**
- Consumes: the drill DB `ramsey-db-drill` on `drill-net` (Task 1), which has the Task 2 columns
  from the rehearsal.

The unit tests mock the repository, so the JPQL projection and the real MySQL are proven here. This
writes **only to the drill DB**.

- [ ] **Step 1: Create the check script**

```python
"""Prove the new middleware's lineage handling against a real MySQL: the restore-drill copy.

Builds a synthetic chain through the API (one snapshot, then 1,200 deltas with snapshots every
500, including repeated edges), then reads every graph back with reconstruct=stored and =force and
checks the bits and their SHA-256 against what was written. Also checks the derive endpoint against
a rebuilt base, and that a broken chain returns 409.
"""
import hashlib, json, random, sys, urllib.error, urllib.request

API = f"http://localhost:{sys.argv[1]}/api/ramsey/graphs"
N = 282
E = N * (N - 1) // 2


def call(method, url, body=None):
    req = urllib.request.Request(url, method=method, data=json.dumps(body).encode() if body else None,
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def idx(a, b):
    a, b = min(a, b), max(a, b)
    return a * (2 * N - a - 1) // 2 + (b - a - 1)


rng = random.Random(7)
bits = [rng.choice("01") for _ in range(E)]
truth = {}
root = call("POST", API, {"vertexCount": N, "subgraphSize": 8, "cliqueCount": 99, "edgeData": "".join(bits),
                          "graphHash": hashlib.sha256("".join(bits).encode()).hexdigest(), "lineageDepth": 0})
truth[root["graphId"]] = "".join(bits)
parent, depth = root["graphId"], 0
for i in range(1, 1201):
    a, b = rng.randrange(N), rng.randrange(N)
    while b == a:
        b = rng.randrange(N)
    edges = [(a, b)] if i % 7 else [(a, b), (b, a)]          # every 7th is a self-cancelling pair
    for x, y in edges:
        k = idx(x, y)
        bits[k] = "1" if bits[k] == "0" else "0"
    s = "".join(bits)
    depth = 0 if i % 500 == 0 else depth + 1
    flips = "{" + ",".join(f"{{{x}:{y}}}" for x, y in edges) + "}"
    g = call("POST", API, {"vertexCount": N, "subgraphSize": 8, "cliqueCount": 99, "parentGraphId": parent,
                           "flippedEdges": flips, "lineageDepth": depth,
                           "graphHash": hashlib.sha256(s.encode()).hexdigest(),
                           "edgeData": s if depth == 0 else None})
    truth[g["graphId"]] = s
    parent = g["graphId"]

bad = 0
for gid, s in truth.items():
    for mode in ("stored", "force"):
        got = call("GET", f"{API}/{gid}?reconstruct={mode}")
        if got["edgeData"] != s or hashlib.sha256(got["edgeData"].encode()).hexdigest() != got["graphHash"]:
            bad += 1
            print("MISMATCH", gid, mode)
none = call("GET", f"{API}/{parent}?reconstruct=none")
derived = call("GET", f"{API}/{parent}?edgesToFlip=%7B%7B0:1%7D%7D")
expect = list(truth[parent]); k = idx(0, 1); expect[k] = "1" if expect[k] == "0" else "0"
orphan = call("POST", API, {"vertexCount": N, "subgraphSize": 8, "cliqueCount": 1, "parentGraphId": 2_000_000_000,
                            "flippedEdges": "{{0:1}}", "lineageDepth": 1})
try:
    call("GET", f"{API}/{orphan['graphId']}")
    broken = "NO ERROR (bad)"
except urllib.error.HTTPError as e:
    broken = str(e.code)
print(f"graphs {len(truth)}, mismatches {bad}, none-mode edgeData null: {none['edgeData'] is None}, "
      f"derive ok: {derived['edgeData'] == ''.join(expect)}, broken chain -> {broken}")
print("VERDICT:", "PASS" if bad == 0 and none["edgeData"] is None and derived["edgeData"] == "".join(expect) and broken == "409" else "FAIL")
```

- [ ] **Step 2: Build the image and run it against the drill DB on the isolated network**

```bash
cd ~/IdeaProjects/ramsey/ramsey-mw && docker build -q -t <user>/ramsey-mw:feature-graph-delta-lineage .
docker run -d --name redis-drill --network drill-net --network-alias redis docker.dragonflydb.io/dragonflydb/dragonfly:latest
ENVF=$(mktemp); chmod 600 "$ENVF"
docker inspect ramsey-ramsey-mw-1 --format '{{range .Config.Env}}{{println .}}{{end}}' | grep -E '^(DB_USER|DB_PASS|SPRING_PROFILES_ACTIVE|REDIS_PORT)=' > "$ENVF"
echo "REDIS_HOST=redis" >> "$ENVF"
docker run -d --name mw-drill --network drill-net -p 36014:8080 --memory 3g --env-file "$ENVF" <user>/ramsey-mw:feature-graph-delta-lineage
rm -f "$ENVF"
until [ "$(curl -s localhost:36014/actuator/health | jq -r .status)" = UP ]; do sleep 2; done
python3 database/lineage-integration-check.py 36014
```
Expected: `mismatches 0`, `none-mode edgeData null: True`, `derive ok: True`,
`broken chain -> 409`, `VERDICT: PASS`.

- [ ] **Step 3: Confirm unchanged behaviour for existing graphs**

```bash
for id in $(docker exec ramsey-db-drill mysql -uroot -pdrill -N ramsey-dev -e "select graph_id from graph where edge_data is not null order by rand() limit 50" 2>/dev/null); do
  a=$(curl -s localhost:36014/api/ramsey/graphs/$id | jq -S 'del(.parentGraphId,.flippedEdges,.graphHash,.lineageDepth)' | shasum)
  b=$(curl -s localhost:36000/api/ramsey/graphs/$id | jq -S . | shasum)
  [ "$a" = "$b" ] || echo "DIFF $id"; done; echo done
```
Expected: `done` with no `DIFF` lines. Any pruned-since-backup ids would show DIFF only on
`edgeData`; re-run with ids above the production prune line if needed.

- [ ] **Step 4: Tear down the mw/redis drill containers**

The DB drill container stays until the rollout ends: `docker rm -f mw-drill redis-drill`.

- [ ] **Step 5: PR, merge, deploy the mw (QM still old, so behaviour is unchanged)**

```bash
git add database/lineage-integration-check.py && git commit -m "Add lineage integration check"
git push -u origin feature/graph-delta-lineage
gh pr create --base develop --title "Graph delta lineage: middleware" --body "Middleware half of docs/superpowers/plans/2026-10-07-graph-delta-lineage.md: graph lineage fields, GraphBits flip routine, lineage replay (GraphLineageService; 409 on a broken chain), GET /graphs/{id}?reconstruct=none|stored|force, PUT /graphs/{id}/materialize. Backward compatible: pre-lineage rows unchanged. Verified: unit tests, and lineage-integration-check.py PASS against a restore of production (1,201-graph chain, stored + force, derive, 409); 50 random existing graphs identical to production."
gh pr merge --merge && git switch develop && git pull
docker build -q -t <user>/ramsey-mw:develop .
docker compose -p ramsey -f docker/main/ramsey-compose.yml up -d --no-deps --force-recreate ramsey-mw
```
Verify:
- health is UP within ~10 s
- stages keep advancing (`max(stage_id)` twice, 30 s apart)
- QM "Connection refused" errors appear only inside the restart window
- `curl -s localhost:36000/api/ramsey/graphs/<active base>?reconstruct=none | jq .lineageDepth`
  prints `null`

---

## Phase 3 — Queue manager (flagged, default OFF)

Work in `ramsey-queue-manager` on branch `feature/graph-delta-lineage`.

### Task 7: Config flag and lineage fields on the QM `Graph`

**Files:**
- Modify: `src/main/java/com/<private-domain>/ramsey/qm/config/RamseyConfig.java`
- Modify: `src/main/resources/application.yml`
- Modify: `src/main/java/com/<private-domain>/ramsey/qm/model/Graph.java`
- Modify: `src/main/java/com/<private-domain>/ramsey/qm/client/MiddlewareClient.java`
- Test: `src/test/java/com/<private-domain>/ramsey/qm/client/MiddlewareClientStoredGraphTest.java`

**Interfaces:**
- Produces:
  - `RamseyConfig.getGraphStorage(): RamseyConfig.GraphStorage`, with `getMode(): Mode` and
    `getCheckpointInterval(): int`
  - `enum RamseyConfig.GraphStorage.Mode { OFF, SHADOW, DELTA }`
  - QM `Graph` getters/setters for `parentGraphId`, `flippedEdges`, `graphHash`, `lineageDepth`
  - `MiddlewareClient.getStoredGraph(Integer id): Graph`, which sends `?reconstruct=none`

- [ ] **Step 1: Write the failing test**

```java
package <launchd-label>.ramsey.qm.client;

import <launchd-label>.ramsey.qm.config.RamseyConfig;
import <launchd-label>.ramsey.qm.model.Graph;
import org.junit.jupiter.api.Test;
import org.springframework.test.web.client.MockRestServiceServer;
import org.springframework.web.client.RestTemplate;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.Mockito.*;
import static org.springframework.http.MediaType.APPLICATION_JSON;
import static org.springframework.test.web.client.match.MockRestRequestMatchers.requestTo;
import static org.springframework.test.web.client.response.MockRestResponseCreators.withSuccess;

class MiddlewareClientStoredGraphTest {

    @Test
    void storedGraphAsksForNoRebuildAndMapsLineage() {
        RestTemplate rest = new RestTemplate();
        MockRestServiceServer server = MockRestServiceServer.bindTo(rest).build();
        RamseyConfig cfg = mock(RamseyConfig.class, RETURNS_DEEP_STUBS);
        when(cfg.getGraph().getUrl()).thenReturn("http://mw/api/ramsey/graphs");
        MiddlewareClient client = new MiddlewareClient(cfg, rest);
        server.expect(requestTo("http://mw/api/ramsey/graphs/9?reconstruct=none"))
                .andRespond(withSuccess("""
                        {"graphId":9,"parentGraphId":8,"flippedEdges":"{{0:1}}","graphHash":"ab","lineageDepth":3,"edgeData":null}
                        """, APPLICATION_JSON));

        Graph g = client.getStoredGraph(9);

        assertEquals(8, g.getParentGraphId());
        assertEquals("{{0:1}}", g.getFlippedEdges());
        assertEquals("ab", g.getGraphHash());
        assertEquals(3, g.getLineageDepth());
        assertNull(g.getEdgeData());
        server.verify();
    }

    @Test
    void graphStorageDefaultsToOffWithACheckpointEvery1000() {
        RamseyConfig.GraphStorage gs = new RamseyConfig.GraphStorage();
        assertEquals(RamseyConfig.GraphStorage.Mode.OFF, gs.getMode());
        assertEquals(1000, gs.getCheckpointInterval());
    }
}
```
If `MiddlewareClient`'s constructor reads more config getters than `getGraph().getUrl()`, deep
stubs return null for them, which is harmless here.

- [ ] **Step 2: Run it to verify it fails**

Run (from `ramsey-queue-manager`): `docker run --rm -v "$PWD":/app -v "$HOME/.m2":/root/.m2 -w /app ramsey-jdk27-maven:local mvn -B -q test -Dtest=MiddlewareClientStoredGraphTest`
Expected: compilation failure.

- [ ] **Step 3: Implement**

`RamseyConfig.java`: add the field `private GraphStorage graphStorage = new GraphStorage();` and
the nested class:
```java
    @Data
    public static class GraphStorage {
        /**
         * OFF: every graph stored in full via the middleware's derive call (pre-2026-10 behaviour).
         * SHADOW: derive locally; store every graph in full AND record its lineage (verification).
         * DELTA: store lineage only; full edge data on snapshots.
         */
        private Mode mode = Mode.OFF;
        /** Delta hops between full snapshots; bounds the middleware's replay when it rebuilds a graph. */
        private int checkpointInterval = 1000;

        public enum Mode { OFF, SHADOW, DELTA }
    }
```
`application.yml`, under `ramsey:`:
```yaml
  graph-storage:
    mode: ${GRAPH_STORAGE_MODE:OFF}
    checkpoint-interval: ${GRAPH_CHECKPOINT_INTERVAL:1000}
```
`model/Graph.java`: add the fields `private Integer parentGraphId; private String flippedEdges;
private String graphHash; private Integer lineageDepth;`.

`MiddlewareClient.java`, after `getGraphById`:
```java
    /** The graph row as stored: in DELTA mode most rows come back without edge data. */
    public Graph getStoredGraph(Integer id) {
        java.net.URI uri = UriComponentsBuilder.fromUriString(graphUrl + "/" + id)
                .queryParam("reconstruct", "none")
                .build()
                .toUri();
        return restTemplate.getForObject(uri, Graph.class);
    }
```

- [ ] **Step 4: Run all QM tests**

Run: `docker run --rm -v "$PWD":/app -v "$HOME/.m2":/root/.m2 -w /app ramsey-jdk27-maven:local mvn -B -q test`
Expected: BUILD SUCCESS; 46 existing tests plus 2 new.

- [ ] **Step 5: Commit**

```bash
git add src/main/java/com/<private-domain>/ramsey/qm/config/RamseyConfig.java src/main/resources/application.yml src/main/java/com/<private-domain>/ramsey/qm/model/Graph.java src/main/java/com/<private-domain>/ramsey/qm/client/MiddlewareClient.java src/test/java/com/<private-domain>/ramsey/qm/client/MiddlewareClientStoredGraphTest.java
git commit -m "Add GRAPH_STORAGE_MODE flag and graph lineage fields"
```

### Task 8: Derive graphs locally, and decide snapshots as a pure function

**Files:**
- Create: `src/main/java/com/<private-domain>/ramsey/qm/utility/GraphDeriver.java`
- Modify: `src/main/java/com/<private-domain>/ramsey/qm/utility/GraphHashUtil.java`
- Modify: `src/main/java/com/<private-domain>/ramsey/qm/service/ProgressionHistory.java`
  (add `knownIncumbentCount`)
- Test: `src/test/java/com/<private-domain>/ramsey/qm/utility/GraphDeriverTest.java`

**Interfaces:**
- Produces:
  - `GraphDeriver.derive(String edgeData, int vertexCount, List<Edge> edgesToFlip): String`
  - `GraphDeriver.isSnapshot(Integer baseDepth, int checkpointInterval, Long knownIncumbent, long cliqueCount): boolean`
  - `GraphHashUtil.edgeIndex(int v1, int v2, int vertexCount): int`, now public (renamed from the
    private `getEdgeIndex`)
  - `ProgressionHistory.knownIncumbentCount(int campaignId): Long`, null when unknown

- [ ] **Step 1: Write the failing test**

```java
package <launchd-label>.ramsey.qm.utility;

import <launchd-label>.ramsey.qm.model.Edge;
import <launchd-label>.ramsey.qm.model.Graph;
import org.junit.jupiter.api.Test;

import java.util.List;
import java.util.Random;

import static org.junit.jupiter.api.Assertions.*;

class GraphDeriverTest {

    private static Edge e(int a, int b) {
        Edge x = new Edge();
        x.setVertexOne(a);
        x.setVertexTwo(b);
        return x;
    }

    /** The middleware's deriveGraph index: a*(2n-a-1)/2 + (b-a-1). Must agree for every edge. */
    @Test
    void indexMatchesTheMiddlewareForEveryEdgeOf282() {
        int n = 282;
        for (int a = 0; a < n; a++) {
            for (int b = a + 1; b < n; b++) {
                assertEquals(a * (2 * n - a - 1) / 2 + (b - a - 1), GraphHashUtil.edgeIndex(a, b, n));
                assertEquals(GraphHashUtil.edgeIndex(a, b, n), GraphHashUtil.edgeIndex(b, a, n));
            }
        }
    }

    @Test
    void deriveFlipsExactlyTheListedEdges() {
        assertEquals("1000000001", GraphDeriver.derive("0000000000", 5, List.of(e(0, 1), e(3, 4))));
        assertEquals("0000000000", GraphDeriver.derive("0000000000", 5, List.of(e(1, 3), e(3, 1))));
    }

    /** The hash the QM records for novelty must be the hash of the graph it stores. */
    @Test
    void derivedHashEqualsHashOfDerivedBits() {
        Random rng = new Random(3);
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < 39_621; i++) sb.append(rng.nextBoolean() ? '1' : '0');
        Graph base = new Graph();
        base.setEdgeData(sb.toString());
        base.setVertexCount(282);
        List<Edge> flips = List.of(e(23, 281), e(193, 281));
        assertEquals(GraphHashUtil.computeHash(GraphDeriver.derive(sb.toString(), 282, flips)),
                GraphHashUtil.computeDerivedGraphHash(base, flips));
    }

    @Test
    void snapshotRules() {
        // base predates lineage -> every chain starts from a stored graph
        assertTrue(GraphDeriver.isSnapshot(null, 1000, 25_000L, 26_000));
        // checkpoint: the next depth would reach the interval
        assertTrue(GraphDeriver.isSnapshot(999, 1000, 25_000L, 26_000));
        assertFalse(GraphDeriver.isSnapshot(998, 1000, 25_000L, 26_000));
        // new campaign incumbent, or incumbent unknown (QM just started)
        assertTrue(GraphDeriver.isSnapshot(5, 1000, 25_439L, 25_438));
        assertTrue(GraphDeriver.isSnapshot(5, 1000, null, 26_000));
        // ties are not new records
        assertFalse(GraphDeriver.isSnapshot(5, 1000, 25_439L, 25_439));
    }
}
```

- [ ] **Step 2: Run it to verify it fails**

Run: `docker run --rm -v "$PWD":/app -v "$HOME/.m2":/root/.m2 -w /app ramsey-jdk27-maven:local mvn -B -q test -Dtest=GraphDeriverTest`
Expected: compilation failure.

- [ ] **Step 3: Implement**

In `GraphHashUtil.java`, rename `private static int getEdgeIndex(...)` to
`public static int edgeIndex(...)` with the body unchanged. Then replace the body of
`computeDerivedGraphHash` with:
```java
        return computeHash(GraphDeriver.derive(baseGraph.getEdgeData(), baseGraph.getVertexCount(), edgesToFlip));
```
`GraphDeriver.java`:
```java
package <launchd-label>.ramsey.qm.utility;

import <launchd-label>.ramsey.qm.model.Edge;

import java.util.List;

/** Builds a derived graph's edge string locally (no middleware round trip) and decides snapshots. */
public final class GraphDeriver {

    private GraphDeriver() {
    }

    public static String derive(String edgeData, int vertexCount, List<Edge> edgesToFlip) {
        char[] chars = edgeData.toCharArray();
        for (Edge edge : edgesToFlip) {
            int i = GraphHashUtil.edgeIndex(edge.getVertexOne(), edge.getVertexTwo(), vertexCount);
            chars[i] = chars[i] == '1' ? '0' : '1';
        }
        return new String(chars);
    }

    /**
     * Whether a new graph must store its full edge data. Snapshots start every chain (the base has
     * no lineage), bound replay length (checkpoints), and keep every campaign record durable
     * without lineage (a count below the known incumbent, or no incumbent known yet).
     */
    public static boolean isSnapshot(Integer baseDepth, int checkpointInterval, Long knownIncumbent, long cliqueCount) {
        if (baseDepth == null || baseDepth + 1 >= checkpointInterval) {
            return true;
        }
        return knownIncumbent == null || cliqueCount < knownIncumbent;
    }
}
```
`ProgressionHistory.java`: add
```java
    /** The incumbent count from the last refresh, or null if this campaign has not been read yet. */
    public Long knownIncumbentCount(int campaignId) {
        Summary s = summaries.get(campaignId);
        if (s == null) {
            return null;
        }
        Point p = s.incumbent();
        return p == null ? null : p.cliqueCount();
    }
```

- [ ] **Step 4: Run all QM tests**

Run: `docker run --rm -v "$PWD":/app -v "$HOME/.m2":/root/.m2 -w /app ramsey-jdk27-maven:local mvn -B -q test`
Expected: BUILD SUCCESS; `GraphHashUtilTest` still passes after the refactor.

- [ ] **Step 5: Commit**

```bash
git add src/main/java/com/<private-domain>/ramsey/qm/utility/GraphDeriver.java src/main/java/com/<private-domain>/ramsey/qm/utility/GraphHashUtil.java src/main/java/com/<private-domain>/ramsey/qm/service/ProgressionHistory.java src/test/java/com/<private-domain>/ramsey/qm/utility/GraphDeriverTest.java
git commit -m "Derive graphs locally and decide lineage snapshots"
```

### Task 9: Progression writes lineage under SHADOW/DELTA; base-graph cache; kicks; reseed by hash

**Files:**
- Modify: `src/main/java/com/<private-domain>/ramsey/qm/controller/StageProgressionMonitor.java`.
  The relevant methods are `checkStageForProgression` (~line 118), `progressStageWithHash`
  (~line 245), `perturbAndAdvance` (~line 595) and `reseedProcessedGraphHashes` (~line 765).
- Test: `src/test/java/com/<private-domain>/ramsey/qm/controller/GraphStorageModeTest.java`

**Interfaces:**
- Consumes: `GraphDeriver.derive/isSnapshot`, `GraphHashUtil.computeHash`,
  `ProgressionHistory.knownIncumbentCount` and `MiddlewareClient.getStoredGraph` (Tasks 7–8).
- Produces the observable behaviour per mode:

| Mode | mw derive call | POSTed graph | Redis `stage_config` |
|---|---|---|---|
| OFF | yes | full edge data, no lineage fields | from the POST response |
| SHADOW | no | full edge data plus lineage fields | always the full derived bits |
| DELTA | no | lineage fields; edge data only on snapshots | always the full derived bits |

- [ ] **Step 1: Write the failing test**

```java
package <launchd-label>.ramsey.qm.controller;

import <launchd-label>.ramsey.qm.client.MiddlewareClient;
import <launchd-label>.ramsey.qm.config.RamseyConfig;
import <launchd-label>.ramsey.qm.model.*;
import <launchd-label>.ramsey.qm.service.RedisQueueService;
import <launchd-label>.ramsey.qm.utility.GraphHashUtil;
import org.junit.jupiter.api.Test;
import org.mockito.ArgumentCaptor;

import java.util.List;

import static <launchd-label>.ramsey.qm.config.RamseyConfig.GraphStorage.Mode.*;
import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.ArgumentMatchers.*;
import static org.mockito.Mockito.*;

class GraphStorageModeTest {

    private final MiddlewareClient mw = mock(MiddlewareClient.class);
    private final RedisQueueService redis = mock(RedisQueueService.class);

    private RamseyConfig config(RamseyConfig.GraphStorage.Mode mode) {
        RamseyConfig cfg = mock(RamseyConfig.class);
        RamseyConfig.Stage stage = new RamseyConfig.Stage(); // immediate progression on improvement = true
        stage.setDefaultWorkEnumerationStrategy("SEQUENTIAL_WITH_SINGLES");
        when(cfg.getStage()).thenReturn(stage);
        RamseyConfig.GraphStorage gs = new RamseyConfig.GraphStorage();
        gs.setMode(mode);
        when(cfg.getGraphStorage()).thenReturn(gs);
        when(cfg.getPerturbation()).thenReturn(new RamseyConfig.Perturbation());
        return cfg;
    }

    /** A monitor whose progression history already knows campaign 10's incumbent count. */
    private StageProgressionMonitor monitorWithKnownIncumbent(RamseyConfig.GraphStorage.Mode mode, long incumbent) {
        StageProgressionMonitor m = new StageProgressionMonitor(mw, redis, config(mode));
        ProgressionPoint p = new ProgressionPoint();
        p.setStageId(1);
        p.setGraphId(1);
        p.setCliqueCount(incumbent);
        p.setDetails("source: EXHAUSTIVE");
        when(mw.getProgressionPage(eq(10), anyInt(), anyInt())).thenReturn(List.of(p));
        m.refreshProgressionHistory(10);
        return m;
    }

    private static Stage stage(int stageId, int baseGraphId, Stage.Status status) {
        Stage s = new Stage();
        s.setStageId(stageId);
        s.setBaseGraphId(baseGraphId);
        s.setCampaignId(10);
        s.setStatus(status);
        s.setWorkEnumerationStrategy("SEQUENTIAL_WITH_SINGLES");
        return s;
    }

    private static Graph base(int id, Integer depth) {
        Graph g = new Graph();
        g.setGraphId(id);
        g.setVertexCount(5);
        g.setSubgraphSize(3);
        g.setCliqueCount(100);
        g.setEdgeData("0000000000");
        g.setLineageDepth(depth);
        return g;
    }

    private static BestResult flipZeroOne(int baseGraphId, int count) {
        Edge e = new Edge();
        e.setVertexOne(0);
        e.setVertexTwo(1);
        BestResult b = new BestResult();
        b.setBaseGraphId(baseGraphId);
        b.setCliqueCount(count);
        b.setEdgesToFlip(List.of(e));
        return b;
    }

    /**
     * Stage stageId (on graph baseId) has an improvement flipping edge 0:1 to `count` cliques. The
     * advance saves graph savedId and creates stage nextStageId. baseGraph == null: no GET stub, so
     * a GET of baseId returns null (the test asserts the cache made it unnecessary).
     */
    private void stub(int stageId, int baseId, Graph baseGraph, int savedId, int nextStageId, int count) {
        when(mw.getActiveStages()).thenReturn(List.of(stage(stageId, baseId, Stage.Status.ACTIVE)));
        if (baseGraph != null) {
            when(mw.getGraphById(baseId)).thenReturn(baseGraph);
        }
        when(redis.getTopResults(stageId, 1)).thenReturn(List.of(flipZeroOne(baseId, count)));
        when(redis.isGraphAlreadyProcessed(anyString())).thenReturn(false);
        when(mw.createGraph(any())).thenAnswer(inv -> {
            Graph posted = inv.getArgument(0);
            Graph saved = new Graph();             // the mw echoes exactly what it stored
            saved.setGraphId(savedId);
            saved.setVertexCount(posted.getVertexCount());
            saved.setSubgraphSize(posted.getSubgraphSize());
            saved.setCliqueCount(posted.getCliqueCount());
            saved.setEdgeData(posted.getEdgeData());
            saved.setLineageDepth(posted.getLineageDepth());
            return saved;
        });
        when(mw.createStage(any())).thenReturn(stage(nextStageId, savedId, Stage.Status.INACTIVE));
    }

    private Graph lastPosted() {
        ArgumentCaptor<Graph> c = ArgumentCaptor.forClass(Graph.class);
        verify(mw, atLeastOnce()).createGraph(c.capture());
        return c.getValue();
    }

    @Test
    void offModeIsTodaysBehaviour() {
        Graph derived = base(0, null);
        derived.setEdgeData("1000000000");
        when(mw.getDerivedGraph(eq(7), anyString())).thenReturn(derived);
        stub(42, 7, base(7, null), 8, 43, 90);
        new StageProgressionMonitor(mw, redis, config(OFF)).checkForProgression();
        verify(mw).getDerivedGraph(7, "{{0:1}}");
        Graph posted = lastPosted();
        assertEquals("1000000000", posted.getEdgeData());
        assertNull(posted.getLineageDepth());
        assertNull(posted.getGraphHash());
    }

    @Test
    void shadowModeStoresFullBitsAndLineageWithoutTheDeriveCall() {
        stub(42, 7, base(7, 3), 8, 43, 90);                    // 90 > incumbent 50: not a record
        monitorWithKnownIncumbent(SHADOW, 50).checkForProgression();
        verify(mw, never()).getDerivedGraph(anyInt(), anyString());
        Graph posted = lastPosted();
        assertEquals("1000000000", posted.getEdgeData());
        assertEquals(7, posted.getParentGraphId());
        assertEquals("{{0:1}}", posted.getFlippedEdges());
        assertEquals(GraphHashUtil.computeHash("1000000000"), posted.getGraphHash());
        assertEquals(4, posted.getLineageDepth());
    }

    @Test
    void deltaModeSnapshotsWhenBaseHasNoLineage() {
        stub(42, 7, base(7, null), 8, 43, 90);
        monitorWithKnownIncumbent(DELTA, 50).checkForProgression();
        Graph posted = lastPosted();
        assertEquals(0, posted.getLineageDepth());
        assertEquals("1000000000", posted.getEdgeData());
    }

    @Test
    void deltaModeSnapshotsANewCampaignRecord() {
        stub(42, 7, base(7, 3), 8, 43, 40);                    // 40 < incumbent 50
        monitorWithKnownIncumbent(DELTA, 50).checkForProgression();
        assertEquals(0, lastPosted().getLineageDepth());
        assertEquals("1000000000", lastPosted().getEdgeData());
    }

    @Test
    void deltaModeAfterRestartUsesRebuiltBaseAndItsDepth() {
        stub(42, 7, base(7, 5), 8, 43, 90);                    // fresh monitor: graph 7 comes from GET
        monitorWithKnownIncumbent(DELTA, 50).checkForProgression();
        verify(mw).getGraphById(7);
        Graph posted = lastPosted();
        assertEquals(7, posted.getParentGraphId());
        assertEquals(6, posted.getLineageDepth());
        assertNull(posted.getEdgeData(), "an ordinary delta graph stores no edge data");
    }

    @Test
    void redisAlwaysGetsTheFullDerivedBits() {
        stub(42, 7, base(7, 3), 8, 43, 90);                    // ordinary delta: the POST carries no bits
        monitorWithKnownIncumbent(DELTA, 50).checkForProgression();
        ArgumentCaptor<Graph> g = ArgumentCaptor.forClass(Graph.class);
        verify(redis).initializeStageCounter(eq(43), eq(8), g.capture(), anyLong(), anyString());
        assertEquals("1000000000", g.getValue().getEdgeData());
    }

    @Test
    void secondAdvanceUsesTheCachedBaseInsteadOfAGet() {
        StageProgressionMonitor monitor = monitorWithKnownIncumbent(DELTA, 50);
        stub(42, 7, base(7, 3), 8, 43, 90);
        monitor.checkForProgression();                         // 42 -> 43 on new graph 8, cached
        stub(43, 8, null, 9, 44, 80);                          // graph 8 deliberately not GET-able
        clearInvocations(mw);
        monitor.checkForProgression();                         // 43 -> 44
        verify(mw, never()).getGraphById(8);
        Graph posted = lastPosted();
        assertEquals(8, posted.getParentGraphId());
        assertEquals(5, posted.getLineageDepth());
    }

    @Test
    void reseedPrefersTheStoredHash() {
        RamseyConfig cfg = config(DELTA);
        cfg.getStage().setCyclePreventionGraphLookbackCount(1);
        when(mw.getActiveStages()).thenReturn(List.of(stage(42, 7, Stage.Status.ACTIVE)));
        when(redis.hasStageConfig(42)).thenReturn(true);
        when(redis.isProcessedGraphHashesEmpty()).thenReturn(true);
        when(mw.getRecentStagesByCampaignIdAndStatus(10, Stage.Status.INACTIVE, 1))
                .thenReturn(List.of(stage(41, 6, Stage.Status.INACTIVE)));
        Graph stored = new Graph();
        stored.setGraphId(6);
        stored.setGraphHash("feed");
        when(mw.getStoredGraph(6)).thenReturn(stored);

        new StageProgressionMonitor(mw, redis, cfg).ensureActiveStageInitialized();

        verify(redis).addProcessedGraphHash("feed");
        verify(mw, never()).getGraphById(6);
    }
}
```

- [ ] **Step 2: Run it to verify it fails**

Run: `docker run --rm -v "$PWD":/app -v "$HOME/.m2":/root/.m2 -w /app ramsey-jdk27-maven:local mvn -B -q test -Dtest=GraphStorageModeTest`
Expected: compilation failure: `refreshProgressionHistory` and the lineage logic don't exist yet.

- [ ] **Step 3: Implement in `StageProgressionMonitor`**

Fields and helpers. Add near the other fields:
```java
    /**
     * Graphs this QM created, with full edge data, keyed by id: the next stage's base. Saves a 40 KB
     * GET (and, for delta rows, a middleware replay) on every progression check. Bounded.
     */
    private final Map<Integer, Graph> fullGraphCache = java.util.Collections.synchronizedMap(
            new java.util.LinkedHashMap<>(16, 0.75f, true) {
                @Override
                protected boolean removeEldestEntry(Map.Entry<Integer, Graph> eldest) {
                    return size() > 64;
                }
            });

    private RamseyConfig.GraphStorage.Mode storageMode() {
        RamseyConfig.GraphStorage gs = ramseyConfig.getGraphStorage();
        return gs == null ? RamseyConfig.GraphStorage.Mode.OFF : gs.getMode(); // null on test mocks
    }

    private Graph baseGraphFor(Stage stage) {
        if (storageMode() != RamseyConfig.GraphStorage.Mode.OFF) {
            Graph cached = fullGraphCache.get(stage.getBaseGraphId());
            if (cached != null) {
                return cached;
            }
        }
        return middlewareClient.getGraphById(stage.getBaseGraphId());
    }
```
Also add the package-private hook the tests use to load the known incumbent without running a
perturbation check:
```java
    void refreshProgressionHistory(int campaignId) {
        progressionHistory.refresh(campaignId);
    }
```

In `checkStageForProgression`, replace `middlewareClient.getGraphById(currentStage.getBaseGraphId())`
with `baseGraphFor(currentStage)`.

`progressStageWithHash`: rename the existing method to `progressStageFullStorage` (unchanged body)
and add:
```java
    private void progressStageWithHash(Stage currentStage, Graph baseGraph, BestResult bestResult, String graphHash) {
        RamseyConfig.GraphStorage.Mode mode = storageMode();
        boolean sameBase = bestResult.isSimulatedAnnealingResult()
                || baseGraph.getGraphId().equals(bestResult.getBaseGraphId());
        if (mode == RamseyConfig.GraphStorage.Mode.OFF || !sameBase || baseGraph.getEdgeData() == null) {
            progressStageFullStorage(currentStage, baseGraph, bestResult, graphHash);
            return;
        }
        Graph derived = new Graph();
        derived.setVertexCount(baseGraph.getVertexCount());
        derived.setSubgraphSize(baseGraph.getSubgraphSize());
        derived.setCliqueCount(bestResult.getCliqueCount());
        derived.setIdentifiedDate(new java.util.Date());
        derived.setGraphHash(graphHash);
        String fullBits;
        String source;
        if (bestResult.isSimulatedAnnealingResult()) {
            source = "SIMULATED_ANNEALING";
            fullBits = bestResult.getGraphBitstring();
            derived.setLineageDepth(0); // no flip list: always a snapshot
        } else {
            source = "EXHAUSTIVE";
            String edges = formatEdgesForUrl(bestResult.getEdgesToFlip());
            log.info("Progressing via EXHAUSTIVE result from base {} with edges {}", bestResult.getBaseGraphId(), edges);
            fullBits = GraphDeriver.derive(baseGraph.getEdgeData(), baseGraph.getVertexCount(), bestResult.getEdgesToFlip());
            derived.setParentGraphId(baseGraph.getGraphId());
            derived.setFlippedEdges(edges);
            boolean snapshot = GraphDeriver.isSnapshot(baseGraph.getLineageDepth(),
                    ramseyConfig.getGraphStorage().getCheckpointInterval(),
                    progressionHistory.knownIncumbentCount(currentStage.getCampaignId()),
                    bestResult.getCliqueCount());
            derived.setLineageDepth(snapshot ? 0 : baseGraph.getLineageDepth() + 1);
        }
        // SHADOW stores every graph in full (so it can be verified); DELTA only snapshots.
        boolean storeBits = mode == RamseyConfig.GraphStorage.Mode.SHADOW || derived.getLineageDepth() == 0;
        derived.setEdgeData(storeBits ? fullBits : null);

        redisQueueService.addProcessedGraphHash(graphHash);
        log.info("Saving derived graph with clique count {} (lineage depth {}, {})", bestResult.getCliqueCount(),
                derived.getLineageDepth(), storeBits ? "full" : "delta");
        Graph saved = middlewareClient.createGraph(derived);
        log.info("Created new graph with ID: {}", saved.getGraphId());
        saved.setEdgeData(fullBits); // the stage's Redis config and the next check need the full graph
        fullGraphCache.put(saved.getGraphId(), saved);
        switchToNewStage(currentStage, saved, "source: " + source);
    }
```
Add `import <launchd-label>.ramsey.qm.utility.GraphDeriver;`.

`perturbAndAdvance`: after `kickedGraph.setCliqueCount((int) cliqueCount);` add
```java
            if (storageMode() != RamseyConfig.GraphStorage.Mode.OFF) {
                kickedGraph.setGraphHash(hash);
                kickedGraph.setLineageDepth(0); // a kick seed is always a snapshot
            }
```
and after `Graph savedGraph = middlewareClient.createGraph(kickedGraph);` add
```java
            savedGraph.setEdgeData(kicked);
            fullGraphCache.put(savedGraph.getGraphId(), savedGraph);
```

`reseedProcessedGraphHashes`: replace the loop body with
```java
            Graph graph = middlewareClient.getStoredGraph(stage.getBaseGraphId());
            String hash = graph == null ? null
                    : graph.getGraphHash() != null ? graph.getGraphHash()
                    : graph.getEdgeData() != null ? GraphHashUtil.computeHash(graph.getEdgeData())
                    : null;
            if (hash != null) {
                redisQueueService.addProcessedGraphHash(hash);
                seeded++;
            }
```
This is safe in every mode: with an old mw, `reconstruct=none` is ignored, edge data is present,
and the hash is computed as today.

- [ ] **Step 4: Run all QM tests**

Run: `docker run --rm -v "$PWD":/app -v "$HOME/.m2":/root/.m2 -w /app ramsey-jdk27-maven:local mvn -B -q test`
Expected: BUILD SUCCESS: every existing test (mocks return a null `GraphStorage`, so they run in
OFF mode) plus the 7 new ones.

- [ ] **Step 5: Mutation checks (each must fail the named test, then revert)**

1. In `progressStageWithHash`, set `storeBits = true` unconditionally. Expected:
   `deltaModeAfterRestartUsesRebuiltBaseAndItsDepth` FAILS.
2. In `baseGraphFor`, return `middlewareClient.getGraphById(...)` unconditionally. Expected:
   `secondAdvanceUsesTheCachedBaseInsteadOfAGet` FAILS.
3. Remove `saved.setEdgeData(fullBits)`. Expected: `redisAlwaysGetsTheFullDerivedBits` FAILS,
   because the mw echo carries no bits for a delta row.
4. In `GraphDeriver.isSnapshot`, drop the `baseDepth == null` check (treat null as 0). Expected:
   `deltaModeSnapshotsWhenBaseHasNoLineage` FAILS, or throws an NPE.
5. In `GraphDeriver.isSnapshot`, change `cliqueCount < knownIncumbent` to `false`. Expected:
   `deltaModeSnapshotsANewCampaignRecord` FAILS.

- [ ] **Step 6: Commit**

```bash
git add src/main/java/com/<private-domain>/ramsey/qm/controller/StageProgressionMonitor.java src/test/java/com/<private-domain>/ramsey/qm/controller/GraphStorageModeTest.java
git commit -m "Write graph lineage under GRAPH_STORAGE_MODE=SHADOW|DELTA"
```

### Task 10: Boot check and deploy the QM in OFF mode (no behaviour change)

**Files:**
- Modify: `ramsey-mw/docker/main/ramsey-compose.yml` (ramsey-queue-manager `environment:`)

- [ ] **Step 1: Wiring boot check on an isolated network**

There is no `@SpringBootTest`, so prove the context starts:
```bash
cd ~/IdeaProjects/ramsey/ramsey-queue-manager && docker build -q -t <user>/ramsey-queue-manager:feature-graph-delta-lineage .
docker network create qm-isolated
docker run -d --name redis-throwaway --network qm-isolated --network-alias redis redis:7-alpine
docker run -d --name qm-wiring-check --network qm-isolated --memory 2g -e SPRING_PROFILES_ACTIVE=dev -e REDIS_HOST=redis -e REDIS_PORT=6379 -e GRAPH_STORAGE_MODE=DELTA <user>/ramsey-queue-manager:feature-graph-delta-lineage
sleep 25; docker logs qm-wiring-check 2>&1 | grep -E "Started Application|APPLICATION FAILED|BeanCreation"
docker rm -f qm-wiring-check redis-throwaway; docker network rm qm-isolated
```
Expected: `Started Application in ~1.5 seconds`. **It must never share `ramsey-net`**, because two
QMs would both act on stages.

- [ ] **Step 2: Add the flag to compose, set to OFF**

Under `ramsey-queue-manager.environment`:
```yaml
      # Graph storage (docs/superpowers/plans/2026-10-07-graph-delta-lineage.md):
      # OFF = full edge data on every graph via mw derive; SHADOW = full + lineage (verification);
      # DELTA = lineage only, full edge data on snapshots. Fallback to OFF at any time is safe.
      GRAPH_STORAGE_MODE: "OFF"
      GRAPH_CHECKPOINT_INTERVAL: 1000
```

- [ ] **Step 3: PR, merge, deploy (QM and compose)**

```bash
git push -u origin feature/graph-delta-lineage && gh pr create --base develop --title "Graph delta lineage: queue manager (flagged, default OFF)" --body "Queue-manager half of docs/superpowers/plans/2026-10-07-graph-delta-lineage.md, behind GRAPH_STORAGE_MODE (default OFF = unchanged behaviour). SHADOW/DELTA derive locally (no mw derive call), cache the new base, write parent + flips + hash + depth, store full bits on snapshots (no-lineage base, checkpoint every GRAPH_CHECKPOINT_INTERVAL, new record, kicks); Redis stage_config always gets full bits; reseed prefers graph_hash. Tests: GraphDeriverTest, GraphStorageModeTest (8), 5 mutations each caught; isolated boot check."
gh pr merge --merge && git switch develop && git pull && docker build -q -t <user>/ramsey-queue-manager:develop .
cd ../ramsey-mw && git add docker/main/ramsey-compose.yml && git commit -m "Add GRAPH_STORAGE_MODE (OFF) to the queue manager" && git push && gh pr create --base develop --title "Compose: GRAPH_STORAGE_MODE=OFF" --body "Adds GRAPH_STORAGE_MODE=OFF and GRAPH_CHECKPOINT_INTERVAL=1000 to the queue manager (no behaviour change). Rollout per docs/superpowers/plans/2026-10-07-graph-delta-lineage.md: OFF -> SHADOW (verified) -> DELTA; OFF is always a safe fallback." && gh pr merge --merge && git switch develop && git pull
docker compose -p ramsey -f docker/main/ramsey-compose.yml up -d --no-deps --force-recreate ramsey-queue-manager
```
Verify:
- `Started Application`, and the rehydrated kick state matches the line logged before the deploy
  (same kicks, last kick and streak)
- 0 errors after 2 minutes
- stage rate within noise of `baseline.txt`

---

## Phase 4 — Rollout

### Task 11: SHADOW mode for ≥24 h, verified

**Files:**
- Create: `ramsey-mw/database/verify-lineage.py`

**Interfaces:**
- Consumes: the mw `GET ?reconstruct=force|none` (Task 5).

- [ ] **Step 1: Create the verifier** (also used in DELTA mode and as the nightly guard)

```python
"""Verify graph lineage against what each row records.

SHADOW rows store full bits AND lineage: FORCE-rebuild must reproduce the stored bits exactly.
Every lineage row (SHADOW or DELTA) records graph_hash at creation: sha256(rebuilt) must match it.
  verify-lineage.py <sample-size> [mw-port]     # samples lineage rows written in the last 2 days
"""
import hashlib, json, subprocess, sys, urllib.request

n = int(sys.argv[1]); port = sys.argv[2] if len(sys.argv) > 2 else "36000"
API = f"http://localhost:{port}/api/ramsey/graphs"
q = (f"select graph_id from graph where lineage_depth is not null and identified_date > now() - interval 2 day "
     f"order by rand() limit {n}")
ids = subprocess.run(["docker", "exec", "ramsey-db-mysql", "sh", "-c",
                     capture_output=True, text=True, check=True).stdout.split()


def get(gid, mode):
    with urllib.request.urlopen(f"{API}/{gid}?reconstruct={mode}", timeout=60) as r:
        return json.load(r)


bad, depths, stored_checked = [], [], 0
for gid in ids:
    row, forced = get(gid, "none"), get(gid, "force")
    depths.append(row["lineageDepth"])
    if hashlib.sha256(forced["edgeData"].encode()).hexdigest() != row["graphHash"]:
        bad.append((gid, "hash"))
    if row["edgeData"] is not None:
        stored_checked += 1
        if row["edgeData"] != forced["edgeData"]:
            bad.append((gid, "bits"))
print(f"checked {len(ids)} rows (depth {min(depths, default=0)}..{max(depths, default=0)}), "
      f"{stored_checked} with stored bits; mismatches {len(bad)} {bad[:5]}")
print("VERDICT:", "PASS" if ids and not bad else "FAIL")
sys.exit(0 if ids and not bad else 1)
```

- [ ] **Step 2: Switch to SHADOW**

Set `GRAPH_STORAGE_MODE: "SHADOW"` in compose and recreate only the QM (command as in
Task 10 Step 3). Within 2 minutes the logs show `lineage depth N, full` with N climbing past 0, as
soon as the incumbent is known (≤1 perturbation check, 60 s).

- [ ] **Step 3: Verify after ≥24 h, spanning ≥2 checkpoints and ≥1 kick**

Run: `python3 ramsey-mw/database/verify-lineage.py 10000`
Expected:
- `checked 10000 rows (depth 0..999)`, with every row having stored bits
- `mismatches 0`, `VERDICT: PASS`

Also confirm there is a kick in the window:
`select count(*) from stage where details like 'PERTURBATION%' and created_date > now() - interval 1 day` ≥ 1.

- [ ] **Step 4: Measure SHADOW against the baseline** (perf protocol; m1 paused)

`python3 ramsey-mw/database/ssd_write_sampler.py 600` and the stage-rate query from Task 1 Step 8.
Expected:
- stage rate ≥ baseline, since the derive call and base GET are gone
- writes about equal to baseline, since full bits are still stored

### Task 12: Prune keeps snapshots (before DELTA)

**Files:**
- Modify: `ramsey-mw/database/prune-graph-edge-data.sh` (retention set, ~line 84)
- Modify: `ramsey-mw/database/README.md` (retention list)

- [ ] **Step 1: Add the snapshot rule to the retention set**

After the `-- 4. each campaign's incumbent` INSERT, add:
```sql
-- 5. every lineage snapshot: delta rows are rebuilt from these, so nulling one breaks its chain
INSERT IGNORE INTO keep_graphs
  SELECT graph_id FROM graph WHERE lineage_depth = 0;
```
In README "Retention set", add: `- every lineage snapshot (`lineage_depth = 0`): delta rows are
rebuilt from these`.

- [ ] **Step 2: Dry-run and assert**

```bash
bash ramsey-mw/database/prune-graph-edge-data.sh --dry-run
```
Expected: the dry run completes. The assertion query prints `0` before and must still print `0`
after the next real 04:15 run. Check it the next morning.

- [ ] **Step 3: Commit, PR, merge**

```bash
git add database/prune-graph-edge-data.sh database/README.md
git commit -m "Prune never nulls lineage snapshots"
```

### Task 13: DELTA mode, measured

- [ ] **Step 1: Switch**

Set `GRAPH_STORAGE_MODE: "DELTA"` and recreate the QM. Logs show `lineage depth N, delta` for
ordinary graphs and `... full` at checkpoints, kicks and records.

- [ ] **Step 2: Verify integrity after 1 h, and again the next day**

Run: `python3 ramsey-mw/database/verify-lineage.py 2000`
Expected: `mismatches 0`, `VERDICT: PASS`. In DELTA, `stored_checked` counts only snapshots. Every
row is hash-checked. Also run
`docker logs --since 1h ramsey-ramsey-mw-1 2>&1 | grep -c "cannot rebuild"`, which must print `0`.

- [ ] **Step 3: Measure** (perf protocol; adjacent SHADOW ↔ DELTA windows, m1 paused)

Expected:
- MySQL InnoDB data plus redo **≤ 15 GB/day**, down from ~67
- device writes noticeably lower than `baseline.txt`
- stage rate ≥ the SHADOW window, within noise
- a QM advance (`Progressing ...` to `Stage progression complete`) **≤ 10 ms median**, down from
  ~13 ms

- [ ] **Step 4: Abort check**

Any trigger from the Fallback Strategy → set SHADOW (or OFF) and recreate the QM.

### Task 14: Fallback tooling (materialize script), dry-run it

**Files:**
- Create: `ramsey-mw/database/materialize-graphs.sh`

- [ ] **Step 1: Create it**

```bash
#!/bin/bash
# Prerequisite for rolling the middleware back (fallback L2): write full edge data onto every delta
# graph the old stack can read: each ACTIVE stage's base and the last 5,000 stage bases per
# campaign (CYCLE_PREVENTION_GRAPH_LOOKBACK_COUNT). Incumbents and kick seeds are already snapshots.
#   ./materialize-graphs.sh [--dry-run]
set -euo pipefail
DRY="${1:-}"
  select distinct g.graph_id from graph g join (
    select base_graph_id from stage where status = \"ACTIVE\"
    union select base_graph_id from (select s.base_graph_id, row_number() over (partition by s.campaign_id order by s.stage_id desc) rn
                                     from stage s join stage a on a.campaign_id = s.campaign_id and a.status = \"ACTIVE\") t where rn <= 5000
  ) need on need.base_graph_id = g.graph_id
  where g.edge_data is null and g.lineage_depth is not null"' 2>/dev/null)
echo "delta graphs to materialize: $(echo "$IDS" | grep -c . || true)"
[ "$DRY" = "--dry-run" ] && exit 0
n=0; for id in $IDS; do
  curl -sf -X PUT "http://localhost:36000/api/ramsey/graphs/$id/materialize" >/dev/null && n=$((n+1)); done
echo "materialized $n"
echo "still missing: $left"; [ "$left" = "0" ]
```

- [ ] **Step 2: Dry run in DELTA mode**

Run: `bash ramsey-mw/database/materialize-graphs.sh --dry-run`
Expected: a count of a few thousand, at most `5000 × active campaigns`. **Do not run it for real
unless executing L2.**

- [ ] **Step 3: Commit, PR, merge**

```bash
git add database/materialize-graphs.sh database/verify-lineage.py && git commit -m "Add lineage verification and materialize (fallback L2) scripts"
```

### Task 15: Full-restore runbook (L4), documented, not executed

**Files:**
- Modify: `ramsey-mw/database/README.md` (new section "Restoring from a backup")

- [ ] **Step 1: Add the runbook section**

```markdown
## Restoring from a backup (last resort)

Backups: `~/Ramsey/Backups/<date>-<label>/` — `mysql.sql.zst`, `mysql-checksums.txt`, `hwm.txt`,
`dragonfly-data/`, `redis-pre.json`, `images.txt`, `git-heads.txt`.

1. Pause every fleet (`POST /api/ramsey/fleets/<platform>/pause`) and stop the QM:
   `docker stop ramsey-ramsey-queue-manager-1`.
2. Roll images back to the backup's `images.txt` (`docker tag <id> <user>/<repo>:develop`).
   (the dump contains CREATE DATABASE). Re-create grants for `ramsey-user-dev` if missing. Verify
   with the queries in `backup-mysql.sh` against `mysql-checksums.txt`.
4. Redis: `docker stop ramsey-redis-1`; replace the volume contents:
   `docker run --rm -v ramsey_dragonfly-data:/data -v <backup>/dragonfly-data:/src alpine sh -c 'rm -rf /data/* && cp -a /src/. /data/'`;
   `docker start ramsey-redis-1`; run `compare_fingerprints.py redis-pre.json <fresh>` → LOSSLESS.
5. Recreate mw then QM via compose; the QM's `ensureActiveStageInitialized` re-seeds any missing
   stage config. Resume fleets (check `campaignId` first). Stages created after the backup are gone;
   the search continues from the restored ACTIVE stage.
```

- [ ] **Step 2: Commit, PR, merge**

```bash
git add database/README.md && git commit -m "Document full restore from backup"
```

### Task 16: Close-out (≥7 days after DELTA)

- [ ] **Step 1:** Re-run `verify-lineage.py 10000` (PASS) and the SSD sampler; record the numbers
  in `memory/project_ssd_wear.md` and in this plan's header.
- [ ] **Step 2: Optional disk reclaim**

`graph.ibd` was 22.2 GB. After a fresh backup (Task 1 Steps 2–3), run
`ALTER TABLE \`ramsey-dev\`.graph FORCE, ALGORITHM=INPLACE, LOCK=NONE` off-peak. It needs free
space about equal to the live data and runs online, and it should return ~20 GB.
- [ ] **Step 3:** Remove the drill DB: `docker rm -f ramsey-db-drill && docker network rm drill-net`.
- [ ] **Step 4:** Update `ramsey/CLAUDE.md` (Database Schema) with one line each on lineage and
  `GRAPH_STORAGE_MODE`.

---

## Appendix A — `ramsey-mw/database/ssd_write_sampler.py`

```python
"""Attribute SSD writes over a window: SMART (device truth), macOS per-process disk I/O
(proc_pid_rusage), Docker per-container block I/O, and MySQL InnoDB counters.
Usage: ssd_write_sampler.py SECONDS        (needs: brew install smartmontools)
"""
import ctypes, re, subprocess, sys, time

libproc = ctypes.CDLL("/usr/lib/libproc.dylib")


class RusageInfoV2(ctypes.Structure):
    _fields_ = [("ri_uuid", ctypes.c_uint8 * 16)] + [(n, ctypes.c_uint64) for n in (
        "user_time", "system_time", "pkg_idle_wkups", "interrupt_wkups", "pageins", "wired_size",
        "resident_size", "phys_footprint", "proc_start_abstime", "proc_exit_abstime",
        "child_user_time", "child_system_time", "child_pkg_idle_wkups", "child_interrupt_wkups",
        "child_pageins", "child_elapsed_abstime", "diskio_bytesread", "diskio_byteswritten")]


def processes():
    out = subprocess.run(["ps", "-axo", "pid=,comm="], capture_output=True, text=True).stdout
    procs = {}
    for line in out.splitlines():
        pid, _, comm = line.strip().partition(" ")
        info = RusageInfoV2()
        if libproc.proc_pid_rusage(int(pid), 2, ctypes.byref(info)) == 0:
            procs[int(pid)] = (comm.strip(), info.diskio_byteswritten)
    return procs


def smart():
    out = subprocess.run(["smartctl", "-A", "disk0"], capture_output=True, text=True).stdout
    return int(re.search(r"Data Units Written:\s+([\d,]+)", out)[1].replace(",", "")) * 512_000


UNITS = {"B": 1, "kB": 1e3, "KB": 1e3, "MB": 1e6, "GB": 1e9, "TB": 1e12, "KiB": 1024, "MiB": 1024**2, "GiB": 1024**3}


def to_bytes(s):
    m = re.match(r"([\d.]+)\s*([A-Za-z]+)", s.strip())
    return float(m[1]) * UNITS[m[2]] if m else 0.0


def docker_blockio():
    out = subprocess.run(["docker", "stats", "--no-stream", "--format", "{{.Name}}\t{{.BlockIO}}"],
                         capture_output=True, text=True).stdout
    return {l.split("\t")[0]: to_bytes(l.split("\t")[1].split("/")[1]) for l in out.splitlines() if "\t" in l}


def mysql():
    out = subprocess.run(["docker", "exec", "ramsey-db-mysql", "sh", "-c",
                          '(\\"Innodb_data_written\\",\\"Innodb_os_log_written\\")"'],
                         capture_output=True, text=True).stdout
    return {l.split("\t")[0]: int(l.split("\t")[1]) for l in out.splitlines() if "\t" in l}


def snap():
    return {"t": time.time(), "smart": smart(), "procs": processes(), "docker": docker_blockio(), "mysql": mysql()}


a = snap(); time.sleep(int(sys.argv[1])); b = snap()
day = 86400 / (b["t"] - a["t"])
print(f"window {b['t'] - a['t']:.0f}s")
print(f"SMART device writes: {(b['smart'] - a['smart']) * day / 1e9:.1f} GB/day")
rows = sorted(((w - a["procs"][p][1], c) for p, (c, w) in b["procs"].items()
               if p in a["procs"] and a["procs"][p][0] == c and w > a["procs"][p][1]), reverse=True)
for dw, c in rows[:8]:
    print(f"  {dw * day / 1e9:8.2f} GB/day  {c[-60:]}")
for n in sorted(b["docker"]):
    dw = b["docker"][n] - a["docker"].get(n, 0)
    if dw > 1e6:
        print(f"  {dw * day / 1e9:8.2f} GB/day  container {n}")
m = {k: (b["mysql"][k] - a["mysql"][k]) * day / 1e9 for k in b["mysql"]}
print(f"MySQL InnoDB: data {m.get('Innodb_data_written', 0):.1f} GB/day, redo {m.get('Innodb_os_log_written', 0):.1f} GB/day")
```

## Appendix B — JDK 27 test container

If `ramsey-jdk27-maven:local` is missing (`docker image inspect ramsey-jdk27-maven:local`), build
it from a scratch directory:
```bash
mkdir -p /tmp/jdk27mvn && printf 'FROM bellsoft/liberica-openjdk-debian:27\nCOPY --from=maven:3.9 /usr/share/maven /usr/share/maven\nENV MAVEN_HOME=/usr/share/maven PATH="/usr/share/maven/bin:${PATH}"\n' > /tmp/jdk27mvn/Dockerfile
docker build -q -t ramsey-jdk27-maven:local /tmp/jdk27mvn
```
Alternative: `brew install maven`. JDK 27 is already the default `java` via
`~/Library/Java/JavaVirtualMachines/homebrew-openjdk.jdk`. Then run plain `mvn -B test`.

## Effort and order

| Phase | Work | Calendar |
|---|---|---|
| 0 Backups | ~1 h, run just after 04:15 | Day 1 morning |
| 1 Schema | 15 min | Day 1 |
| 2 Middleware | ~0.5 day, including the integration check | Day 1 |
| 3 Queue manager | ~0.5–1 day | Day 1–2 |
| 4 SHADOW | ≥24 h of soak, then 30 min to verify | Day 2–3 |
| 4 DELTA | 1 h to switch and measure; next-day verify | Day 3–4 |
| Close-out | 1 h | Day 10+ |
