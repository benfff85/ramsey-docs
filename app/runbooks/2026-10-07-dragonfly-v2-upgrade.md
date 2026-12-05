# Dragonfly 1.39.0 → 2.0.0 Upgrade Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Move the production Redis (`ramsey-redis-1`, Dragonfly) from v1.39.0 to v2.0.0, the latest
release and a new major, with no data loss, a drilled rollback, and measured before/after performance.

**Architecture:**
1. First, pin the image tag so nothing upgrades by accident.
2. Then prove compatibility offline, on throwaway copies of a real snapshot:
   - v2.0.0 loads 1.39.0's data, keys and values unchanged (lossless).
   - The worker's Redis code (Lua scripts, TTLs) behaves the same against v2.
   - Whether 1.39.0 can load a snapshot *written by* v2.0.0. That decides which rollback applies.
3. Only then upgrade production, using the existing lossless restart procedure: pause the fleets,
   fingerprint, SAVE, back up, recreate, fingerprint, compare.

**Tech Stack:**
- Dragonfly (Redis 7.4-compatible) in Docker under OrbStack on the M4 Max, compose project `ramsey`.
- Clients:
  - Rust `redis` crate 1.7.1, in the worker.
  - Spring Data Redis (Lettuce) on Boot 4.1.1, in the QM, mw and UI.

**Spec:** none. The source is the owner's request of 2026-10-07: "Start a plan to upgrade dragonfly to the
latest (new major) version, don't execute yet". The Goal and Global Constraints below are the authority.

## Facts (2026-10-07)

| | |
|---|---|
| Running | `df-v1.39.0` (redis_version 7.4.0), digest `sha256:0fa01a2b929e…` = upstream tag `v1.39.0` |
| Compose image | `docker.dragonflydb.io/dragonflydb/dragonfly:latest`, **unpinned** |
| Upstream `:latest` | **already v2.0.0** (`sha256:7426fdb31ddc…`, arm64 + amd64). Any `docker compose pull` or pulling redeploy upgrades Dragonfly silently on the next recreate |
| Releases since ours | v1.40.0 (08-04), v1.40.1, v1.40.2, **v2.0.0 (2026-09-16)** |
| Flags | `--maxmemory 7gb --snapshot_cron "0 */8 * * *" --dbfilename dump --dir /data`, `stop_grace_period: 2m`, `mem_limit: 8g` |
| Data | 32,588 keys, used_memory 761 MiB; snapshot 419 MB on volume `ramsey_dragonfly-data` (`dump-0009.dfs` = 342 MB is `processed_graph_hashes`) |
| Snapshot stall | 1.39.0 at the 16:00Z cron: **13.42 s** stage gap (stage 5073091); `last_success_save_duration_sec` 13 |
| Pub/sub subscribers | `stage_advanced` 24 (16 M4 workers plus 8 idle M1 workers), `best_result_events` 1, `stage_exhausted_events` 1 (QM) |
| Client reconnect | Worker `watch_stage_advances` re-subscribes every 2 s. QM `RedisMessageListenerContainer` recovers automatically. |

**Upstream changes that touch what we use:**
- **v1.40.0 #7823**: "tagged chunk serialization" is on by default for snapshots. Snapshots written by
  ≥1.40 may not load on 1.39.0. Task 3 Step 6 tests this directly.
- **v2.0.0 #8189**: EXPIRE with several flags now requires every flag to hold. We call EXPIRE with no
  flags (worker Lua and `cmd("EXPIRE")`), so we expect no effect. Task 3 verifies it.
- **v2.0.0 #8108**: EVALSHA returns NOSCRIPT for a sha that only has SCRIPT FLAGS set. The `redis`
  crate's `Script` already falls back from EVALSHA to EVAL on NOSCRIPT. Task 3 verifies it.
- **v2.0.0 #8140 / #8005**: lower snapshot-serialization cost, and serializer buffers are released.
  These might change the 13 s stall. Task 3 and Task 5 measure it.
- **#8013 OAHSet-by-default was reverted by #8257** before 2.0.0 shipped. SETs keep the StringSet
  encoding, so `processed_graph_hashes` is unaffected.
- No flag we use is removed or renamed. The deprecations are `--huffman_table` and the fixed-length
  replication backlog, neither of which we use.

## Global Constraints

- **Never push compose to Portainer without explicit confirmation from the owner.** Deploys here are local:
  `docker compose -p ramsey -f ramsey-mw/docker/main/ramsey-compose.yml up -d --no-deps --force-recreate redis`.
- Recover `MYSQL_PASSWORD` from the running mw:
  Never store it or print it.
- **Never `FLUSHALL`.** Never hand-edit `stage_config`.
- Pin exact tags (`v1.39.0`, `v2.0.0`), never `latest`.
- Pause every fleet with a campaign before touching production Redis. `m1` stays PAUSED regardless
  ([[reference_m1_ssh]]: it costs −42%).
- Never `git add -A` in the worker repo. Add files by name.
- Inside `sh -c "…"`, use `-D ramsey-dev`, never a backticked schema name (backticks are
  command-substituted).
