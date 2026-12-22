# Ramsey project architecture and mid-2026 campaign state

> **Finished** · 2026-05-25 to 2026-07-02 · [Working notes, 2026](README.md) · [Home](../../README.md)
>
> **In short:** Describes the four services, Redis keys and work flow, and campaign state as of July 2026: campaign 11 local, campaign 10 remote; best 282-graph 25,840 (graph 8644).
>
> *Kept as written: “now”, “running” and “open” below mean then.*

Ramsey is a distributed computing system for finding graphs with small maximum clique numbers. It explores graph mutations (edge flips) using Bron-Kerbosch across parallel workers.

**Why:** Searching for Ramsey number R(8,8) — 288-vertex graphs with no 8-clique.

**How to apply:** Use this context when answering questions about the system or suggesting changes.

## Services (4 total, each a separate git repo)

| Service | Language | Role | External Port |
|---------|----------|------|---------------|
| ramsey-mw | Java/Spring Boot | REST API + MySQL persistence | 36000 |
| ramsey-queue-manager | Java/Spring Boot (no web) | Stage progression + Redis work seeding | — |
| ramsey-worker-rust | Rust | Compute workers (exhaustive search) | — |
| ramsey-ui | Python/Streamlit | Dashboard | 36003 |

## Git Repos
Each service lives at `ramsey/<service>/` and has its own remote at `github.com/benfff85/ramsey-<service>`. They are **separate repos**, not a monorepo.

## Key Redis Keys
- `stage_work_index:{stageId}` — atomic counter for exhaustive work distribution
- `stage_config:{stageId}` — JSON stage config (graph snapshot + total pairs)
- `best_results:{stageId}` — sorted set (score = clique_count), holds top-N results
- `processed_count:{stageId}` — total work units processed

## Work Distribution Flow
1. Queue Manager seeds `stage_work_index:{stageId}` and `stage_config:{stageId}` in Redis
2. Exhaustive workers atomically claim batches via Lua INCRBY script
3. Queue Manager monitors `best_results`, advances stage when improvement found

## MySQL Tables
`campaign`, `stage`, `graph`, `work_result`, `client`

## Spring Profiles
- `local` — connects to `127.0.0.1:36001`
- `dev` — connects to `ramsey-db-mysql:3306`

**CURRENT STATE 2026-07-02 — FLEET SPLIT: CAMPAIGN 11 (multi-seed) local, CAMPAIGN 10 remote.** Local 14 workers + new compose service `ramsey-queue-manager-11` drive campaign 11 (seed graph 15346 = opt_9, 27,104 mono-8, first of 5 diverse Paley+1 seeds — see [[multiseed-basin-program]]); campaign 10 remains ACTIVE, driven by the original QM + the remote machine's workers (~50 min/stage). Best-ever 282-graph is still **25,840 (graph 8644, 2026-06-16)**. Two QMs concurrently = verified safe (campaign-scoped everything; global `processed_graph_hashes` is add-only).

**Prior state 2026-06-14 — RE-SEEDED to CAMPAIGN 10 (construction).** Active campaign is now **10**, seeded from **Paley(281)+row-optimized-vertex = 27,401 mono-8-cliques** (graph 8389) and **descending** via balanced-pair moves (27.4K → 27.2K within minutes). **Campaign 2 (best 775,642) is RETIRED/INACTIVE** — it had wandered ~28× worse than the construction. Best-known 282-graph is now the campaign-10 lineage (~27K, dropping), NOT 775,642. Reseed mechanics: stopped workers+QM, inserted graph/campaign/stage, set campaign 2 INACTIVE, `RAMSEY_CAMPAIGN_ID` 2→10 in compose, redeployed stack 7. See [[paley-extension-beats-campaign]] and the consolidated doc `ramsey-mw/docs/investigations/search-status-2026-06-14.md` (READ FIRST — full findings + do-not-retry list). Strategy `DUAL_EDGE_CARDINALITY_WITH_SINGLES`. 14 workers. 

**Prior milestone (2026-06-12):** both-colors singles shipped; campaign 2 revived from the [[twoflip-wall-reached]] before re-walling at 775,642. Worker regression suite 76 tests; tabu service compose fixed to `:develop`.

## Previous Campaign State (as of 2026-06-09; search was STOPPED 2026-05-25)
- **Campaign 2** active on **282-vertex** graphs (Paley(281)+1 seed), clique size 8, targeting R(8,8) ≥ 283
- Best known: **775,842 cliques** at stage 8319 (graph_id 8319); graph exactly balanced 19,810 red / 19,811 blue
- Search stopped 2026-05-25 at the [[twoflip-wall-reached]] — drop rate had decayed ~1,900/day (Apr) → 0–24/day (May 24–25)
- Stage 8319 only 2.6% swept (work_index 10.2M of 392,455,910) when stopped; best 2-flip found so far was +6 (worsening)
- Campaigns 3–9 retired INACTIVE (2026-05-03); campaign 1 (288v) INACTIVE — don't mix its data
- Fleet config in compose: 14 exhaustive workers (250K batch), SA/VDS/tabu services all `scale: 0` (all three retired — see [[VDS Retired]], [[project_sa_decision]], [[tabu-retired]])
- `PUBLISH_RESULTS=false` → `work_result` table is EMPTY (no ML training data being collected)
- Work enumeration: `DUAL_EDGE_CARDINALITY`; totalPairs = redCount × blueCount (~392.5M) — **only red×blue balanced pairs ever searched**; same-color pairs and single flips structurally unexplored
- Redis (Dragonfly, 5-min RDB snapshots) retained stage state across restarts; infra containers up locally, no workers running
- Docs hub: `ramsey-mw/docs/investigations/` (may-2026-next-steps.md is the roadmap; deep-analysis-path-forward.md is strategy)
