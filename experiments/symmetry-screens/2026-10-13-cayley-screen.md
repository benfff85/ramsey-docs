# Cayley screen: every group of order 282–300

> **Finished** · 2026-10-13 to 2026-10-26 · [Symmetry screens (October to December 2026)](README.md) · [Home](../../README.md)
>
> **In short:** Exact screen of order 281-300 Cayley colourings with automorphisms of at most 26 orbits: 22.8B unions, no K8-free colouring except Paley(281); non-cyclic extension also empty.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

**Why.** A Cayley colouring of any group of order n ≥ 282 with no monochromatic K8 proves
R(8,8) ≥ 283. The community's sweeps covered **cyclic** groups (circulants 282–286). Exact lazy SAT
cannot settle these families: see [`2026-10-13-cayley-lazy-sat.md`](2026-10-13-cayley-lazy-sat.md), where it failed to recover
Paley(281) inside Z281. So screen cheaply: run a local search per group, and invest in exact methods
only for a group whose floor comes near 0.

**Groups.** GAP 4.16.1 was built from source in `tools/gap-4.16.1`, from the core plus the required
packages, including SmallGroups. Orders 282–300 contain **1,170 groups**:

| order | 282 | 283 | 284 | 285 | 286 | 287 | 288 | 289 | 290 | 291 | 292 | 293 | 294 | 295 | 296 | 297 | 298 | 299 | 300 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| groups | 4 | 1 | 4 | 2 | 4 | 1 | **1,045** | 2 | 4 | 2 | 5 | 1 | 23 | 1 | 14 | 5 | 2 | 1 | 49 |

`scripts/gap_tables.g` exports each multiplication table, 0-based, to
`results/cayley-screen/tables/g{n}_{id}.txt`. GAP's IdGroup agrees with the hand-built order-282
groups (D141 = [282, 3], Z282 = [282, 4]).

**Tool: `src/bin/cayley_screen.rs`.** It generalises `cayley282.rs` to any table and any k.
- One variable per inverse-pair class, scored by **total mono-K_k = n · (cliques through e) / k**,
  with the bitset counter from cayley282.
- **Iterated local search:** a first-improvement descent to a local minimum, then a kick of 2–6 random
  class flips from the best state, repeated within a time budget. A seed fixes the run.
- Runner: `scripts/cayley_screen_run.py OUT K SECONDS JOBS SEEDS TABLE…`. It is resumable, skipping
  (table, seed) pairs already in OUT, so the same list can be split across the M4 and the M1.

**Tests** (`scripts/test_cayley_screen.py`):
- `count` equals an independent brute-force count over every k-subset of the full Cayley graph, for
  random colourings of all groups of orders 13, 16 and 18 at k = 3, 4 (more than 50 cases).
- `search` reaches 0 for Z5 (k = 3, C5) and Z17 (k = 4, Paley(17)).
- `search` stays above 0 for every group of order 6 (k = 3) and 18 (k = 4), as R(3,3) and R(4,4)
  require.
- Mutation-tested: dropping the blue count, and a class missing its inverse, are both caught.

**Speed:** about 91 colourings scored per second on one M1 core for D141 (211 classes).

## Calibration: local search cannot see needles

10-minute searches, 3 seeds each, on the M4:

| group | best total mono-K8 |
|---|---|
| **Z281, which CONTAINS Paley(281) with 0** | 748,865 / 765,163 / 866,885 |
| Z282 | 885,480 / 892,953 / 909,732 |
| Z3×D47 | 677,787 / 802,290 / 820,056 |
| D141 | 671,301 / 744,480 / 912,411 |

**Local search scores the group that has a perfect colouring the same as groups that almost certainly
have none.** Paley is a needle in a tiny basin. A floor therefore says nothing about whether a group has
a zero, and the planned floor screen was dropped.

## The orbit method: exact search over automorphism-invariant colourings

Paley(281) is the union of orbits of the index-2 multiplier subgroup. The analogue for any group G:
- **Colourings.** For an automorphism φ, take only the inverse-closed connection sets that are unions of
  the orbits of ⟨φ, inversion⟩ on G − {e}. With m orbits, every one of the 2^(m−1) unions (up to
  complement) is checked **exactly**.