- Run multi-line scripts via `python3`/`subprocess` or a file. The Bash tool's command rewriting
  returned empty `docker exec` output for `bash script.sh` on 2026-10-07.
- Backups go in `B=~/Ramsey/Backups/<YYYY-MM-DD>-pre-dragonfly-v2` (221 GiB free; one copy is ~420 MB).

## Review Focus

1. **Pub/sub after the restart.** Each subscriber must re-subscribe on its own. A worker that silently
   stops hearing `stage_advanced` keeps working on superseded stages. Task 4 Step 6 compares
   `PUBSUB NUMSUB` before and after.
2. **The `processed_graph_hashes` contents.** The cycle-prevention set must come back member-for-member.
   The fingerprint digest covers it. Task 4 Step 5 also spot-checks `SISMEMBER` of the 5 newest graph
   hashes from MySQL.
3. **TTLs across the load.** Per-stage keys keep their 1 h TTL, and `processed_total:10` must stay at
   TTL −1 (never expiring). The fingerprint records TTLs. Task 4 Step 5 checks `processed_total:10`
   explicitly.
4. **The worker's Lua claim/record scripts and EXPIRE behave the same on v2.** Task 2 makes the live
   tests targetable and Task 3 Step 4 runs them against the v2 drill.
5. **The snapshot cron still fires under v2, and the stall it causes.** A silently ignored
   `--snapshot_cron` would leave production with no snapshot until shutdown. Task 5 Step 2 checks the
   `.dfs` mtimes advance at the next cron and measures the stall.

## Fallback ladder (lowest first)

**REVERSE = PASS** (Task 3 Step 6, 2026-10-07): v1.39.0 loads a snapshot that v2.0.0 wrote, losslessly.
L1 is the rollback. L2 is only for when L1 fails to load.

| Level | When | Action | Data loss |
|---|---|---|---|
| L0 | Before Task 4 | Nothing has changed in production (Tasks 1–3 are a no-op pin, a test-only change and offline drills) | none |
| L1 | After Task 4 (REVERSE PASS) | Runbook below: pause → guarded readings → SAVE → copy v2's state aside → `v1.39.0` → recreate → fingerprint compare | none |
| L2 | L1 did not load, or v2 is crash-looping | Runbook below: pause → guarded readings → copy what is on the volume aside → restore the pre-upgrade backup → `v1.39.0` → replay from MySQL | only per-stage keys with 1 h TTLs and hoist tables, which the workers rebuild |

Both runbooks need no plan context, and their dangerous parts were rehearsed on 2026-10-07 (final-review
fixes I1 and I2). Readings are **validated**: a v2 that is loading, crash-looping or gone answers
`get` with an empty string, `LOADING …` or a connection error. Writing that back would break every
worker's `INCRBY processed_total:10`, which silently stops `stage_exhausted_events`. A non-numeric
reading therefore falls back to the value recorded at upgrade time.

**Shared setup (run first in every shell):**
```bash
B=~/Ramsey/Backups/2026-10-07-pre-dragonfly-v2; R=~/IdeaProjects/ramsey; S=$R/.claude/skills/ramsey-redis
IMG_OLD=docker.dragonflydb.io/dragonflydb/dragonfly:v1.39.0
num() { v=$(docker exec ramsey-redis-1 redis-cli "$@" 2>/dev/null | tr -d '\r'); printf '%s' "$v" | grep -qE '^[0-9]+$' && echo "$v"; }
recreate_old() {
  sed -i '' 's|dragonflydb/dragonfly:v2.0.0|dragonflydb/dragonfly:v1.39.0|' $R/ramsey-mw/docker/main/ramsey-compose.yml
  docker compose -p ramsey -f $R/ramsey-mw/docker/main/ramsey-compose.yml up -d --no-deps --force-recreate redis
  until [ "$(docker exec ramsey-redis-1 redis-cli info persistence 2>/dev/null | sed -n 's/^loading:\([0-9]\).*/\1/p')" = "0" ]; do sleep 1; done
  docker exec ramsey-redis-1 redis-cli info server | grep dragonfly_version     # expect df-v1.39.0
}
finish() {   # subscribers, resume, record the compose revert
  sleep 30; docker exec ramsey-redis-1 redis-cli pubsub numsub stage_advanced best_result_events stage_exhausted_events | paste - - | diff - $B/numsub-pre.txt && echo "SUBSCRIBERS RESTORED"
  curl -s -X POST localhost:36000/api/ramsey/fleets/m4-max/resume
  cd $R/ramsey-mw && git switch -c chore/dragonfly-rollback && git add docker/main/ramsey-compose.yml \
    && git commit -m "Roll Dragonfly back to v1.39.0" && gh pr create --base develop --fill && gh pr merge --merge
}
```

