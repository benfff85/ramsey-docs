# Durable boundary campaign implementation plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox syntax for tracking.

**Goal:** Run safe, resumable local boundary-repair research beyond the active chat turn.

**Architecture:** Add opt-in sound clause sharing and checkpoint/resume to the existing offline solver. A separate supervisor schedules independent lanes with resource guardrails and a product heartbeat provides scientific follow-up.

**Tech Stack:** Rust, CaDiCaL, Python standard library, macOS launchd/caffeinate.

**Spec:** `2026-09-09-durable-boundary-campaign.md`

## Global constraints

- Offline `single-flip-check` only; it is not a Git repository and must not be committed through a neighboring repository.
- Production source, fleet mappings and scientific artifacts are preserved.
- No cloud spending or usage-credit redemption.
- Full Ramsey witnesses, not finite sampled-CNF models, determine success.
- New behavior is opt-in; existing solver defaults and CLI remain compatible.
- Every saved improved graph is separately recounted; checkpoint input and constraints are validated on resume.

## Task 1: Sound clause sharing and resumable epochs

**Files:** Modify `src/bin/boundary_repair.rs`; optionally create focused support modules below `src/bin/boundary_repair/`; extend its Rust tests. Keep the JavaScript prototype unchanged as an external comparison.

**Interface:** Existing CLI gains `--clause-sharing off|boundary` (default off) and `--resume <checkpoint.cnf>`. Each CLI epoch creates a NEW directory as before and atomically replaces only its own `checkpoint.cnf`. Checkpoint comments encode exact input bits, n/k, boundary, best flips/count and cumulative rounds; DIMACS body contains all learned clauses. Temporary write uses the same directory, flush plus sync before rename. Resume must reject missing/duplicate metadata, wrong bits/n/k/boundary, invalid DIMACS counts/literals, non-clique clauses, wrong forbidden colors/fixed edges, and inconsistent best. It may restart solver-internal state but may not forget clauses. Summary includes sharing mode and resumed constraint count.

- [ ] Write failing toy sign test: seed `101101`, n=4, k=3, boundary `[0,1]`, clause `[-2,3]` transports to `[4,-5]`, not `[-4,5]`. Exercise the production closure implementation.
- [ ] Add independent triangle enumeration on small n=4/5/6 graphs; closure accepts exactly triangle-free assignments when all observed clauses are included. Run the new tests before implementation and record the failure.
- [ ] Implement validated clique reconstruction from source literals, fixed core checks, equal-cardinality boundary subsets, re-encoding and deduplication. Use the existing seed adjacency and variable mapping. Boundary-sharing mode is capped at three free vertices initially; legacy off mode retains its existing domain.
- [ ] Add checkpoint/resume tests that run a real short epoch, resume it, check clauses are retained, preserve input/count, reject corrupt/mismatched checkpoints, and recover the last atomic snapshot after an interrupted write.
- [ ] Implement checkpoint serialization, validation and search-loop hooks. Serialize after harvest and before solve, including the starting graph. Resumed search must solve even if the initial re-harvest contributes zero novel clauses; only a returned violating SAT model with no new constraints is an error.
- [ ] Verify with `cargo test --release --bin boundary_repair --bin boundary_split`; run a sign mutation and restore it. Build the release binary once. Report source/binary hashes and exact test evidence.

## Task 2: Resource-bounded campaign supervisor

**Files:** Create `scripts/boundary_campaign.py`, `scripts/test_boundary_campaign.py`; add a deployment config and runbook under this docs/results tree.

**Interface:** `python3 scripts/boundary_campaign.py run CONFIG.json` and `status CONFIG.json`. Config resolves absolute solver/input/campaign paths, n/k, baseline count, lane IDs/boundaries/sharing/seeds, concurrency, epoch seconds, campaign hours and resource thresholds. Scheduler owns one directory with an advisory flock and a `STOP` file. State is JSON written with fsync+replace; each epoch uses a unique directory. Only owned subprocess groups receive signals.

- [ ] Write failing tests using actual Python child processes: deadline kills both parent and descendant, memory limit stops the group, low disk prevents launch, STOP prevents further scheduling, a held lock rejects a duplicate controller, and a restart selects only a complete checkpoint from the same lane.
- [ ] Implement subprocess spawning with `start_new_session=True`, niceness 15, file-backed output; poll process-group RSS via bounded `ps` calls, apply deadline and global/per-group limits, terminate and reap on stop/error. Do not follow arbitrary paths from checkpoint content.
- [ ] Implement independent lane epoch scheduling and atomic state; seed changes per epoch, checkpoint path remains lane-local. Record status, best, solver arguments, timings and process information. Leave errors visible instead of retrying indefinitely; quarantine a failed lane.
- [ ] Implement preflight disk/campaign-size/AC checks and a scoped macOS caffeinate child. Keep the standard services healthy and allow at most the configured resource envelope. Full operation should not need credentials or network services.
- [ ] Run `python3 -m unittest discover -s scripts -p test_boundary_campaign.py -v`, short real solver checkpoint/resume smoke and service-health checks. Install a narrowly named user LaunchAgent only after passing those gates, then verify actual processes and progress files. Provide STOP and restart commands.

## Task 3: Live research and durable handoff

- [ ] Compare production-size treatment closure to the unchanged independent JavaScript prototype.
- [ ] Launch a guarded ramp of independent control/treatment lanes, inspect actual CPU/RSS and checkpoint progress, then increase concurrency within the envelope.
- [ ] Confirm the thread heartbeat exists; record its ID and schedule.
- [ ] Inspect M1 access using existing configuration only; use it if an authenticated execution path exists, otherwise record the exact missing capability without pretending it is active.
- [ ] Record launch state, limitations, next assessment and independent candidate-validation commands in the runbook. Do not mark the mathematical goal complete.