- **Export.** `scripts/gap_orbit_partitions.g` computes these orbits for one φ per Aut-conjugacy class,
  drops duplicate partitions, keeps those with m ≤ M (= 26), and records the orbits of ⟨φ⟩ alone as
  representatives.
- **Tool: `src/bin/cayley_orbits.rs`.**
  - Gray-code enumeration, with precomputed per-vertex/per-part bitsets, so each step is one XOR per
    vertex.
  - An early-exit (k−1)-clique search in e's neighbourhood. **The top level branches only on ⟨φ⟩-orbit
    representatives**, since ⟨φ⟩ fixes e and acts by graph automorphisms. Inversion does not in
    non-abelian groups, so whole parts are not used.
  - Every zero is confirmed by the validated full counter.
- **Tests** (`scripts/test_cayley_orbits.py`):
  - Brute force over every union of every partition for all groups of orders 13, 16 and 17 (k = 3, 4)
    must give the same set of mono-free unions.
  - Order 18 at k = 4 must have no zero (R(4,4)).
  - **Z281 at k = 8 must yield Paley(281)**, checked independently: |S| = 140, strongly regular with
    λ = 69, μ = 70. This is the needle local search missed.
- **Mutation-tested:** blue not checked, a Gray code flipping the wrong part, and only the first
  representative are all caught. The last is caught by the binary's own full-count confirmation.
- **Speed** (one order-288 partition with m = 20, 524,288 unions):
  - 69 µs per union at first;
  - 66.5 µs checking the denser colour first;
  - 638 µs with a greedy most-neighbours branch, which is **9× worse** and was reverted;
  - **27.6 µs** with representatives at the top level.
  A profile showed 94% of the time in the clique search.

**Scope.** For 801 of the 1,045 order-288 groups, every automorphism leaves more than 26 orbits, so they
have no qualifying partition. In total, 2,832 partitions over 1,171 groups (orders 281–300). Stage 1 is
m ≤ 24, about 2.85B unions: M4 13 jobs, 1,094 groups, 2.08B unions; M1 6 jobs, 77 groups, 0.77B unions.
The groups were split heaviest-first by cost (`cayley_orbits_run.py --split`). The m = 25 and 26 stage,
about 20B unions, follows.

## Orbit reduction across unions (2026-10-14)

**The problem.** Stage 1 (m ≤ 24, unreduced) averaged **36.5 µs per union** over its first 41 groups,
up to 211 µs for groups whose structured colourings have few cliques, so each check must be
exhaustive. At that speed the m = 25–26 stage (~20B unions) would have taken 12–24 h.

**The reduction.** The automorphisms of G that preserve a partition permute its parts, inducing a
group P on the m parts. Unions in one P-orbit, or complementary to one, give isomorphic Cayley
colourings.
- `gap_orbit_partitions.g` now exports generators of P, the stabiliser of the partition in Aut(G)
  acting on the parts, after " ## ".
- `cayley_orbits` closes them into the full group (capped at 200k elements; above that the reduction
  is off, which is correct but slower).
- It keeps the Gray-code walk, and runs the clique check only on each orbit's least mask, with every
  image normalised to "part 0 red".
- Sample stage-2 partitions had |P| = 8–64. Overall, 2,841 partitions with m ≤ 26 come to **~2.85B
  clique checks, against ~22.5B unreduced**.

**Tests** (`test_cayley_orbits.py`, 4 tests):
- The brute-force comparison now expects exactly **one canonical zero per orbit**, and every reported
  zero must be a real one.
- **Generators must be genuine symmetries:** each must preserve the exact brute-force mono-K_k count
  of every union (all unions when m ≤ 7, otherwise 40 random) for all groups of orders 13, 16, 17 and
  18.
- Mutation-tested: a fake generator (a cyclic shift of the parts) and an inverted canonical comparison
  are both caught.

**Run.** Stage 1 was stopped partway: 38 + 5 groups done, all with 0 zeros. A single combined run at
**m ≤ 26 over all 1,171 groups** started 2026-10-14 02:20Z.
- Partitions come from `results/cayley-screen/orbits-v2` (`ORBITS_DIR`); results go to
  `orbits-k8-v2.jsonl`.
- **M4:** 13 jobs on the 262 heaviest groups. **M1:** 6 jobs on the other 909. They were split by
  reduced cost, Σ 2^(m−1)/|P|.