**L1 runbook (no data loss):**
```bash
curl -s -X POST localhost:36000/api/ramsey/fleets/m4-max/pause; sleep 10
pt=$(num get processed_total:10); echo "${pt:?v2 not answering: use L2}" > $B/rollback-processed_total.txt
num scard processed_graph_hashes > $B/rollback-scard.txt
python3 $S/redis_fingerprint.py $B/pre-rollback.json
docker exec ramsey-redis-1 redis-cli SAVE                                     # expect OK
docker exec ramsey-redis-1 sh -c 'ls /data/*.tmp 2>/dev/null | wc -l'         # expect 0
docker cp ramsey-redis-1:/data $B/dragonfly-data-at-rollback                  # v2's state, before anything stops
recreate_old
python3 $S/redis_fingerprint.py $B/post-rollback.json && python3 $S/compare_fingerprints.py $B/pre-rollback.json $B/post-rollback.json   # expect VERDICT: LOSSLESS
finish
```
If the load fails or the compare is not LOSSLESS, go to L2. Do not `docker stop` first: the copy above
is already safe in `$B`.

**L2 runbook (restore the pre-upgrade backup, replay from MySQL):**
```bash
curl -s -X POST localhost:36000/api/ramsey/fleets/m4-max/pause; sleep 10
pt=$(num get processed_total:10); [ -n "$pt" ] || pt=$(awk '$1=="processed_total"{print $2}' $B/upgrade-hwm.txt)
sc=$(num scard processed_graph_hashes); [ -n "$sc" ] || sc=$(awk '$1=="scard"{print $2}' $B/upgrade-hwm.txt)
echo "$pt" > $B/rollback-processed_total.txt; echo "$sc" > $B/rollback-scard.txt
docker stop ramsey-redis-1
docker cp ramsey-redis-1:/data $B/dragonfly-data-at-l2                        # whatever is on the volume now
# --mount (unlike -v) refuses a missing source. The guard refuses an incomplete one. Only then wipe.
docker run --rm --entrypoint sh -v ramsey_dragonfly-data:/data \
  --mount type=bind,src="$B/dragonfly-data-pre-upgrade",dst=/src,readonly $IMG_OLD -c \
  '[ -f /src/dump-summary.dfs ] && [ "$(ls /src/dump-*.dfs | wc -l)" -eq 17 ] || { echo "REFUSING: /src is not a complete 17-file snapshot"; exit 3; }; rm -rf /data/* && cp -a /src/. /data/ && chown -R 999:999 /data && echo "restored $(ls /data | wc -l) files"'
recreate_old
GM=$(awk '$1=="graph_max"{print $2}' $B/upgrade-hwm.txt)
  | xargs -n 1000 docker exec ramsey-redis-1 redis-cli sadd processed_graph_hashes > /dev/null
# (xargs batches, not redis-cli --pipe: 1.39.0 has the --pipe sentinel-timeout bug that v2.0.0 #8244 fixed)
docker exec ramsey-redis-1 redis-cli set processed_total:10 "$pt"
echo "scard now $(docker exec ramsey-redis-1 redis-cli scard processed_graph_hashes), before rollback $sc"
AS=$(curl -s localhost:36000/api/ramsey/fleets/m4-max/active-stage | python3 -c "import json,sys; print(json.load(sys.stdin)['stageId'])")
sleep 10; docker exec ramsey-redis-1 redis-cli exists stage_config:$AS            # expect 1 (the QM recreates it every 5 s)
finish
```
- **Expected:** "restored 17 files", and SCARD now equals SCARD before the rollback. Every graph
  hash the QM adds has a graph row: the final review measured +3,165 members against +3,165 rows.
- `$B/dragonfly-data-at-l2` and `$B/dragonfly-data-at-rollback` keep the v2-era state for later
  analysis.
- The `stage_*` keys from the backup that never expire come back as orphans. Clean them with
  `python3 $S/redis_orphans.py`.


### Task 1: Pin the Dragonfly image (defuse `:latest`)

A no-op for the running container: the tag changes but the digest stays the same. This removes the
risk that an unrelated pull or redeploy upgrades Redis without the backup and drills.

**Files:**
- Modify: `ramsey-mw/docker/main/ramsey-compose.yml` (the `redis:` service `image:` line)

**Interfaces:**
- Produces: compose pinned to `docker.dragonflydb.io/dragonflydb/dragonfly:v1.39.0`. Task 4 changes
  that one line to `v2.0.0`, and L1/L2 change it back.

- [ ] **Step 1: Prove the running image IS upstream v1.39.0**

```bash
docker inspect ramsey-redis-1 --format '{{.Image}}' | xargs docker image inspect --format '{{index .RepoDigests 0}}'
docker buildx imagetools inspect docker.dragonflydb.io/dragonflydb/dragonfly:v1.39.0 --format '{{json .Manifest}}' | python3 -c "import json,sys; print(json.load(sys.stdin)['digest'])"
```
Expected: both print `sha256:0fa01a2b929e704c7a9300d23e7f52002ebd39e90996fb8bb63826aed92fa06f`.

- [ ] **Step 2: Pull the pinned tag and keep a local rollback copy that survives a registry outage**

```bash
docker pull docker.dragonflydb.io/dragonflydb/dragonfly:v1.39.0
docker pull docker.dragonflydb.io/dragonflydb/dragonfly:v2.0.0
docker tag docker.dragonflydb.io/dragonflydb/dragonfly:v1.39.0 ramsey-local/dragonfly:rollback-v1.39.0
docker image inspect --format '{{.Id}}' docker.dragonflydb.io/dragonflydb/dragonfly:v1.39.0 "$(docker inspect ramsey-redis-1 --format '{{.Image}}')"
```
Expected: the last command prints the same image id twice.

