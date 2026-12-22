# Coordinated boundary reconstruction — first pilot

> **Finished** · 2026-09-09 · [September 2026: offline SAT around the 25,439 record](README.md) · [Home](../../README.md)
>
> **In short:** First 840-edge boundary-repair pilot on 282 vertices with Z3: both 120-second seeds ended UNKNOWN against a 25,604 reference, since corrected to 25,439. Small anchors validated the tool; no new bound.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

## Objective and exact scope

The research goal remains a graph on at least 282 vertices with no monochromatic K8,
establishing R(8,8) >= 283. **This pilot has not found one or improved its 25,604 input reference.**

**Baseline correction, September 9 follow-up:** campaign 10 had already reached **25,439** on
September 7 (graph 3334326). A separate Rust census and the user's primitive notebook counter
both verify it. The initial pilot used an older reference, not the current incumbent. See
[the baseline and fresh-solver follow-up](2026-09-09-baseline-replay.md).

`src/bin/boundary_repair.rs` reconstructs complete vertex neighborhoods while preserving
every edge outside the selected boundary. On graph 276750, boundary `0,1,281` is precisely
Paley(281) minus vertices 0 and 1, plus three jointly reconstructed vertices:

- Fixed core: 279 vertices.
- Free edges: `3*279 + choose(3,2) = 840`.
- No Hamming-distance, degree-balance, or monotonic-improvement restriction.
- Variables mean **flip relative to the saved input graph**, not absolute edge color.
- Clauses include cliques involving multiple boundary vertices and both edge colors.

The full graph is recounted after every proposed assignment. A reservoir sample of its
violating cliques becomes Boolean clauses requiring at least one free edge of each clique
to change. Z3 retains these clauses incrementally. Counts are exact; only the selection of
new constraints is sampled. A fixed-core violation aborts the trial explicitly.

This is a feasibility solver seeking zero, not a MaxSAT optimizer minimizing the current
clique count. Its intermediate graphs can have more violations than the incumbent.

## Results

| Instance | Seed | SAT models evaluated after the input | Learned clauses | Wall limit | Outcome | Best clique count |
|---|---:|---:|---:|---:|---|---:|
| Paley(17)+1; boundary 0,1,17; forbid K4 | 42 | 13 | 262 | 30 s | UNSAT for this fixed-core subspace, in 0.011 s | 12 |
| Graph 276750; boundary 0,1,281; forbid K8 | 42 | 34 | 35,000 | 120 s | UNKNOWN | 25,604 |
| Graph 276750; boundary 0,1,281; forbid K8 | 43 | 31 | 32,000 | 120 s | UNKNOWN | 25,604 |

Files are in:

- `results/boundary-repair-anchor18-sep09/`
- `results/boundary-repair-282-sep09-s42/`
- `results/boundary-repair-282-sep09-s43/`

Each directory contains the input graph, variable-to-edge mapping, configuration manifest,
progress log, independently recounted improvements (if any), best graph, learned CNF, and
terminal summary. Existing trial directories are rejected rather than overwritten.
All three completed trials together use approximately 2.5 MiB.

**Neither 282-vertex timeout establishes impossibility.** In particular, `learned.cnf` is
only a relaxation: SAT on that file does not establish a valid Ramsey graph. Conversely,
UNSAT on a correctly generated relaxation would exclude this fixed-core subspace, not all
282-vertex graphs.

## Verification

13 new tests passed; the 14 existing `boundary_split` tests also passed.

- Mapping includes mutual boundary edges exactly once, keeps core edges fixed, rejects
  malformed bitstrings/assignments, and enforces the underlying 288-vertex bitset limit.
- Exhaustive independent triple-loop enumeration matches clique counts and accumulated
  constraints on all 128 boundary assignments of a five-vertex fixture and all 4,096 of
  a six-vertex fixture. Both valid and invalid assignments are covered.
- End-to-end search repairs an invalid five-vertex graph and rejects a six-vertex extension,
  reproducing the R(3,3) boundary. CaDiCaL independently rejects the exported six-vertex CNF.
- The larger 18-vertex K4 anchor is also UNSAT under CaDiCaL, consistent with R(4,4)=18.
- Every saved improvement is fully recounted using the worker's separate counting kernel.
  Both final 282-vertex `best.edges` files were additionally checked with `clique_census`:
  25,604 each, unchanged from the input.