## RESULT (2026-10-14 16:47Z)

**All 1,171 groups of order 281–300**, every partition with m ≤ 26: 2,841 partitions,
**22.82B unions enumerated, 4.52B clique-checked** after the orbit reduction, 149.5 core-h on the M4 and
the M1.
- **Mono-K8-free colourings found: 5, all in Z281, and all Paley(281).** Each was independently confirmed
  strongly regular (281, 140, 69, 70). They arrive through the m = 2, 4, 10, 14 and 20 cyclotomic
  partitions, since QR is a union of parts in each. The method finds exactly the known needle, and
  nothing else.
- **No order from 282 to 300 has an automorphism-invariant Cayley colouring (cyclic H, m ≤ 26) without a
  monochromatic K8.**
- Long pole: g300_11 took 52,000 s on its own. The 399 groups logged on both machines were all empty
  (0 unions), with identical results.
- **Not covered:** 801 groups (794 of order 288, 7 of order 300) where every single automorphism leaves
  more than 26 parts. The non-cyclic extension (`gap_orbit_partitions2.g`: Aut(G), Sylow subgroups, and
  sampled ⟨φ, ψ⟩) follows. Its coverage of 2-generated subgroups is heuristic.

## Extension to non-cyclic H: the 801 uncovered groups (2026-10-14/15)

**Partitions.** `scripts/gap_orbit_partitions2.g` takes H from Aut(G) itself, its Sylow subgroups, and
sampled 2-generated ⟨φ, ψ⟩: φ is one of the 30 Aut-class representatives with the smallest cyclic
partition above 26, and ψ is one of 150 random elements. Only the finest qualifying partitions are kept,
since a coarsening's unions are a subset of a finer partition's. That gives **41,063 partitions with
m ≤ 26 over all 801 groups** (`results/cayley-screen/orbits2/`). Coverage of 2-generated subgroups is
sampled, not exhaustive.

**Stage 1 (m ≤ 22).** Split across the M4 and the M1 by cost. The M4 then took the M1's list from the far
end.
- **800 of 801 groups done: 40,912 partitions, 10.83B unions enumerated, 4.16B clique-checked, 0
  mono-K8-free colourings.**
- 531 groups ran on both machines, nearly all of them trivial, and every pair agreed exactly.
- The last group, g288_407, ran as a race on both machines.

**Per-check cost is a signal.** Microseconds per clique check vary 50× between groups: median 15 µs,
worst 781 µs (g288_1025, g288_1037, g288_406, g288_405, g288_645, …). A check exits at the first mono K8,
so a slow group is one whose structured colourings have **few** mono K8s, close to good. Stage ordering
now uses the measured rate. If a group ever deserves deeper or wider H sampling, rank by this.

**Shared queue (`cayley_orbits_run.py --plan`, `CLAIM_DIR`/`CLAIM_SSH`).** Stage 1's static split left
long single-group tails: g288_405 ran 3.4 h on its own, and g288_407 ran on both machines at once.
Stages from m = 23 run differently:
- Each group's in-range partitions are packed into **shards** of at most 1,800 estimated seconds. The
  estimate is 2^(m−1)/|P| × the group's measured µs/check, and it undercounts by 1.43× against stage 1.
- Both machines run the **same unit list, heaviest first**. A unit runs only after an **atomic `mkdir`
  claim on the M1** (over ssh from the M4), so nothing runs twice and neither machine idles while the
  other has work.
- A failed ssh claim is an error, never "claimed elsewhere", so the audit catches it as a missing unit.
- Tests: `scripts/test_cayley_orbits_run.py`, 8 tests.
  - Shards cover each in-range partition exactly once.
  - Sharded runs reproduce the unsharded checked/enumerated totals and zeros, including Paley(17).
  - Claims are exclusive, locally and through a fake ssh.
  - The runner skips claimed units.
  - Mutation-tested: off-by-one range, ssh failure read as claimed, dropped overflow line, zero default
    rate, claim ignored, and unsorted units are all caught.
- **Driver** `results/cayley-screen/stages-ext.sh`: m = 23, 24, 25, 26 in order. Each stage is planned,
  synced, run on both machines (M4 14 jobs, M1 7), then **audited**: every unit has a result and there
  are no zeros. It stops at the first zero or gap. Log: `stages-ext.log`.
  - An integration run on m = 10/11 caught a real bug: the audit crashed when one machine had run
    nothing. It is fixed.