- [ ] **Step 3: Pin the compose line**

In `ramsey-mw/docker/main/ramsey-compose.yml`, `redis:` service, replace
`    image: docker.dragonflydb.io/dragonflydb/dragonfly:latest` with:
```yaml
    # Pinned: upstream :latest moved to v2.0.0 on 2026-09-16. Upgrade only via
    # docs/superpowers/plans/2026-10-07-dragonfly-v2-upgrade.md (backup + lossless procedure).
    image: docker.dragonflydb.io/dragonflydb/dragonfly:v1.39.0
```

- [ ] **Step 4: Verify compose resolves it, and do NOT recreate**

```bash
docker compose -p ramsey -f ramsey-mw/docker/main/ramsey-compose.yml config --images | grep dragonfly
```
Expected: `docker.dragonflydb.io/dragonflydb/dragonfly:v1.39.0`. Do not run `up` for `redis` here.

- [ ] **Step 5: Commit, PR, merge** (ramsey-mw)

```bash
cd ~/IdeaProjects/ramsey/ramsey-mw && git switch -c chore/pin-dragonfly
git add docker/main/ramsey-compose.yml
git commit -m "Pin Dragonfly to v1.39.0: upstream :latest is now v2.0.0"
gh pr create --base develop --fill && gh pr merge --merge
```
The Portainer stack copy still says `:latest`. **Ask the owner** whether to push the compose file to
Portainer (THE RULE). Until he does, a Portainer redeploy that pulls images would upgrade Redis.

---

### Task 2: Make the worker's live-Redis tests targetable (test-only)

The `#[ignore]` live tests in `ramsey-worker-rust/src/redis_client.rs` exercise the worker's Lua
claim/record scripts and TTL refresh against a real server. `test_client()` hardcodes production,
`127.0.0.1:36002`. Task 3 needs to run them against the v2 drill.

**Files:**
- Modify: `ramsey-worker-rust/src/redis_client.rs` (`test_client()`, ~line 875)

**Interfaces:**
- Produces: env var `RAMSEY_TEST_REDIS_PORT` (default `36002`). Task 3 Step 4 consumes it.

- [ ] **Step 1: Show the env var is currently ignored (RED)**

Run: `cd ~/IdeaProjects/ramsey/ramsey-worker-rust && RAMSEY_TEST_REDIS_PORT=1 cargo test --release --lib redis_client -- --ignored 2>&1 | grep "test result"`
Expected: `test result: ok. 5 passed`. That's the bug: it ran against production although port 1 was
requested.

- [ ] **Step 2: Implement**

Replace `test_client()` with:
```rust
    /// The live server these `--ignored` tests run against: production (36002) by default, or a
    /// restore-drill instance via RAMSEY_TEST_REDIS_PORT (e.g. a Dragonfly upgrade drill).
    async fn test_client() -> RedisClient {
        let port: u16 = std::env::var("RAMSEY_TEST_REDIS_PORT")
            .ok()
            .and_then(|p| p.parse().ok())
            .unwrap_or(36002);
        RedisClient::new("127.0.0.1", port)
            .await
            .unwrap_or_else(|e| panic!("live Redis on 127.0.0.1:{port} required for --ignored tests: {e}"))
    }
```

- [ ] **Step 3: GREEN, both ways**

Run: `RAMSEY_TEST_REDIS_PORT=1 cargo test --release --lib redis_client -- --ignored 2>&1 | grep -E "test result|127.0.0.1:1"`
Expected: `FAILED`, with panics naming `127.0.0.1:1`.

Run: `cargo test --release --lib redis_client -- --ignored 2>&1 | grep "test result"`
Expected: `test result: ok. 5 passed` (the default is still production).

Run the whole suite: `cargo test --release 2>&1 | grep "test result"`. Expected: every line `ok`.

- [ ] **Step 4: Commit, PR, merge** (worker repo; add the file by name)

```bash
git switch -c test/redis-port-override
git add src/redis_client.rs
git commit -m "Let the live Redis tests target another port (RAMSEY_TEST_REDIS_PORT)"
gh pr create --base develop --fill && gh pr merge --merge
```
This changes no production binary behaviour; the native GPU fleet's `target/release` binary does not
need a rebuild.

---

### Task 3: Offline compatibility drill (no production impact)

All work happens on copies, on ports 36012–36014, on an isolated network. Production keeps running.
The drill instances use M4 CPU during loads and saves (~15 s bursts), which is acceptable.

**Files:**
- Create (not in git): `$B/drill-results.txt`

**Interfaces:**
- Consumes: Task 2's `RAMSEY_TEST_REDIS_PORT`. Also `redis_fingerprint.py <out.json> [port]` and
  `compare_fingerprints.py <a.json> <b.json>`, both in `ramsey/.claude/skills/ramsey-redis/`.
- Produces: `REVERSE=PASS|FAIL` in `$B/drill-results.txt`, which selects L1 or L2. Also `drill-new`
  snapshot stall and memory numbers, which Task 5 compares against.

