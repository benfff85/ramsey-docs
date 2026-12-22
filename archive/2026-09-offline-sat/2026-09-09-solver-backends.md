# Boundary solver backends — bounded search trials

> **Finished** · 2026-09-09 · [September 2026: offline SAT around the 25,439 record](README.md) · [Home](../../README.md)
>
> **In short:** Seven 120-second boundary-repair trials compared incremental Z3, fresh Z3 and fresh CaDiCaL, all UNKNOWN. None improved the 25,439 incumbent; changing the backend alone did not help.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

## Question and fixed controls

Can restarting the SAT solver, while retaining every learned clique constraint, make useful
progress beyond the incremental-Z3 pilot? This is a **search-policy/feasibility experiment**,
not a worker-throughput benchmark. Finding more SAT proposals does not itself improve a Ramsey
bound. Every proposal must pass the accumulated clauses and full clique enumeration; a new best
also receives a separate kernel recount.

The input is campaign 10 graph **3334326**, independently verified at **25,439 mono-K8s** by
the original primitive notebook (12,223 red + 13,216 blue). See
[the baseline verification](2026-09-09-baseline-replay.md).

Fixed controls: n=282, k=8, boundary `0,1,281`, 840 free-edge variables, harvest=1000,
seed=42, 120-second requested budget, same release binary, native execution at nice=15.
The unchanged 279-vertex core is a subgraph of Paley(281). No degree, Hamming-distance, or
monotonic-count restriction is imposed. The production M4/M1 fleets remain paused on campaign 10.

Planned comparison: alternate incremental Z3 (A) and fresh Z3 (B), remeasuring A to expose
between-run variation. Both use the same Boolean SMT frontend and options. Fresh CaDiCaL (C)
is a separate solver-choice factor. Initial trials must finish before claiming a result.
Startup, clause replay, and every recount count against the trial; there is no discarded
warm-up because startup/restarts are part of the search policy being evaluated.

## Implementation and safeguards

The original positional CLI remains valid. Append one of:

```text
--solver z3-incremental
--solver z3-fresh
--solver cadical-fresh
```

Fresh Z3 reconstructs the same SMT solver with all accumulated assertions at each check.
CaDiCaL receives a newly written, strictly parsed DIMACS file each round. Variable semantics
remain flips relative to `input.edges`; neither backend discards learned counterexamples.
Solver status and exit code must agree. Missing CaDiCaL literals are provisionally completed
as false, then **every original clause** is checked; an invalid completion is rejected.

Progress includes full clique counts, flips outside the last vertex's row (`core_flips`),
flips incident to vertex n-1 (`last_vertex_flips`), and the preceding solve/current harvest
durations. Summary solve time also includes the final unsuccessful check. Recount timing
covers the separate kernel verification of new bests. Other time includes clause handling,
logging, startup, and artifact writes; these timing buckets are not a complete profiler.

Each output directory must be new. Scientific outputs are never overwritten. CaDiCaL's
per-check scratch directory is uniquely owned and removed on return; its exact child is
killed/reaped on timeout or error. CaDiCaL uses both its whole-second wall limit and a finer
parent polling deadline. Z3 retains its 4096-MiB solver limit and timeout/response deadline.
**CaDiCaL has no memory cap here**, recorded explicitly in each manifest.

The requested budget is not a strict whole-program deadline: exact clique harvesting,
kernel recounting, file writes, and Z3's response grace can overrun it. The inherited Z3 pipe
writes are synchronous, so a child that stops consuming stdin is not independently supervised.
Use short, attended pilots; this version is not an unattended resource-isolated job runner.
No production engine or database behavior is changed.

## Verification before trials

```sh
cargo test --release --bin boundary_repair --bin boundary_split
cargo build --release --bin boundary_repair
```

17 boundary-repair tests and 14 boundary-split tests passed. Real Z3/CaDiCaL backends reproduce
the five-vertex triangle-free witness and six-vertex UNSAT fixtures; zero budget stays UNKNOWN;
reusing a trial directory fails without altering its evidence. The independent brute-force
triple-loop oracle and exhaustive small-assignment checks remain in place. The child cleanup
test confirms a spawned sleeping process is killed and reaped, and owned scratch is removed.

Mutation checks (each temporary defect removed, then the complete suite rerun):

- Disabling the completion check accepted `v -2 0` despite the required clause `[1]`;
  the parser test failed.
- Dropping the first fresh-Z3 assertion made `model[0]` false; the retention test failed.
- Dropping a CaDiCaL clause produced a strict-DIMACS `clause missing` error; the same
  retention test failed, rather than accepting a weakened instance.

## Trial results

All seven 120-second runs completed, all UNKNOWN, with no improvement:

| Trial | Backend | Models after input | Constraints | Best mono-K8 | Solve seconds | Outcome |
|---|---|---:|---:|---:|---:|---|
| A1 | incremental Z3 | 26 | 27,000 | 25,439 | 113.060 | UNKNOWN |
| B1 | fresh Z3 | 30 | 31,000 | 25,439 | 112.246 | UNKNOWN |
| A2 | incremental Z3 | 26 | 27,000 | 25,439 | 113.677 | UNKNOWN |
| B2 | fresh Z3 | 30 | 31,000 | 25,439 | 112.082 | UNKNOWN |
| A3 | incremental Z3 | 26 | 27,000 | 25,439 | 113.029 | UNKNOWN |
| C1 (seed 42) | fresh CaDiCaL | 59 | 60,000 | 25,439 | 104.421 | UNKNOWN |
| C2 (seed 43) | fresh CaDiCaL | 60 | 61,000 | 25,439 | 104.050 | UNKNOWN |

Both completed in approximately 120.02 seconds. These two samples alone are not a controlled
speedup measurement. The first 27,000-clause CNF was independently audited from raw bits in
JavaScript: every clause encodes a real forbidden clique, with exact free-edge coverage and
literal signs (13,464 red / 13,536 blue). That brief audit overlapped the beginning of B1;
do not use B1 to make a fine-grained timing claim. Neither trial improved the input.

The independent code review found no correctness blocker for short attended trials. It flagged
the inherited unbounded solver-version probe and permissive parenthesis handling in the SMT
model parser. Both were fixed: the probe now has a five-second parent deadline and kill/reap
cleanup, and the model parser checks the outer list and each Boolean pair. The regression tests
first failed on the old behavior, then passed. The complete final suite is **19 + 14 = 33 tests**,
and the release build passed. Existing unrelated worker warnings remain.

The repeated baseline generated the same 26 models and 27,000 constraints, again with no
improvement. Its timing buckets shifted (for example, solve time 113.060 to 113.677 seconds),
illustrating why model count and final quality, rather than a single solver timing ratio, are
the useful pilot outcomes. B2 also reproduced 30 models. CaDiCaL seeds 42 and 43 are not
same-seed timing replications. They generated more proposals, but no better graph. There is
no evidence here that a backend change alone overcomes the search obstruction.

**Timing/provenance caveat:** usage reached 94% during the final sequence, so the small review
fixes were built and tested before all queued trials ended, to leave a verified working tool.
Those builds overlapped the end of the sequence; A3/C runs must not be used as uncontaminated
performance measurements. The hardening affects startup/model-format validation, not clause
generation or the SAT policy, but these are still exploratory quality results, not a claimed
end-to-end speedup. A1/B1/A2/B2 used the initial trial binary below. The current release binary
is the hardened version. No production code or fleet mapping was changed.

File timestamps resolve the CaDiCaL provenance: C1's manifest predates the hardened release
by 22 seconds, so C1 used the initial binary; C2 started after the new binary was built.

Trial binary SHA-256: `9aac4c46e9e27f8a3b1074ba7b39e72a3806268540989436f93a2c917d6d89e8`.
Trial source SHA-256: `f1e5448db06757f0b4cd879595c34d476e2ac875e611a22a91088566a037f552`.
No new lower bound is claimed.

Hardened source SHA-256: `aaa60d10937312fcb0ce06d1b0f7d788ceee445673cdf62824a7cf219bc94805`.
Hardened binary SHA-256: `d6d7f4504c25f241bb8a46eec09cf26c9739b2a5216a97dfd57ee2432f4a847c`.

## Next research step

Test [boundary-clause sharing](2026-09-09-clause-sharing.md), which transfers valid
clique constraints between the three interchangeable reconstructed vertices. An initial
raw-bit audit expanded A1's 27,000 clauses into 80,980 checked clauses (80,932 distinct),
all representing real forbidden K8s. Subsequent standalone tests cover all 4,256 small-graph
assignments, and a short replay returned SAT for both original and expanded CNFs. Their fully
recounted proposals were 47,627 and 87,528 respectively: neither improves 25,439. See the linked
note for the null result. Clause sharing has **not** been integrated into the search loop and
has no established end-to-end benefit. Also distinguish labeled core flips from a genuinely
non-isomorphic base.

## Later health check after user continuation

At the evening continuation the usage window had reset (11% used), and all seven research
processes were already finished. Middleware/UI HTTP calls and Docker's Unix-socket `_ping`
timed out even though OrbStack reported Running and still owned the listening ports. Its log
ended with sleep at 11:33 without a subsequent wake; macOS reported `UserIsActive=0`.
A temporary `caffeinate -ui -t 600` assertion produced an OrbStack wake at **20:03:35 local**.
Immediately afterwards Docker `_ping` returned OK and middleware health reported UP for
MySQL and Redis. No container/VM restart or persistent power-setting change was made.
The symptom was sleep-related; it should not be described as a solver-induced service failure.

## Reproduction

From `single-flip-check/`, choose a NEW output directory:

```sh
nice -n 15 ./target/release/boundary_repair \
  results/g3334326-sep09.txt 282 8 0,1,281 120 \
  results/my-new-backend-trial 1000 42 --solver z3-fresh
```

`single-flip-check/` is standalone research data, not a git repository. Do not attempt to commit
it through a neighboring production repository. UNKNOWN is not an impossibility result;
UNSAT of a valid relaxation would only refute its chosen fixed-core subspace. Any future
zero-count candidate still needs independent full witness verification.