| stage | units | groups | estimated M4 core-h (×1.43) | started |
|---|---|---|---|---|
| m = 23 | 606 | 385 | ~200 | 2026-10-15 01:46Z: **done 17:11Z, 0 zeros**, 21.0B unions, 7.84B checks, 203.5 core-h |
| m = 24 | 650 | 417 | ~310 | 2026-10-15 11:52Z: **done 2026-10-16 08:59Z, 0 zeros**, 43.9B unions, 15.7B checks, 385.5 core-h (M4+M1) |
| m = 25 | 1,477 | 498 | ~1,040 (planned at 567 est × 1.83) | 2026-10-16 08:59Z: **done 2026-10-19 02:10Z, 0 zeros**, 150.2B unions, 55.5B checks, 1,176.0 core-h |
| m = 26 | 4,103 | 586 | ~2,200 (pooled rates, ×1.0) | 2026-10-19 03:09Z: **done 2026-10-26 07:18Z, 0 zeros, 0 near misses (NEAR_T = 56)**, 391.3B unions, 157.0B checks, 3,590.4 core-h |

**Update 2026-10-15 11:55Z.**
- **Stage 1 (m ≤ 22) is complete: all 801 groups, 0 zeros.** g288_407 took 15,591 s on the M4 (14.3M
  unions), and the M1's copy was then stopped.
- **m = 23: 604 of 606 units are done, all 0 zeros.** The last two (g288_924_s0, g288_922_s0) have run
  2–3 h on the M1, although each was estimated at minutes.
  - Those groups had too few stage-1 checks for a measured rate, so they got the median (15 µs). They
    are among the slowest per check.
  - The driver waited for the whole stage, so **the M4 sat idle from 07:18Z**.
- **Two fixes:**
  1. Unmeasured groups now get the **90th-percentile rate**, so they are split finer and scheduled first
     (test `test_unmeasured_group_gets_the_90th_percentile_rate`, RED→GREEN, 9/9).
  2. The driver is **pipelined**. When the M4 runs out of units it starts the next stage at once, and
     each stage is audited in the background when its M1 runner is idle. A failed audit writes
     `STOP-ext`, and no later stage starts. The pipelined driver passed an integration run on
     m = 12/13.
- **m = 24 started at 11:52Z:** 650 units, an estimated 153 core-h with rates now measured at m = 23.
  The g288_92x groups are split into ~30-minute shards near the front of the queue.

**2026-10-18: M4 restart.** The M4 shut down cleanly at 15:04Z and rebooted, killing the driver mid-m = 25.
- At that point m = 25 had **1,463 of 1,477 units, 0 zeros, 1,165 core-h**.
- The 14 units in flight were lost, and their claims on the M1 went stale. The M1 drained every unit it could
  claim, and both machines then sat idle for ~8.5 h.
- Recovery at 23:40Z (`results/cayley-screen/resume-after-reboot.sh`): the 14 stale claims were cleared, the
  units reran on the M4. 13 of the 14 finished in ~1.4 h, all 0 zeros.
- **The chain does not survive a restart.** Recovery means: units with a claim but no result, and no process
  running them, are the lost ones; clear those claims and rerun them.

**2026-10-19 01:05Z: the rate fix, and m = 26 started.**
- The 14th rerun unit, g288_972_s1, was planned at 343 s and was still running after 5,200 s.
  - Its sibling g288_972_s0 had run on the M1 for 103,219 s (28.7 h), against a plan of 1,799 s.
- **Cause: `rates_from` took each group's fastest record.** The shards of one group differ by up to 20× per
  check. g288_972_s5 ran at 9 µs/check on m = 23 while its siblings ran at 150–250, so the whole group was
  planned at 9 µs.
- **Fix:** each machine's records are now pooled per group across stages (total seconds over total checks),
  and the faster machine's rate is used. Two new tests went RED→GREEN, and the suite passes 11/11.