- [ ] **Step 1: Copy the latest completed snapshot**

```bash
B=~/Ramsey/Backups/$(date +%F)-pre-dragonfly-v2; mkdir -p "$B"; S=~/IdeaProjects/ramsey/.claude/skills/ramsey-redis
docker exec ramsey-redis-1 redis-cli info persistence | grep -E "^saving:|last_success_save:"
docker exec ramsey-redis-1 sh -c 'ls /data/*.tmp 2>/dev/null | wc -l'
docker cp ramsey-redis-1:/data "$B/drill-src"
for c in old new; do cp -R "$B/drill-src" /tmp/df-$c && chmod -R a+rwX /tmp/df-$c; done
docker run --rm --entrypoint id docker.dragonflydb.io/dragonflydb/dragonfly:v2.0.0 dfly
docker network create df-drill
```
Expected:
- `saving:0`, and `0` for the `.tmp` count.
- 17 files in `drill-src` (summary plus 16 shards).
- `uid=999(dfly)`, which L2's `chown` relies on.

- [ ] **Step 2: v1.39.0 loads its own snapshot (control)**

```bash
docker run -d --name df-drill-old --network df-drill -p 36012:6379 -v /tmp/df-old:/data \
  docker.dragonflydb.io/dragonflydb/dragonfly:v1.39.0 dragonfly --maxmemory 7gb --dbfilename dump --dir /data
until [ "$(docker exec df-drill-old redis-cli info persistence | sed -n 's/^loading:\([0-9]\).*/\1/p')" = "0" ]; do sleep 1; done
python3 $S/redis_fingerprint.py "$B/old.json" 36012
docker exec df-drill-old redis-cli info memory | grep '^used_memory_human' | tee -a "$B/drill-results.txt"
```
Expected: about 32k keys fingerprinted, and `used_memory_human` near 761 MiB.

- [ ] **Step 3: v2.0.0 loads the same 1.39.0 snapshot (forward compatibility)**

```bash
docker run -d --name df-drill-new --network df-drill -p 36013:6379 -v /tmp/df-new:/data \
  docker.dragonflydb.io/dragonflydb/dragonfly:v2.0.0 dragonfly --maxmemory 7gb --dbfilename dump --dir /data
until [ "$(docker exec df-drill-new redis-cli info persistence | sed -n 's/^loading:\([0-9]\).*/\1/p')" = "0" ]; do sleep 1; done
docker logs df-drill-new 2>&1 | grep -iE "error|unknown|deprecat|fail" | head
docker exec df-drill-new redis-cli info server | grep dragonfly_version
python3 $S/redis_fingerprint.py "$B/new.json" 36013
python3 $S/compare_fingerprints.py "$B/old.json" "$B/new.json" | tee -a "$B/drill-results.txt"
docker exec df-drill-new redis-cli info memory | grep '^used_memory_human' | tee -a "$B/drill-results.txt"
```
Expected:
- The log grep prints nothing.
- `dragonfly_version:df-v2.0.0`.
- `LOST: 0  CHANGED: 0` and `VERDICT: LOSSLESS`. Keys whose 1 h TTL ran out between the two loads are
  reported as expired, which is fine.
- Memory within ±15% of drill-old.
- **Gate: any LOST or CHANGED key, or a load error, means stop and report to the owner. Do not continue to
  Task 4.**

- [ ] **Step 4: The worker's Redis code behaves the same against v2 (Review Focus 4)**

```bash
cd ~/IdeaProjects/ramsey/ramsey-worker-rust
RAMSEY_TEST_REDIS_PORT=36013 cargo test --release --lib redis_client -- --ignored 2>&1 | grep -E "test result|panicked"
RAMSEY_TEST_REDIS_PORT=36012 cargo test --release --lib redis_client -- --ignored 2>&1 | grep -E "test result|panicked"
```
Expected: `test result: ok. 5 passed` on both: v2 (36013) and the 1.39.0 control (36012).

Then smoke the commands the QM, mw and UI use, on 36013:
```bash
r() { docker exec df-drill-new redis-cli "$@"; }
r sadd drill:set a b; r sismember drill:set a; r scard drill:set; r smembers drill:set
r lpush drill:list x y; r llen drill:list; r rpop drill:list
r set drill:k v ex 60; r ttl drill:k; r expire drill:k 120; r ttl drill:k
r zadd drill:z 5 m; r zrange drill:z 0 0 withscores; r zrank drill:z m
r del drill:set drill:list drill:k drill:z
docker exec df-drill-new redis-cli subscribe drill:ch > /tmp/df-sub.txt & P=$!; sleep 1; r publish drill:ch hello; sleep 1; kill $P; tail -1 /tmp/df-sub.txt; rm -f /tmp/df-sub.txt
```
Expected:
- `2`, `1`, `2`, `a b` (any order).
- `2`, `2`, `x`.
- `OK`, `60`, `1`, `120`.
- `1`, `m 5`, `0`.
- `4`.
- `1` (one subscriber received it), then `hello` as the subscriber's last line.

- [ ] **Step 5: Snapshot stall on identical data, old vs new**