- A separate JavaScript audit reconstructed the forbidden clique represented by **every**
  exported clause directly from the raw edge string and boundary mapping. It checked
  variable coverage, literal polarity, all fixed edge colors, and clique size:
  262/262 anchor clauses, 35,000/35,000 seed-42 clauses, and 32,000/32,000 seed-43 clauses pass.
  Their red/blue splits are 134/128, 17,732/17,268, and 16,598/15,402 respectively.

The large input recount and independent clause audit do not substitute for an independent
full witness verification if a future run reaches zero. No zero-count production candidate
was obtained here. Formal DRAT/LRAT proof files were not produced in these initial trials.

Existing warnings in the worker path dependency were preserved; production code was not edited.

## What changes the next action

The first bottleneck is the current SAT-solving setup, not memory. Both Z3 runs reached only
about 30–35 thousand constraints and then spent most of their budget solving the relaxation.
Fresh CaDiCaL runs found satisfying assignments for both saved relaxations in under one second.
That comparison mixes solver choice with fresh-versus-incremental state; it is **not** a
controlled speedup measurement. Nor were those CaDiCaL assignments claimed as Ramsey witnesses.

The next useful experiment is to feed fresh-solver assignments back through the same exact
clique checker, retaining the accumulated counterexamples. Compare fresh Z3 and CaDiCaL on
the saved instances before deciding on a long-running backend. Record changes to the old
281-vertex core separately from changes to the added row so future trials demonstrate
whether they actually explore coordinated reconstructions.

Do not interpret these two short trials as evidence that larger reconstruction windows are
closed. Do not spend a long budget merely extending the same incremental Z3 timeout.

## Reproduction

From `single-flip-check/` (standalone research directory, **not a git repository**):

```bash
cargo test --release --bin boundary_repair
cargo test --release --bin boundary_split
cargo build --release --bin boundary_repair

# Pick a NEW output directory for each run.
nice -n 15 ./target/release/boundary_repair \
  results/g276750.txt 282 8 0,1,281 120 results/my-new-repair-trial 1000 42

./target/release/paley_gen 17 ext 42 | \
  nice -n 15 ./target/release/boundary_repair \
  /dev/stdin 18 4 0,1,17 30 results/my-new-k4-anchor 1000 42

cadical -q -t 30 results/boundary-repair-282-sep09-s42/learned.cnf
./target/release/clique_census results/boundary-repair-282-sep09-s42/best.edges 282 8 8
```

Solver used by the loop: Z3 5.1.0. Each child solver has a 4096 MB memory limit and receives
the remaining wall budget as its check timeout. A separate response deadline guards a hung
solver. Child processes are killed and reaped on exit. The wall budget can overrun slightly
for a final clique recount, artifact writes, or response grace period.

SHA-256 fingerprints for this version:

```text
source boundary_repair.rs:
9e86567ab31922951a5be5e0202544e9c565f1a1a1e6a0e27b29c872816d978c
release binary:
d9a5eee7867aebb489882923a2f472b324a2fad4b959d06580f2ceb6743134ef
input results/g276750.txt:
0d05f9f97e91d60b55c2e0193388d33804164c964f022d8493c8639f6898511b
seed-42 learned.cnf:
1cbb4e9c9e03af3733a16dae10a8bb9c55660d374322f1889022efe279f75130
seed-43 learned.cnf:
97a583f006ccde74b2f4ca52b5be35910cf20a39007dcf6bd8256c0602d9491c
anchor learned.cnf:
907765d7fd6434b06a02d6f1db128e9862753c963d2ca80781905d31efd40924
```

## Machine state at handoff

At the user's request, M4 fleet processing was paused through the supported API at
2026-09-09 01:24 UTC. M1 was already paused. Both preserve their campaign-10 mappings;
Redis, MySQL, middleware, queue manager, and UI were left running. The native workers were
observed at 0% CPU after the pause. All pilot processes described above have finished.

The disk had about 16 GiB available at the initial experiment; subsequent September 9 maintenance
recovered about 46 GiB, bringing available space to about 63 GiB. These experiments themselves
did not remove user data.
Check available space before generating a large clause database or running broad new builds.