- **Backtest on m = 25** (actual ÷ estimate in M4-seconds; the M1 is counted at half an M4 core):

  | | median | p90 | worst |
  |---|---|---|---|
  | M4, old rates | 1.46 | 3.57 | 32.5 |
  | M4, pooled | 1.02 | 2.28 | 9.4 |
  | M1, old rates | 2.30 | 5.98 | 28.7 |
  | M1, pooled | 1.62 | 3.94 | 13.4 |

  32 of 445 groups had been underestimated by more than 3×. The worst was g288_1029, at 21×.
- **m = 26 started at 01:05Z, beside that last m = 25 unit, so neither machine waits on it.** The plan is
  4,103 units, an estimated 2,193 M4 core-h, and a largest unit of 31,019 s (g288_923).
  - The resume wrapper was stopped before it could plan m = 26 with the old rates, and the m = 25 runner
    kept going.
  - The m = 25 audit (`AUDIT_FIRST=25`) now also waits for an M4 runner of that stage to finish.
  - Running: 15 processes on the M4 and 7 on the M1, the M1 under Homebrew Python 3.15.0.

## Near-miss recording (2026-10-19)

**Why.** Every diagonal or near-diagonal record since 1989 started from a near-miss: a symmetric colouring
with very few bad-clique orbits, from which a vertex was deleted and a few edges repaired
([`2026-10-19-literature-scan.md`](../../docs/literature-scan-2026-10-19.md)).
- Exoo's R(5,5) ≥ 43 started from Cyclic(43): one orbit of 43 red K5s, then delete v0 and flip 16 edges.
- Until now the screen kept only zeros.

**What it records.** `cayley_orbits … max_m min_m NEAR KEEP` (runner env `NEAR_T`, `NEAR_KEEP`).
- With NEAR > 0, each union's representative-branch clique count is taken, capped at NEAR: denser colour
  first, the same branching as the zero check.
- A union scoring at most NEAR gets its exact count c of mono K_k through e from the full counter. The
  best KEEP per partition are written as `"near": [[c, bits], …]`, along with `near_flagged`.
- The colouring has n·c/k mono K_k in total.
- A clique holding j representatives is counted j times, so its score is at most (k−1)·c. Every union
  with (k−1)·c ≤ NEAR is therefore caught.
- With NEAR = 0 the code path and the output are unchanged.

**Tests** (`test_cayley_orbits.py`; suites 7/7 and 12/12):
- `test_near_misses_match_brute_force`: with an unreachable cap, the near list equals the brute-force
  per-union counts through e for every canonical union with c > 0 (orders 13, 16 and 17), and the zeros,
  enumerated and checked fields are unchanged.
- `test_near_cap_keeps_every_union_below_it`: the (k−1)·c ≤ NEAR guarantee holds, and KEEP keeps the best.
- `test_exoo_cyclic_43_is_a_one_orbit_near_miss`: on Z43 at k = 5, across all 2^20 circulant unions,
  **exactly one union is flagged, and it is Exoo's Cyclic(43) with c = 5**, up to multiplier and complement.
- The runner passes `NEAR_T` and `NEAR_KEEP` through (`test_near_settings_reach_the_binary`).

**Cost on the M4.** 12 completed m = 23 units (2–7 min, 4–259 µs/check), each pass run in parallel on an
otherwise idle M4, with near off before and after (ABA):

| | off | NEAR 64 | NEAR 512 | off again |
|---|---|---|---|---|
| total seconds | 2,683 | 2,982 | 4,129 | 2,738 |

- Drift between the two off passes is +2.0%. Against their mean, NEAR 64 costs **×1.105** and NEAR 512
  costs ×1.523.
- Roughly 4.5% + 0.093% × NEAR. The cost falls on dense, fast units (g288_820: ×1.20 at 64), while slow
  groups pay little (g288_997: ×1.03).
- **None of the 12 units had a union scoring ≤ 512.**
- **On the M1** (6 units; its off passes drifted −7.7%, so the numbers are noisy): NEAR 64 ×1.02, NEAR 512
  ×1.39.
- **Chosen: NEAR_T = 56, NEAR_KEEP = 16.** It is the smallest cap whose guarantee, (k−1)·c ≤ 56, covers
  c ≤ 8: one free orbit of mono K8, the Exoo pattern. It costs about 10% on the M4, roughly +0.5 day on
  m = 26.