For each of 36012 and 36013, run `python3 $B/snapshot_stall.py <port>` (Appendix A).
Expected: one line per version:
`port <p>: BGSAVE <s> s, worst SISMEMBER during save <ms> ms, last_success_save_duration_sec <n>`.
Append both lines to `$B/drill-results.txt`. Old should be near the production figure (~13 s).

- [ ] **Step 6: Reverse compatibility — can 1.39.0 load what 2.0.0 writes? (decides L1 vs L2)**

```bash
docker exec df-drill-new redis-cli SAVE
docker exec df-drill-new sh -c 'ls /data/*.tmp 2>/dev/null | wc -l'
python3 $S/redis_fingerprint.py "$B/new-after-save.json" 36013
docker rm -f df-drill-new
cp -R /tmp/df-new /tmp/df-rev && chmod -R a+rwX /tmp/df-rev
docker run -d --name df-drill-rev --network df-drill -p 36014:6379 -v /tmp/df-rev:/data \
  docker.dragonflydb.io/dragonflydb/dragonfly:v1.39.0 dragonfly --maxmemory 7gb --dbfilename dump --dir /data
sleep 10; docker logs df-drill-rev 2>&1 | grep -iE "error|fail|unsupported|corrupt" | head
python3 $S/redis_fingerprint.py "$B/rev.json" 36014 && python3 $S/compare_fingerprints.py "$B/new-after-save.json" "$B/rev.json"
```
Expected, one of two outcomes:
- **REVERSE PASS:** the load succeeds, then `VERDICT: LOSSLESS`. Write `REVERSE=PASS` to
  `$B/drill-results.txt`. L1 applies.
- **REVERSE FAIL:** a load error, or LOST > 0. Write `REVERSE=FAIL`. Only L2 applies after the upgrade.

Either result is acceptable: this step only selects the fallback.

- [ ] **Step 7: Clean up the drill**

```bash
docker rm -f df-drill-old df-drill-rev 2>/dev/null; docker network rm df-drill
rm -rf /tmp/df-old /tmp/df-new /tmp/df-rev
cat "$B/drill-results.txt"
```
Keep `$B/drill-src` until Task 6.

---

### Task 4: Production upgrade (fleet pause ≈ 1–2 min)

Shell state does not persist between steps. Start every step's shell with
`B=~/Ramsey/Backups/<date of Task 3>-pre-dragonfly-v2; S=~/IdeaProjects/ramsey/.claude/skills/ramsey-redis`.

**Files:**
- Modify: `ramsey-mw/docker/main/ramsey-compose.yml` (`v1.39.0` → `v2.0.0`, the line Task 1 pinned)
- Create (not in git): `$B/pre.json`, `$B/post.json`, `$B/upgrade-hwm.txt`, `$B/numsub-pre.txt`,
  `$B/dragonfly-data-pre-upgrade/`, `$B/baseline-rate.txt`

**Interfaces:**
- Consumes:
  - Task 1's pinned line.
  - Task 3's `VERDICT: LOSSLESS` gate.
  - `fleet_rate.py` (Appendix B), saved as `$B/fleet_rate.py`.