**m = 26 restarted with recording at 2026-10-19 03:09Z.**
- The first run (01:05–02:35Z, no recording) was stopped. Its 5 results, log and claims were moved aside
  with a `-nonear` suffix.
- The re-plan has 4,103 units, an estimated 2,141 M4 core-h, and a largest unit of 12,676 s. It runs
  14 workers on the M4 and 7 on the M1, both on the new binary; the M1 gets the M4's build through
  `stages-ext.sh`.
- The audit now logs `near_flagged` and the five best near misses, and `watch-ext.sh` wakes on any
  "best near miss" runner line.
- A one-orbit near miss on N ≥ 283 vertices would have ≈ 275 mono K8s after deleting one vertex. That
  would be the seed for Exoo-style deletion and repair, against the fleet's dead Paley basin at 25,439.

### The M1 dropped off the network (2026-10-22)

At about 22:40Z the M1 went offline on Tailscale and stopped answering ssh and ping. It was not reachable
on the LAN either.
- **What went wrong.** The M4 runner claims every unit through ssh on the M1. A failed claim was logged as
  `CLAIM ERROR, not run` and skipped. Each freed thread would have skipped one unit per 75 s, and
  within hours it would have skipped the whole queue, leaving the M4 idle.
  - Four units were skipped before 22:50Z. None was lost: nothing had claimed them, so they are still
    in the queue.
- **Containment (22:50Z).** The runner (pid 75335) was paused with SIGSTOP. Its 13 in-flight units
  kept computing, with their results held in the paused process's pipes.
- **Fix: offline claims** (`cayley_orbits_run.py`, `OFFLINE_CLAIM_DIR`).
  - While the claim host is unreachable, a unit is claimed in a local directory instead.
  - After a failed contact the runner claims offline for `HOST_RETRY_S` = 300 s, then tries the host again.
  - Its offline claims are pushed to the host once it answers. A push that finds the host had claimed the
    unit too is logged as "ran twice".
  - The directory was seeded with every unit the host already held: the 271 the M4 log shows as claimed
    elsewhere, plus the paused runner's 13.
  - Tests:
    - `test_unreachable_claim_host_falls_back_to_offline_claims`
    - `test_offline_claims_reach_the_host_when_it_answers_again`
  - Both failed first (a skipped unit, and an error with no results file), then passed. Suites: 14/14
    and 7/7.
- **Hand-off (23:11Z).**
  - A second M4 runner (`ext-m26-m4b.log`, 14 workers, offline dir `offline-claims-m26`) took over the
    queue. The M4 runs 23 workers until the paused runner's units finish.
  - `handoff-m26.sh` waits for those units, resumes the paused runner just long enough to record them, then
    stops it. With the M1 unreachable it can claim nothing in that window. Anything it does start is killed
    and listed in `handoff-m26.log` for a rerun.
  - Stopping it lets `stages-ext.sh` start the m = 26 audit. The audit still waits for the M1 to be idle
    and for the second runner to finish.
- **What the M1's return needs.**
  - Its 7 in-flight units finish only if its runner survived. If the laptop rebooted, they are claimed but
    missing, and the audit lists them for a rerun.
  - `watch-ext.sh` now starts even when the M1 is down, and wakes when it answers again.
- **State at the outage.** 1,362 M4 results plus 271 M1 claims. 2,470 units were left, an estimated
  885 of 2,141 core-h. The M4's actual/est had drifted up from 0.94 to 1.22: the late `g288_622` shards
  run about 2.6× over. No zeros, and no near misses at NEAR_T = 56.
- **Resolved (2026-10-23 03:00Z).** The M1 came back after about 4 h 20 min (Tailscale direct again, uptime
  22 days, so it had slept or lost its network rather than rebooted). Its runner and all 7 of its workers survived.
  - The hand-off ran at 01:39Z and recorded all 13 of the paused runner's results. It started nothing.
  - The second runner pushed all 67 offline claims by 03:09Z.
  - One unit, `g288_340_s2` (one of the four skipped at the outage), was claimed by the M1 at 03:01Z,
    after it woke and before the push. The M4 had already finished it with 0 zeros, so the M1's duplicate
    was stopped after 8 min; its log shows `FAILED rc=-15`.
  - At 03:10Z: 1,695 of 4,103 units were done, 60.1% of the estimated core-h. No duplicate rows, 0 zeros
    and no near misses. The audit (`stages-ext.sh`) waits for the second runner and the M1.

## RESULT: the non-cyclic extension is complete (2026-10-26 07:18Z)

**All 801 groups that the cyclic sweep could not reach, every exported partition with m ≤ 26: no
mono-K8-free colouring.** Every m = 26 union also has more than 8 mono K8 through e.
- **m = 26 audit:** 4,103 of 4,103 units over 586 groups. 391.3B unions enumerated and 157.0B
  clique-checked. 0 zeros, `near_flagged` 0.
  - **Cost:** 3,590.4 core-h, of which 2,417.4 were on the M4 (3,466 units) and 1,172.9 on the M1
    (637 units).
  - **Wall clock:** 7 days 4 h, including the M1's 4 h 20 min outage.
- **Independent check of the result files:**
  - 4,103 rows, exactly one per unit, with no duplicates and no extras.
  - Every row carries `near_t` 56.
  - 0 skipped partitions.
- **Totals for m = 23–26:** 606.3B unions, 236.0B checks, 5,355 core-h. With stage 1 (m ≤ 22) that is
  617.2B unions and 240.2B checks, all with 0 zeros.
- **Overruns.** The M4 ran at 1.32× its pooled estimate overall, but 1.5–1.7× on the late, small units.
  The M1 ran at 3.4× the M4 estimate (about 2.1× the M4 on the same groups). It slowed to 3–3.8× from
  2026-10-24, because `suggestd` (a macOS service) was crash-looping and taking a core. That cost a
  couple of hours on the finish.
- **What it rules out.** Together with the cyclic sweep, no group of order 282–300 has a Cayley
  colouring without a mono K8 among unions of ⟨H, inversion⟩ orbits with m ≤ 26. H is cyclic, or Aut(G),
  a Sylow subgroup, or a sampled 2-generated subgroup. The 2-generated coverage is sampled, not
  exhaustive. Near misses are only known to be absent at m = 26 and c ≤ 8. Stage 1, m = 23–25 and the
  cyclic sweep ran without recording.

## Near-miss calibration: how close do orbit unions come? (2026-10-26)

**Question.** m = 26 had no union with c ≤ 8. Before paying about 1,800 core-h to re-run m ≤ 25 and the cyclic
sweep with recording, measure how close these colourings come to good at all.
- A seed is useful only if it beats the fleet's 25,439 mono K8 on 282 vertices after deleting vertices.
- For order 288 that needs c ≲ 850. The total there is 36c, and deleting 6 vertices removes at most 6c.

**Run** (`results/cayley-screen/nearcal/run.sh`, M4, 13 jobs): NEAR_T = 14,000 and KEEP = 4. The guarantee
(k−1)·c ≤ NEAR_T catches every union with c ≤ 2,000.

| set | groups | unions checked | core-h | flagged | best c (zeros aside) |
|---|---|---|---|---|---|
| cyclic (`orbits-v2`), m ≤ 20 | 191/191 | 44.7M | 14.0 | 48 | **8,272** (g286_1, m = 16), then 8,384 (g291_2, m = 13) |
| non-cyclic (`orbits2`), m ≤ 18 | 150/150 | 64.1M | 3.8 | 0 | none ≤ 14,000 score, so every c > 2,000 |

- **The control works.** Z281 gives Paley(281) at m = 2, 4, 10, 14 and 20. Paley's nearest neighbour inside
  the Z281 m = 14 partition has c = 15,600.
- **The best colouring that is not zero has c = 8,272:** about 296k mono K8 on 286 vertices, 12× the fleet's
  record. No union in either set has c ≤ 2,000.
- **Small m is dominated by balance.** An uncapped run of one g288_1016 m = 11 partition (1,024 unions,
  2,868 s) had a best c of **14.95M**. Its few large parts cannot split close to 141 : 140.
- Minimum c by m in the cyclic set does not trend toward 0: 63k (m = 2), 30.5k (4), 20k (9), 8.4k (13),
  15.6k (14), 8.3k (16), 17k (20).
- **Decision: do not re-run m ≤ 25 or the cyclic sweep for near misses.** Paley(281) is the only structured
  colouring here within 3 orders of magnitude of good. The near-miss path needs a seed with c in the low
  hundreds, and these families give c ≥ 8,000.