- Produces:
  - `$B/dragonfly-data-pre-upgrade/` (L2's source).
  - `$B/upgrade-hwm.txt` with `graph_max`, `scard`, `processed_total` (L2's replay bounds).
  - `$B/baseline-rate.txt` (Task 5's comparison).

- [ ] **Step 1: Baseline throughput, 10 minutes, fleet as-is**

Run: `python3 $B/fleet_rate.py 600 baseline-v1.39 | tee $B/baseline-rate.txt`
Expected: one line with `M u/s` and `stages/s`, in the range of recent figures (~2,500 M u/s,
~6.5 stages/s).

- [ ] **Step 2: Pause and quiesce**

```bash
curl -s localhost:36000/api/ramsey/fleets   # note every fleet with a campaignId and RUNNING
curl -s -X POST localhost:36000/api/ramsey/fleets/m4-max/pause
for i in 1 2 3; do echo "$(docker exec ramsey-redis-1 redis-cli get processed_total:10) $(docker exec ramsey-redis-1 redis-cli scard processed_graph_hashes)"; sleep 3; done
```
Expected: three identical lines. `m1` is already PAUSED; `vast-ai` has `campaignId: null`.

- [ ] **Step 3: Record, fingerprint, SAVE, back up**

```bash
docker exec ramsey-redis-1 redis-cli pubsub numsub stage_advanced best_result_events stage_exhausted_events | paste - - | tee $B/numsub-pre.txt
  echo "scard $(docker exec ramsey-redis-1 redis-cli scard processed_graph_hashes)"
  echo "processed_total $(docker exec ramsey-redis-1 redis-cli get processed_total:10)"; } | tee $B/upgrade-hwm.txt
python3 $S/redis_fingerprint.py $B/pre.json
docker exec ramsey-redis-1 redis-cli SAVE
docker exec ramsey-redis-1 sh -c 'ls /data/*.tmp 2>/dev/null | wc -l'
docker cp ramsey-redis-1:/data $B/dragonfly-data-pre-upgrade && ls -la $B/dragonfly-data-pre-upgrade | tail -3
```
Expected:
- `numsub` is `stage_advanced 24`, `best_result_events 1`, `stage_exhausted_events 1` (or whatever
  is current; it is the reference).
- `SAVE` prints `OK` in ~13–16 s.
- `0` for the `.tmp` count.
- 17 `.dfs` files in the backup, with today's timestamp.

- [ ] **Step 4: Switch the image and recreate**

In `ramsey-mw/docker/main/ramsey-compose.yml`, change `dragonfly:v1.39.0` to `dragonfly:v2.0.0`.
```bash
docker compose -p ramsey -f ramsey-mw/docker/main/ramsey-compose.yml up -d --no-deps --force-recreate redis
until [ "$(docker exec ramsey-redis-1 redis-cli info persistence 2>/dev/null | sed -n 's/^loading:\([0-9]\).*/\1/p')" = "0" ]; do sleep 1; done
docker exec ramsey-redis-1 redis-cli info server | grep dragonfly_version
docker logs ramsey-redis-1 2>&1 | grep -iE "error|unknown|deprecat|fail" | head
```
Expected: `dragonfly_version:df-v2.0.0`, and the log grep prints nothing. The old container's
shutdown save (up to 2 min grace) runs first, so the recreate can take ~20 s.

- [ ] **Step 5: Lossless check, plus the Review Focus 2/3 spot checks**

```bash
python3 $S/redis_fingerprint.py $B/post.json && python3 $S/compare_fingerprints.py $B/pre.json $B/post.json
docker exec ramsey-redis-1 redis-cli ttl processed_total:10
  | while read h; do docker exec ramsey-redis-1 redis-cli sismember processed_graph_hashes "$h"; done | tr '\n' ' '
```
Expected:
- `LOST: 0  CHANGED: 0` and `VERDICT: LOSSLESS`.
- `-1`.
- `1 1 1 1 1`.
- **Anything else means: do not resume. Apply L1 or L2 per `$B/drill-results.txt`.**

- [ ] **Step 6: Resume and verify the clients (Review Focus 1)**

```bash
curl -s -X POST localhost:36000/api/ramsey/fleets/m4-max/resume
sleep 30
docker exec ramsey-redis-1 redis-cli pubsub numsub stage_advanced best_result_events stage_exhausted_events | paste - - | diff - $B/numsub-pre.txt && echo "SUBSCRIBERS RESTORED"
a=$(docker exec ramsey-redis-1 redis-cli get processed_total:10); sleep 10; b=$(docker exec ramsey-redis-1 redis-cli get processed_total:10); echo "climbing: $((b-a))"
docker logs --since 2m ramsey-ramsey-queue-manager-1 2>&1 | grep -ciE "redis.*(exception|error)|RedisConnection"
```
Expected:
- `SUBSCRIBERS RESTORED`.
- `climbing:` greater than 10^9.
- `0` from the QM log grep.

If `stage_advanced` is short, the missing subscribers are workers. Recreate the Docker workers
(`… up -d --no-deps --force-recreate --scale ramsey-worker-rust=6 ramsey-worker-rust`), or restart
the native fleet with `launchctl kickstart -k gui/$(id -u)/<launchd-label>.ramsey.gpu-fleet`, then
re-run the check.

- [ ] **Step 7: Commit, PR, merge**

```bash
cd ~/IdeaProjects/ramsey/ramsey-mw && git switch -c chore/dragonfly-v2
git add docker/main/ramsey-compose.yml
git commit -m "Upgrade Dragonfly v1.39.0 -> v2.0.0 (drilled lossless, fallback in the plan)"
gh pr create --base develop --fill && gh pr merge --merge
```

---

### Task 5: Post-upgrade measurement (Review Focus 5)

**Files:**
- Create (not in git): `$B/after-rate.txt`, `$B/snapshot-stall-v2.txt`

**Interfaces:**
- Consumes: `$B/baseline-rate.txt` (Task 4 Step 1). Also the 13.42 s 1.39.0 stall baseline (Facts)
  and the Task 3 Step 5 drill numbers.

- [ ] **Step 1: Throughput after a 4-minute warm-up**

Wait 4 minutes after Task 4 Step 6, then run
`python3 $B/fleet_rate.py 600 after-v2.0 | tee $B/after-rate.txt`.
Expected: within ±3% of `baseline-rate.txt`, which is the noise floor for adjacent 10-minute windows.
If v2 is worse by more than 3%, report both lines to the owner **before** any rollback: a perf-only
regression is his call. A correctness problem is not, and goes straight to L1/L2.

- [ ] **Step 2: The next cron snapshot (00:00Z, 08:00Z or 16:00Z) fires, and its stall**

Within 5 minutes after the next cron time `T` (UTC, e.g. `2026-10-08 00:00:00`):
```bash
docker exec ramsey-redis-1 sh -c 'ls -la --time-style=+%FT%TZ /data | head -4'
docker exec ramsey-redis-1 redis-cli info persistence | grep -E "last_success_save:|last_success_save_duration_sec"
```
Expected:
- `.dfs` mtimes equal T (plus seconds).
- `last_success_save` = T in epoch seconds.
- The max gap printed is the v2 stall. Record it against 13.42 s (1.39.0). Any value is acceptable;
  the point is to know it. A snapshot that did **not** fire is a failure: fix `--snapshot_cron`
  before leaving v2 running overnight.

- [ ] **Step 3: Memory after 1 h**

Run: `docker exec ramsey-redis-1 redis-cli info memory | grep -E '^used_memory_human|^used_memory_peak_human'`
Expected: within ±15% of 761 MiB, plus normal growth (`processed_graph_hashes` grows ~42 MB/day).

---

### Task 6: Close-out

**Files:**
- Modify: `ramsey/.claude/skills/ramsey-redis/SKILL.md` (header line and a new "Version / upgrades"
  section)
- Modify: memory `project_ssd_wear.md` only if the snapshot behaviour changed

- [ ] **Step 1: Skill update**

In `SKILL.md`, change the first paragraph's container line to say
`Dragonfly **v2.0.0** (pinned in compose; never \`:latest\`)`. Add a section:
```markdown
## Version / upgrades

Pinned in `ramsey-mw/docker/main/ramsey-compose.yml`. Upgraded v1.39.0 → v2.0.0 on <date>
(plan: docs/superpowers/plans/2026-10-07-dragonfly-v2-upgrade.md). Reverse compatibility
(old version loading a snapshot the new one wrote): <REVERSE result from $B/drill-results.txt>.
Snapshot stall at the cron: v1.39.0 13.4 s → v2.0.0 <Task 5 Step 2>.
An upgrade is a restart: use the lossless procedure above, with a fingerprint compare and the
drill first. The worker's live tests can target a drill: `RAMSEY_TEST_REDIS_PORT=<port>`.
```
Commit in the ramsey root if it is under git; it is not today, so the edit stands on disk.

- [ ] **Step 2: Remove drill leftovers, keep the backup 7 days**

```bash
rm -rf "$B/drill-src"; docker image ls docker.dragonflydb.io/dragonflydb/dragonfly
```
Keep `$B/dragonfly-data-pre-upgrade` and `ramsey-local/dragonfly:rollback-v1.39.0` for 7 days,
then delete both.

- [ ] **Step 3: Portainer**

Ask the owner whether to push the compose file to Portainer stack 7 (THE RULE). Its copy still references
`:latest` (Task 1).

---

## Appendix A: `snapshot_stall.py` (save as `$B/snapshot_stall.py`)

```python
"""BGSAVE on a Dragonfly instance and the worst SISMEMBER latency on the big set while it runs.
   snapshot_stall.py PORT"""
import socket, sys, time
port = int(sys.argv[1])
def conn():
    s = socket.create_connection(("127.0.0.1", port)); s.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1); return s
def cmd(s, *a):
    s.sendall(("*%d\r\n" % len(a) + "".join("$%d\r\n%s\r\n" % (len(x), x) for x in a)).encode())
    return s.recv(1 << 16).decode(errors="replace")
c, probe = conn(), conn()
t0 = time.time(); cmd(c, "BGSAVE"); worst = 0.0
while True:
    t = time.perf_counter(); cmd(probe, "SISMEMBER", "processed_graph_hashes", "x"); worst = max(worst, time.perf_counter() - t)
    info = cmd(c, "INFO", "persistence")
    if "saving:0" in info and time.time() - t0 > 1: break
    time.sleep(0.05)
dur = [l.split(":")[1].strip() for l in info.splitlines() if l.startswith("last_success_save_duration_sec")]
print(f"port {port}: BGSAVE {time.time() - t0:.1f} s, worst SISMEMBER during save {worst * 1000:.0f} ms, "
      f"last_success_save_duration_sec {dur[0] if dur else '?'}")
```

## Appendix B: `fleet_rate.py` (save as `$B/fleet_rate.py`)

```python
"""Campaign-10 fleet rate over one window: processed_total delta and stage count.
   fleet_rate.py SECONDS LABEL"""
import datetime, subprocess, sys, time
secs, label = int(sys.argv[1]), sys.argv[2]
def total():
    return int(subprocess.run(["docker", "exec", "ramsey-redis-1", "redis-cli", "get", "processed_total:10"],
                              capture_output=True, text=True).stdout.strip())
start = datetime.datetime.now(datetime.UTC); t0, p0 = time.time(), total()
time.sleep(secs)
t1, p1 = time.time(), total(); end = datetime.datetime.now(datetime.UTC)
f = "%Y-%m-%d %H:%M:%S"
q = (f"select count(*), sum(gap > 4) from (select timestampdiff(microsecond, lag(created_date) over (order by stage_id), "
     f"created_date)/1e6 gap from stage where campaign_id=10 and created_date >= '{start.strftime(f)}' "
     f"and created_date < '{end.strftime(f)}') t")
out = subprocess.run(["docker", "exec", "ramsey-db-mysql", "sh", "-c",
                     capture_output=True, text=True).stdout.split()
dt = t1 - t0
print(f"{label}: {start:%H:%M:%S}..{end:%H:%M:%S}Z | {(p1 - p0) / dt / 1e6:,.0f} M u/s | "
      f"{int(out[0]) / dt:.2f} stages/s | stalls>4s {out[1]}")
```
