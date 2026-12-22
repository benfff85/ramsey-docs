# Frozen Paley core: extensions ruled out, record 24,927

> **Finished** · 2026-10-03 to 2026-11-09 · [Working notes, 2026](README.md) · [Home](../../README.md)
>
> **In short:** Investigation log: Paley(281) core is frozen and its one-vertex extensions are ruled out (QR unique completion). Best known colouring 24,927 mono-K8, locked; fleet run from it found nothing lower.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

**RESOLVED 2026-10-11: QR is the UNIQUE completion of Paley(281) − 0**
([`single-flip-check/docs/2026-10-10-completion-uniqueness.md`](../../experiments/paley-281/2026-10-10-completion-uniqueness.md)).
- All 1,182 symmetry-reduced cubes are UNSAT and exhaustive: 260 core-h; M4 CaDiCaL plus M1 Kissat;
  not DRAT-certified.
- Hence:
  - **(1) Paley(281) has NO one-vertex mono-K8-free extension.** The open question below is
    SETTLED.
  - **(2) No mono-K8-free colouring of K282 contains Paley(281) − v**, so the frozen-Paley-core
    fleet descent can NEVER reach 0.
  - **(3)** Paley(281) is the only K8-free colouring of K281 containing Paley(281) − v.
- The symmetric cases are DRAT-certified; h=1 is not.

**CORRECTION 2026-10-03 (verified):** the Aug 8 "Paley+1 closed, misses by ~36 vertices" conclusion
rested on a broken heuristic. Any vertex neighbourhood N(v) of Paley(281) is a **140-vertex K7-free
set** (a K7 there + v would be a K8). Checked directly with an independent Python counter: N(0) has
74,480 red K6 (matches the RUNBOOK figure) and **0 red K7**; Nbar(0) has 0 blue K7. So
`max K7-free(Paley(281))` is in **[140, 214]**, and the necessary condition (>=141) misses by at most
**one** vertex. The `k7free search` heuristic (stuck at 103-105) and the whole "phase-transition"
table (ratios 0.35-0.49 for p=181..281) are invalid — trivial bound is (p-1)/2p for every Paley(p)
with omega=7. Whether Paley(281) has a one-vertex K8-free extension is therefore **genuinely open**
on this project's evidence; it is exactly the 281-var / 5.98M-clause extension SAT (CDCL timed out
at 120s-2h; no cube-and-conquer attempted). Codex's Sep 2 `boundary_split` certified any alternate
completion of Paley(281)-v differs from Paley's row in >=9 edges (Hamming 1..8 UNSAT).

Still true from Aug 8, **re-verified 2026-10-11 against the DB**:
- Every record graph's 281-vertex core is bit-identical to Paley(281); the productive search space is
  vertex 281's **281-bit row** (~20k of 392M units/stage).
- **The CODE does not freeze the core; the DYNAMICS do.** The pair enumerator covers every
  red × blue edge pair over all 282 vertices, plus every single flip.
  - Lineage since 10-07: **11,712 of 478,208 accepted steps (2.4%) flipped core edges.**
  - ILS kicks change ~2,550 core edges (graph 5046259: 969,984 cliques).
  - Descent restores the EXACT Paley(281) core within ~2,000 stages, every kick: 2,554 → 654 → 0
    core differences.
  - 626 of 770 stored campaign-10 graphs have an identical core; all 144 that differ are kick
    seeds or mid-repair graphs at ≥ 72k cliques.
  - Best 3334326 and latest 5434375 both have 0 core differences.
- Since 10-11, Paley(281) − v cannot lie in any K8-free K282 colouring. A campaign can only succeed
  if its core changes are NOT all incident to one vertex (e.g. two disjoint flipped core edges), and
  the descent's attractor is exactly the dead Paley core. All mono-8s pass through vertex 281:
  count = #red K7 in A + #blue K7 in B (A/B = red/blue nbrs of the added vertex).
- **Paley(281) is rigid: 0 of 39,340 single flips keep it K8-free.** Core departures cost 465-1,240
  cliques each (Codex Sep 26 pilots) and repairs always collapse back.
- Record is now **25,439** (graph 3334326, 2026-09-07, fleet, still Paley core + row). Supersedes 25,604.
- Glue construction (random/searched cross edges) falsified by first moment; revisit only with an
  algebraic candidate.

**How to apply:** don't cite "105" or "comfortably impossible". Row-count descent can't prove or
disprove extendability; the decisive computation is the exact extension SAT (cube-and-conquer
with Paley automorphism symmetry breaking). Related: [[project_codex_offline_sat_sep2026]],
[[reference_r88_literature]], [[project_stance_find_the_bound]].

**Pilot (2026-10-03).** Runner: `single-flip-check/scripts/paley_extension_pilot.py`. Phase 0 passed:
- P5 and P17 UNSAT (R(3,3), R(4,4)); P101 UNSAT in 0.2 s; P113 SAT (verified).
- Symmetry breaking (x0 = 1, then a case split on N(0)) agrees with the unbroken CNF everywhere.

**ω CORRECTION:** 197, 229 and 269 have ω = 8, 9 and 8, not 7. The ω = 7 ladder below 281 is
113, 137, 149, 157, 181, 193, 233, 241, 257. Phase 1 (1 h cap, CaDiCaL + Kissat) was running.

**P137 full cube-and-conquer, started 2026-10-04 ~08:20 EDT.** Depth 14, 16,384 exhaustive cubes,
1 h cap per cube, all 16 cores.
- **m4-max is PAUSED for it, at the user's request;** m1 is also paused (stale image).
- A completion watcher resumes **m4-max only** after `SUMMARY` appears in
  `single-flip-check/results/paley-extension-pilot/cnc-p137-d14/full-run.log`. If the run dies
  without a summary, it does NOT resume.
- To restart after an interruption: rerun `scripts/cube_conquer.py all …` with the same arguments;
  it skips cubes already recorded.
- ETA ~15 h. Every cube calibrated so far was UNSAT. All UNSAT plus exhaustive cubes ⇒
  "Paley(137) has no one-vertex mono-K8-free extension".

**RESULT 2026-10-05: P137 resolved — no one-vertex mono-K8-free extension.** All 16,384 depth-14
cubes UNSAT, exhaustive, case (ii) UNSAT, finished 00:22 after 887k CPU-s (10.3 core-days, matching
the projection). It is the first resolved instance past P113, which extends. **Not certified:** no
LRAT proofs. m4-max resumed automatically; m1 is still paused. Next: P149 calibration (growth
rate), and optionally certification.

**GATE 2026-10-05:** P149 at depth 14 sampled 19 UNSAT / 45 UNKNOWN at 600 s (censored mean ≥ 473 s
against P137's 56.5 s), giving ~160 core-days for P149, about 16× P137 per +12 vertices. **Brute-force
cube-and-conquer cannot settle the P281 extension** (order 10^7–10^8 core-days, plus a 100× larger
CNF), and symmetry is already used up (only z ↦ 1−z remains). The pilot is stopped per its gate, with
no P149 full run. Do not re-run the ladder. Settling 281 needs a structural or mathematical reduction,
not more compute. Pilot doc: [`single-flip-check/docs/2026-10-03-paley-extension-sat-pilot.md`](../../experiments/paley-281/2026-10-03-extension-pilot.md).

**RESULT 2026-10-08: no SYMMETRIC Paley(281)+1 extension**
([`single-flip-check/docs/2026-10-08-symmetric-extension-sat.md`](../../experiments/paley-281/2026-10-08-symmetric-extensions.md), runner
`scripts/symmetric_extension.py`, test `scripts/test_symmetric_extension.py`).
- Rows invariant under each residue subgroup H (orders 140…2) are an EXACT orbit-collapse of the
  5,979,680-clause ext CNF.
- Every order is UNSAT, including **h=2 (141 vars, x_v = x_{−v}), which contains all others**:
  CaDiCaL 245 s, and Kissat agrees.
- ALL eleven orders are DRAT-proof-checked with drat-trim (built from source in
  `single-flip-check/tools/`). The h=2 proof is 10.5 MB, checked in 82 s.
- Calibration: P113 SAT for every h, verified with extverify. P137 and P101 UNSAT for every h,
  consistent with their exhaustive results. Brute-force + mutation-tested collapse.
- Meaning: any witness must have NO nontrivial automorphism fixing both the new vertex and a core
  vertex.
- Open: asymmetric extensions; graphs whose automorphisms move the new vertex; graphs not containing
  Paley(281). Ideas: "Paley(281)−v plus two new vertices" with orbit collapse (strictly larger
  family), and two-orbit (bicirculant on Z₁₄₁) 282-vertex families.

**2026-10-08 (later): "Paley(281) − v + two vertices" families**
([`single-flip-check/docs/2026-10-08-two-vertex-extension-sat.md`](../../experiments/paley-281/2026-10-08-two-vertex-extensions.md); `k7free ext2` / `ext2swap` /
`ext2verify` / `ext2swapverify`; `scripts/two_vertex_extension.py [swap]`).
- This family strictly contains every one-vertex extension.
- Both new rows H-invariant: UNSAT for EVERY h. h=140…4 are DRAT-certified. **h=2 (281 vars,
  15.8M clauses) is UNSAT by CaDiCaL (9,576 s) and Kissat (9,154 s) independently**, and 222
  C&C cubes are consistent.
- Swap family (A_y = g A_x, an automorphism exchanging x and y): UNSAT for h = 70…5. **h=2 UNSAT by
  cube-and-conquer** (1,024 naive cubes, exhaustive, Kissat agrees on 24/24; 1.5 core-hours with the
  fleet paused).
- **C&C lesson:** naive 10-variable cubes beat march_cu on these dense CNFs (march stalled in full
  lookahead). Use `scripts/cube_conquer_stream.py`, which streams the CNF so it writes nothing to
  the SSD. Whole-instance CDCL at background QoS was UNKNOWN at 1 h, while the cubes took 2–16 s
  each.
- P137's two-vertex h=2 (137 vars) was UNKNOWN at 30 min, so the h=2 instances are hard.
- Test lesson: a brute-force test whose small cases are all UNSAT cannot catch mutants. Add
  r = ω+1 cases and assert that some are satisfiable.

**RESULT 2026-10-10 16:43Z: SWAP h=1 is UNSAT.**
- All 1,182 symmetry-reduced cubes are UNSAT and exhaustive: 467 core-h, M4 CaDiCaL plus M1 Kissat.
- 2 cubes were checked by both solvers, and they agree.
- Not DRAT-certified.
- So **both symmetric two-vertex families are closed for every h.**
- Proof chain and lessons: the doc's "Result" section.
- Remaining frontier: completion uniqueness (below).

**2026-10-08/09: SWAP h=1 (281 vars, 15.9M clauses) via lex-leader symmetry breaking**
(`scripts/symmetry_break.py`, `scripts/test_symmetry_break.py`, doc section "Symmetry breaking").
- Every t ∈ GF(281)* is a symmetry of the swap CNF:
  - residues permute the orbit variables;
  - non-residues also complement them and flip e;
  - `checkbig` verified this on the full CNF in 46 s and 5 GB.
- Lex-leader is sound for any order and truncation. It was brute-force checked orbit by orbit, and
  the suite was mutation-tested.
- **Big win:** P137 swap h=2 went from UNKNOWN at 30 min to 33–44 s.
- **Best design:** lex order [e, S = order-14 residue subgroup, rest].
  - e is forced FALSE.
  - S has only 1,182 rotation-least cubes, proven exhaustive in 235 s.
  - Files: `results/two-vertex-extension/swap-p281-r7-h1.sbk14.cnf`, `cnc-swap-h1-sbk14/`.
- Some cubes stay hard: naive cube 6879 was UNKNOWN at 1,200 s with symmetry breaking too.
- The naive14 run on the non-SB CNF was stopped with 121 cubes UNSAT; it is resumable.
- The non-SB whole-instance runs were stopped at 2 h 18 m, UNKNOWN.
- The SB natural-order whole-instance CaDiCaL runs since 23:43Z (24 h cap); Kissat stopped 02:20Z.

**Full cube-and-conquer, started 2026-10-09 01:06Z** (status: `scripts/cnc_status.py`):
- **CNF:** the reduced `swap-p281-r7-h1.sbk14.e0.cnf`, with e = FALSE substituted in (11.1M
  clauses).
- **Cube cost:** a canonical cube is usually more than 30 min (3 UNSAT at 1,064–1,304 s, 7 UNKNOWN at
  1,800 s). Difficulty is set by L, the longest cyclic zero run of the cube's S-part: long L means
  hard. Index order is hardest first.
- **Progress (10-10 11:52Z):** 821/1,182 UNSAT, 0 SAT; whole-instance CaDiCaL UNKNOWN at its 24 h
  cap. ETA around 10-10 19:00Z.
- **Sync:** `scripts/cnc_sync.py` (nohup on the M4, log `cnc-swap-h1-sbk14/sync.log`) merges
  decided rows both ways every 3 min. So the M4 `conquer.jsonl` now contains the M1's rows too.
  The M1 chain (`~/ramsey-sat/results/m1-chain.sh`) then works the M4's list descending.
- **REBALANCED:** the shares are no longer i % 6.
  - The M1 runs 25 cubes from `m1-picks-rebalanced.txt`.
  - The M4 runs 624 cubes from `m4-picks.txt` (11 workers).
  - Both files are in `cnc-swap-h1-sbk14/`, and the lists are disjoint.
  - Merge with `cnc_status.py` (M4 `conquer.jsonl` plus the M1 copy `m1-conquer.jsonl`). Per-cube cap is 6 h. M4 RAM saturated (21 GB compressor), so no more workers. Progress log is in the doc.
- **M4:** 9 CaDiCaL workers, one process per cube, on the cubes with i % 6 ≠ 5 (log
  `cnc-swap-h1-sbk14/m4-stream.log`).
- **M1:** the spare machine, which the owner offered on 2026-10-09.
  - Its 8 idle worker containers are stopped. Restart with `docker compose -p ramsey -f
    ~/IdeaProjects/ramsey/ramsey-mw/docker/m1-worker/ramsey-compose.yml start`.
  - Homebrew cadical and kissat are installed.
  - It runs 2 Kissat workers under caffeinate, on the cubes with i % 6 = 5, in `~/ramsey-sat/`. Copy
    `results/m1-k14/conquer.jsonl` back to merge.
- **Gotcha: CaDiCaL 3.0.1 `p inccnf` SEGFAULTS** in walk_pick_lit on these CNFs. Never use
  `cube_conquer_inc.py` with it.
- **Gotcha: memory is the limit.** CaDiCaL needs about 3 GB per process and Kissat 1.8 GB. The M4
  has 48 GB and the M1 8 GB.
- **Config A/B:** CaDiCaL `--unsat` is no faster than the default, and Kissat is about 35% slower.

**KEY REFRAMING:** every two-vertex solution, and every Paley(281)+1 extension, needs a non-QR
**completion** of C = Paley(281) − 0, a row A making C + x mono-K8-free. If QR is the unique
completion, Paley+1 is impossible and the whole two-vertex family is UNSAT. The uniqueness CNF has
280 vars, 5.83M K7 clauses plus A ≠ QR, and the same group acts on it.
- P113: SAT instantly.
- P137: UNKNOWN at 30 min, even with symmetry breaking.
- Next calibration: cube-and-conquer on P137 uniqueness.

**2026-10-10: COMPLETION UNIQUENESS for Paley(281) − 0** (doc
[`single-flip-check/docs/2026-10-10-completion-uniqueness.md`](../../experiments/paley-281/2026-10-10-completion-uniqueness.md)).
- **Tools:**
  - `k7free compl` / `complverify`;
  - `scripts/test_completion_uniqueness.py`: brute force, plus R(3,3)/R(4,4) ground truth, plus
    3 mutants killed;
  - `completion_ladder.py`, `certify_completion.py`;
  - `symmetry_break.py cubes … noe`, where mixed subgroups give complemented rotations.
- **Ladder:**
  - unique at p = 5, 13, 17, 29, 37, 53, 73, 89, 97 (268 s), 101, 109 (790 s), so none of those
    Paley(p) extend;
  - NOT unique at 41, 61, 113;
  - P137 per cube is harder than P281 (sparse K7s), so it was skipped.
- **P281, every symmetric (h ≥ 2) completion: UNSAT and DRAT-CERTIFIED** on the plain CNFs; h=2 took
  557 s with a 29.7 MB proof.
- **P281 h=1 FULL RUN: DONE 2026-10-11 14:49Z, ALL UNSAT, so unique (see the top of this file).** Launched 10-10 18:41Z.
  - 1,182 k14 cubes on `compl-p281-r7-h1.sbk14.cnf`.
  - M4: 11 CaDiCaL workers, ascending.
  - M1: 2 Kissat workers, descending, in `~/ramsey-sat/compl/`; its containers are STOPPED again
    (restart with `docker compose start`).
  - `cnc_sync.py` keeps the two in step.
  - ~400–600 core-h, ETA 2–3 days.
  - Unique means no Paley+1 extension; SAT means a new 281-vertex K8-free colouring.

**2026-10-11: distance from Paley(281) to any OTHER K8-free colouring of K281 is ≥ 19 edge flips.**
- Source: [`single-flip-check/docs/2026-10-11-paley-neighbourhood.md`](../../experiments/paley-281/2026-10-11-neighbourhood.md), tool
  `scripts/paley_neighbourhood.py --mip` (implicit hitting set with HiGHS; brute-force tested and
  mutation-tested; venv `.venv-sat` holds pysat and highspy).
- Flipping one edge creates 784 K8s, whose minimum hitting set is 16, so d* ≥ 17. IHS iteration 3
  gave 19.
- Each candidate creates ~20k new K8s and the MIPs blow up (iteration 3 took 664 s), so it was
  stopped. Exact d* is expensive and of low strategic value.
- The real obstacle is that descent's attractor IS the dead Paley core: kicks move ~2,550 core
  edges, yet it returns every time. Steering needs an app-level tabu or penalty on restoring the
  core.

**2026-10-13: delete-and-extend ladder** ([`single-flip-check/docs/2026-10-13-delete-extend-ladder.md`](../../experiments/paley-281/2026-10-13-delete-and-extend.md);
tools `scripts/delete_extend.py` [with `--lemmas`] and `scripts/paley_ladder.py`, all tested and
mutation-tested).
- **Paley(101) (R(6,6) ≥ 102): rungs 2–6 are DEAD for every deleted set** (up to 1.27e9 6-sets). No
  K6-free K102 contains Paley(101) minus ≤ 6 vertices. Rung 7 was running.
- P53: rung 2 OPENS (verified 54-vertex colouring). P73, P89: rung 2 dead.
- **P97 and P109 (ω=6): rung 2 is UNKNOWN at 1 h, even with the rung-1 lemmas**, so P281 rung 2 is out of
  reach. The Paley(281) delete-extend route is effectively closed by cost and by rigidity.
- Recommended pivot: exact lazy-SAT (CEGAR with the BK clique oracle) on structured 282-vertex
  families, i.e. Cayley colourings of all order-282 groups (previously only local-search floors) and
  bicirculants on Z141.

**2026-10-13: exact Cayley lazy-SAT (`scripts/cayley_sat.py`, doc [`docs/2026-10-13-cayley-lazy-sat.md`](../../experiments/symmetry-screens/2026-10-13-cayley-lazy-sat.md))
FAILED calibration at k=8.**
- The tool itself is solid: 7 tests, mutation-tested, and a CPython `hash(-1)==hash(-2)` dedup bug was
  caught by the full-check safety net; keys are now blake2b.
- Order-42 groups at k=5 are UNSAT.
- Z281 at k=8 could NOT recover Paley(281) in 10 min, either plain (9M clauses, 22 GB) or with
  lex-leader SB (3M clauses, still ~8k new per round).
- So exact SAT on the order-282 Cayley groups is not viable with CEGAR.

**2026-10-13: Cayley screen** ([`single-flip-check/docs/2026-10-13-cayley-screen.md`](../../experiments/symmetry-screens/2026-10-13-cayley-screen.md)). GAP 4.16.1 is built in
`single-flip-check/tools/gap-4.16.1` with SmallGroups. Orders 282–300 hold 1,170 groups (288 alone has 1,045).
- **Local-search floors are USELESS as a detector.** Z281, which contains Paley's 0, scores 750k–870k, the
  same as order-282 groups (670k–910k). Do not use floors to rule groups out.
- **Orbit method** (`src/bin/cayley_orbits.rs`, tested and mutation-tested, finds Paley(281) in Z281):
  exact enumeration of the colourings that are unions of ⟨phi, inversion⟩ orbits, m ≤ 26.
- **Stage 1 (m ≤ 24) running on M4 and M1** since ~00:30Z 10-14. Then m = 25 and 26 (~20B unions).
- P101 ladder rung 7 is DEAD as well (17.2B 7-sets).

**RESULT 2026-10-14: Cayley orbit sweep DONE.**
- All 1,171 groups of order 281–300, every automorphism-invariant (cyclic H) colouring with m ≤ 26: 22.8B
  unions, 150 core-h on M4 and M1.
- The ONLY mono-K8-free colouring is Paley(281), found 5×. NONE at orders 282–300.
- Next: the non-cyclic extension for the 801 uncovered groups (`orbits2`, heuristic 2-generated
  coverage), ~1–5 core-h per group.

**2026-10-15: non-cyclic extension.**
- Stage 1 (m ≤ 22): 800/801 groups, 4.16B checks, **0 zeros**. Only g288_407 was left, racing on both
  machines; the watch script kills the losing copy (pattern `orbits2/g288_407.orbits2`).
- **Stages m = 23→26 running** since 01:46Z under the detached driver
  `results/cayley-screen/stages-ext.sh` (log `stages-ext.log`). It is a shared queue: atomic mkdir
  claims on the M1 in `claims-m{M}`, partition shards in `shards-m{M}`, an audit after each stage, and
  a stop at the first zero or gap. Estimated 200 / 310 / 1,060 / 2,330 M4 core-h, about 8–9 days in
  total.
- To stop it, kill the stages-ext.sh process and both runners: pkill -f `cayley_orbits_run.py
  results/cayley-screen/ext-m` on both machines.
- µs per check is a closeness signal: slow groups (g288_1025/1037/406/405/645) have few mono K8s.
- 2026-10-15 11:55Z: ext stage 1 COMPLETE (801/801, 0 zeros). m=23: 604/606 units, 0 zeros, with an M1
  tail of 2 units. The driver is now PIPELINED (STAGES="24 25 26" AUDIT_FIRST="23"); m=24 started
  11:52Z. Unmeasured groups use the p90 rate. STOP-ext file = halt.
- 2026-10-15 17:11Z: m=23 AUDIT CLEAN, 606/606 units, 0 zeros, 21.0B unions, 7.84B checks, 203.5 core-h. m=24 running.
- 2026-10-16 08:59Z: m=24 AUDIT CLEAN, 650/650, 0 zeros, 43.9B unions, 15.7B checks, 385.5 core-h. m=25 started (1,477 units, ~2.5 days). Realised actual/est: M4 1.83, M1 4.08 (M1 process = 0.45 M4 core).
- 2026-10-18 15:04Z: the M4 RESTARTED (clean shutdown), which killed the driver. m=25 was at 1,463/1,477 units, 0
  zeros, 1,165 core-h. 14 units were lost mid-run (stale claims on the M1), and both machines sat idle ~8.5 h.
  Recovered 23:40Z with `results/cayley-screen/resume-after-reboot.sh`: cleared those 14 claims, reran the units,
  then `exec`s the driver with STAGES="26" AUDIT_FIRST="25". The watcher now lives at
  `results/cayley-screen/watch-ext.sh`, since the restart wiped /tmp, and it wakes only on NEW error lines.
  Neither the driver nor the watcher survives a restart: after any restart, find the unrecorded units with a
  stale claim and do the same.
- **2026-10-19 01:05Z: m = 26 RUNNING** (4,103 units, ~2,200 M4 core-h, ~5–7 days, M4 14 + M1 7). It was
  started by hand with `STAGES="26" AUDIT_FIRST="25"`; the resume wrapper was killed first. The m = 25 audit
  waits for the last m = 25 unit, g288_972_s1, still running on the M4.
  PLANNER LESSON: per-group rates must be POOLED (sum seconds / sum checks per machine), never the fastest
  record. Shards of one group differ up to 20× per check; the min planned a 28.7 h shard at 30 min.
  Fixed in `rates_from`. On m = 25 the worst actual/estimate went 32×→9×.
- **2026-10-19 02:10Z: m = 25 audit passed** (1,477/1,477, 0 zeros, 1,176 core-h).
- **03:09Z: m = 26 RESTARTED WITH NEAR-MISS RECORDING** (`NEAR_T=56 NEAR_KEEP=16`; new `cayley_orbits` args 6–7;
  old binary kept as `target/release/cayley_orbits.pre-near`).
  - It records unions with few mono K8 and their exact count c through e. Every c ≤ 8 is guaranteed caught.
  - Validated: on Z43 it flags only Exoo's Cyclic(43), with c = 5. Cost ≈ ×1.10 on the M4.
  - Why: every diagonal record since 1989 was near-miss + delete + repair.
  - The first m = 26 run's files carry a `-nonear` suffix.
  - Next after m = 26: near-miss passes for m ≤ 25 and the cyclic sweep; block-circulant families.
- **2026-10-22 22:40Z: the M1 dropped off Tailscale** (no ssh, no ping, not on the LAN). The M4 runner began
  skipping every unit it could not claim there ("CLAIM ERROR, not run").
  - It was paused with SIGSTOP (pid 75335).
  - Fix: `OFFLINE_CLAIM_DIR` in `cayley_orbits_run.py` claims locally and pushes those claims when the host
    answers (2 tests).
  - A second M4 runner took over (`ext-m26-m4b.log`, `offline-claims-m26`, seeded with the M1's 271 claims
    and the paused runner's 13 units).
  - `handoff-m26.sh` records and then stops the paused runner; its log is `handoff-m26.log`.
  - At the outage the stage was about 59% done by estimate, with 0 zeros and no near misses.
  - On the M1's return: check whether its runner survived; if not, its 7 claimed units need a rerun after
    the audit.
- **2026-10-23 03:00Z: the M1 came back** (slept, not rebooted; its runner survived). The hand-off recorded all 13
  paused results; 67 offline claims were pushed; one duplicate (`g288_340_s2`, which the M1 claimed after waking) was
  stopped. At 03:10Z the stage was 60.1% done; ETA about 25–26 Oct.
- **2026-10-26 07:18Z: m = 26 DONE, audit clean.** 4,103/4,103 units, 0 zeros, 0 near misses at NEAR_T = 56
  (every m = 26 union has c > 8 mono K8 through e), 391.3B unions, 3,590 core-h (M4 2,417 + M1 1,173). So the
  non-cyclic extension (801 groups, m ≤ 26) is COMPLETE: 617.2B unions over all stages, 0 zeros. Near misses were
  only recorded at m = 26; stage 1, m = 23–25 and the cyclic sweep ran without recording. Doc section "RESULT: the
  non-cyclic extension is complete". The M1's `suggestd` (macOS) crash-loops about every 30 min (a stack overflow in
  CoreSuggestions `mincut`) and takes a core. the owner said leave it for now (2026-10-25).
- **2026-10-26: near-miss calibration + prescribed-automorphism screen.**
  - **Calibration** (`results/cayley-screen/nearcal/`, NEAR_T = 14,000, which catches every c ≤ 2,000). Over
    cyclic partitions with m ≤ 20: Z281 gives Paley ×5 (the control), and the best non-zero c is about 8,300
    (g286_1, m = 16; total about 296k mono K8, 12× worse than the fleet). Nothing has c ≤ 2,000. The non-cyclic half
    (m ≤ 18) was running. ⇒ The NEAR_T = 56 re-runs of m ≤ 25 (about 1,800 core-h) are probably not worth it.
  - **New tool `src/bin/perm_orbits.rs`:** colourings invariant under a prescribed, possibly intransitive group,
    with an orbit-exclusion clique check. Tests `scripts/test_perm_orbits.py` (10, mutation-tested); families from
    `scripts/perm_families.py`; doc [`docs/2026-10-26-prescribed-automorphism-screen.md`](../../experiments/symmetry-screens/2026-10-26-prescribed-automorphisms.md).
    - Key perf lesson: a dense colour with NO clique stalled the per-colour early exit (1.3 s per union). A budgeted
      search interleaved over all (rep, colour) pairs makes it 0.7 µs per union.
  - **Screen wave 1 m ≤ 30 DONE 13:10Z: 4,018/4,018 families, 7.05·10^10 unions, 28.9 core-h (M1), 0 zeros.**
    Every family was fully enumerated. Results are copied to `single-flip-check/results/perm-screen/`. The 107
    wave-1 families with m 31–34 are also DONE (M4, 14:45Z): 3.12·10^11 unions, 69.4 core-h, 0 zeros ⇒ wave 1 is
    complete for m ≤ 34.
  - **Wave 2** (`perm_families.py --extra`) adds fixed points, non-cyclic M and copy swaps: 443 families with
    m ≤ 34, 3.27·10^11 unions. Its fixed points also cover n = 283, 287–289, 293 and 299, which wave 1 missed.
    Split: M1 `candidates2-m1.txt` (started 13:15Z); M4 `candidates2-m4.txt`, which starts automatically after the
    M4's wave 1.
  - **NEW perm_sat (2026-10-26):** lazy-clause CEGAR with incremental CaDiCaL (crate cadical 0.1.16, `plain` config)
    replaces 2^(m−1) enumeration. Key fact: ANY k vertices give a valid clause ("their parts are not all red/blue"),
    so clause minimisation, both-colour clauses and symmetry images (block_syms) are all sound, and certificates are
    trivial: `check_perm_cert.py` recomputes orbits in Python + drat-trim UNSAT. 17 tests + 6 mutants. An m = 47 family
    takes 0.01 s; 15/20 sampled m = 35–276 families finish within 60 s. Hard: families with small A (m 147–230)
    time out at 300 s. Runner: `results/perm-screen/run-sat.sh` (PERM_SAT_BIN override).
  - **RESULTS 2026-10-26:**
    - Set B: all 4,568 m ≤ 34 families (waves 1+2) are CERTIFIED with 0 zeros, in 30 CPU-s against ~400 core-h of
      enumeration. The M4's wave-2 enumeration was stopped as redundant.
    - Set A (m > 34) first pass at 60 s: 2,342 of 2,342 done, 1,847 complete and certified, 495 timeouts, 0 zeros.
      The 600 s retry runs as retry1 (125 families, M1) and retry2 (370, M4).
    - Fixes: a CaDiCaL terminate-callback deadline (a solve had run 582 s under a 60 s limit; the binary is now
      md5 34851f…); the checker uses LRAT + lrat-check (PERM_CERT_PROOF=drat for the old path); checker temp
      files no longer leak.
    - Measured, not adopted: lex-leader gives 1.5–2.5x but cannot be certified; kissat is only about 1.5x over
      one-shot CaDiCaL. Hard families are 94% CaDiCaL propagate, with long clauses of 11–22 parts.
    - The M1 deploy is binaries + scripts only (`~/ramsey-sat` has no src); copy binaries there and test on it.
    - 600 s retry of the 495 timeouts: only ~6% complete (M1 4/125, M4 18/231 at 22:00Z); hardness is not
      monotone in m (m=73 times out at 2 s/call, m=186 finishes). Probes on M1: CaDiCaL `default` config vs
      `plain`, and a 3 h limit on 3 families.
    - WAVE 3 (mixed orbit sizes): `perm_families.mixed_family(sizes, f, mults)` = Z_N on copies of Z_q, q | N,
      pairwise gcd >= 20 (heuristic); `--mixed OUT 282 300 20 4` -> 83,051 cands; 28,221 with m <= 100 running
      at 60 s (M1 sat-wave3-m1, M4 sat-wave3-m4 after retry2). 40-family sample: all certified, <= 4.6 s each.
      Tests scripts/test_perm_families.py (11).
    - 2026-10-27 BUG FIXED: vendored tools/drat-trim/lrat-check.c heap-overflowed its clause table on tiny CNFs
      (fewer clauses than literals/clause; segfault on M4 = 77 REJECTED, silent UB elsewhere). Patched (src md5
      3abd74d3…) on both machines; test test_a_tiny_certificate_with_long_clauses_is_certified. Only certs with
      <= 28 clauses checked by lrat-check are suspect: 11,214 re-run in sat-recheck-tiny (M4); wave3b-m1 (M1,
      started before the fix) needs the same tiny re-check when it ends. drat-trim results (set B) unaffected.
    - 2026-10-27: tiny re-check PASSED (11,214/11,214 certified). Wave 3 m<=100 RESULT: 27,979/28,221 certified,
      242 timeouts, 0 zeros. Set A final 1,881/2,342 (461 timeouts at 600 s). 101<=m<=150 M4 share: 10,917/13,626
      certified, 0 zeros; timeout rate at 60 s climbs ~10% (m 100) -> 30% (m 145) -> ~60% (m 195), so m>200
      at 60 s is poor value (~250 core-h for ~20%). 151-200 running both machines.
    - HARD TAIL IS BEYOND THIS METHOD (doc "Hard-tail probes"): 95% of a timeout is CaDiCaL propagate; nulls =
      longer limit (10x/18x), default config, kissat, lex-leader, short-clause preload (perm_sat_pre
      PERM_SAT_PRELOAD, 1.9x slower net), cube-and-conquer (PERM_SAT_CUBE, same CPU), extra single-copy symmetries
      (1.32x slower: big groups bloat the clause DB). Dropping symmetry images is >=5.5x SLOWER (images essential).
      Don't re-try these; the only untried lever is symmetric propagation inside the solver (needs IPASIR-UP, not
      in the cadical 0.1.16 crate).
    - NEW CLASS: prime-power cyclotomic fields (scripts/field_families.py, test_field_families.py 11 tests):
      F_q, q=p^k, k>1, H index e, +/- Frobenius; never screened before (cyclotomic sweep = primes only, Cayley
      screen = orders <= 300). RESULT q<=512: 107 fams, 87 CERTIFIED, 0 zeros, 20 timeouts at 600 s (every plain
      fam m>=48 times out; fields go hard at low m). Bug found+fixed 10-27: with Frobenius in A, mult by g is a
      symmetry only if e | p-1 (use g^t, e | t(p-1)); perm_sat's own guard caught it, nothing wrong certified.
      513..1024 (218 fams, perm_sat_wide) DEFERRED behind the Cayley run below.
    - NEW CLASS 10-27: Cayley partitions 27<=m<=100, all 1,171 groups of order 281-300 (old Cayley screen stopped at
      m=26 = enumeration limit). scripts/gap_cayley_families.g (A = left mult + phi, syms = centraliser of phi),
      test_cayley_families.py 9 tests, 210,872 families (207,742 of order 288) in 106 shards lowest-m-first,
      results/cayley-families/run-shards.sh (mkdir claims, CLAIM_SSH for M1). Sample: 51/60 complete <=60 s,
      median 0.46 s, all m<=65 under 2 s. Positive control PASSED: shard s0000 2000/2000 certified, the only zero =
      c281_1_49_m28 = Paley(281) (srg 281,140,69,70). Runner A 2 jobs 10 s from 09:20Z; runner B 14 jobs queued
      behind wave3c-m4. Then: 60 s pass on the 10 s timeouts. M1 takes s0098-s0105 (pre-claimed on M4, 3 jobs, reverse; waiter copies to results/cayley-families/m1/). Wave 3 101-150 DONE: 16,319/20,440 certified, 0 zeros. Wave 3c 151-200 M4 share DONE 10-27: 5,903/10,410 (M1 share 5,206 running). Cayley 13:20Z: 60,872 fams, 59,860 certified, 0 zeros beyond Paley; m<48 ~all close at 10 s, m=100 only 25/872 (closers have big sym groups). 60 s probe on 274 timeouts: 138 certified (m 51-80 ~65%, m 95-100 13%). Full-normaliser syms NULL (0/10 converted). 60 s pass 1 = 8,622 timeouts m<=80 in results/cayley-families/t60 (run-batches.sh; M4 b0000-b0014, M1 b0015-b0017). LESSON: `pgrep -f PAT` inside `sh -c '...PAT...'` matches its own shell, so use the [r]un bracket trick. GAP needs `< /dev/null` (error => break loop hangs). 23:10Z 10-27: wave3c 151-200 FINAL 8,875/15,616 (17 redo: 8 cert). Cayley 10 s 97/106 shards: 190,872 fams, 154,906 cert, 35,965 timeouts, only Paley; M1 shards m 95-100 only 422/10,872 (3.9%). M1 now on t60 b0017→b0015 (14 GB free at start; waiter exits early if <3 GB). 10-28 04:21Z: M1 t60 share 681/1,122 cert (61%, m 75-80). LESSON: a chain waiting for BOTH runners idled 14 cores 2.4 h behind the 2-job runner; chain each runner separately. Pass 2 = t60b/ 30,778 timeouts m 81-94: M4 b0000-b0052 (chained behind pass 1 via scratchpad chain-t60b.sh), M1 b0053-b0074 (200/batch for disk, started 04:24Z). M1 disk only 8 GB free: something outside ramsey-sat took 4 GB at 03:31Z. 10-28 05:30Z CAYLEY 10 s PASS DONE: 210,872 fams, 156,428 complete+CERTIFIED, 54,444 timeouts (27-50: 34, 51-80: 8,802, 81-94: 30,778, 95-100: 14,830), only zero = Paley control. M4 t60 b0000/b0001 (m 51-52): 355/500, 384/500. 10-28 11:07Z PASS 1 DONE: 5,936/8,622 cert (69%), 2,686 timeouts, 0 zeros, 75.6 core-h; 1,877 of the completions took <10 s = LOAD timeouts in the 10 s pass (same iteration count). Pass 2 M1 m 93-94 only ~22% at 60 s. M1 free disk 14→6.2 GB by 11:35Z, NOT ramsey-sat (1.9 GB): external growth, ~0.35 GB/h; Homebrew cache 4.6 GB, JetBrains 6 GB (user's call). QUEUED on M4 via results/cayley-families/chain-seq.sh (pids 68691 14 jobs, 68708 2 jobs) behind t60b: t300/ (2,770 m≤80 open after 60 s, at 300 s, 12×250) then t60c/ (14,770 m≥95 10 s timeouts at 60 s, 30×500). Waiter b1232w6s0 = M4 t60b done. 10-29 06:15Z M1 t60b share DONE 822/4,400 (19%, m 93-94); M4 t60b 5,903/18,000 so far (48% at m81 → 17% at m90). M1 now on t60c b0021-b0029 (pre-claimed on M4; waiter bzie5ts8y copies to t60c/m1/). 10-29 14:27Z PASS 2 DONE: 8,326/30,778 (27%), 22,452 timeouts, 0 zeros, 425.8 core-h (~20 cert/core-h vs 78 pass 1). M4 on t300 since 14:27Z. M4 DISK: 134→52 GB free in 35 h, NOT the screen (results 8.7 GB, VM 21 GB, no snapshots, deleted-open 1.3 GB); unreadable without Full Disk Access; monitor bwcbqywcp alerts <20 GB. 10-30 09:40Z: M1 t60c share 307/4,270 (7.2%, m 99-100); t300 (m≤80, 300 s) 1,412/2,520 (56%) so far — Cayley tail DOES convert with longer limits (unlike set A). Yields cert/core-h: 78.5 → 19.6 → 9.8 (t300) → 6.7 (t60c). NULL: iso-duplicate families (iso-probe/iso.g, 832 pairs in 3 groups, 0 dups; 88% of open have order-2 phi = impossible). Cross-family clause seeding NOT tried: same mechanism as the null preload. QUEUED t300b/ (22,452 pass-2 timeouts at 300 s, 90×250): M4 chains 85104/85121 after t60c; M1 every 7th batch (12, chain pid 629 on M1 after t60c2). 10-30 07:15Z t300 DONE: 1,551/2,770 cert (56%), 1,219 timeouts, 0 zeros, 159 core-h (9.7/core-h); survivors S(t) ∝ t^-0.5 (slope constant 60-300 s) ⇒ 1,500 s would give ~670 more for ~250 core-h, tail never closes by time alone. 13:18Z reap-timeout-certs.py (deletes 0-zero timeout certs while chunk's perm_sat runs; safe, timeouts never count) on M4 t60c/t300b + M1 t60c2/t300b. RELABEL PROBE (results/cayley-families/relabel-probe, M1 2 jobs, 80 runs = 10 done-in-120-300s + 10 timeouts × 4 random vertex relabelings at 300 s, no certs): tests whether the heavy tail is run-to-run spread (⇒ restart portfolio lever) or instance hardness; compare iterations to t300's deterministic ones. RELABEL PROBE NULL (10-30): 14 completing relabellings needed 0.90x the original iterations (0.73-1.02), 0/40 timeout relabellings completed ⇒ tail = instance hardness, restarts useless. NEW LEVER UNDER TEST: perm_sat_multi (src/bin/perm_sat_multi.rs, PERM_SAT_MULTI=K, K=1 ≡ perm_sat byte-identical; perm_sat md5 unchanged) takes up to K cliques/colour/union (Cayley = 1 orbit ⇒ perm_sat gets ≤1 per colour); K=4 on 5 m=60 fams: 3.7-4.3x fewer iterations, certs CERTIFIED. A/B results/cayley-families/multi-ab on M1 (K=1/4/16, 20 fams, 300 s). M1 disk ~0.5-4 GB free, filled by macOS update/assets (not ramsey-sat, 1.8 GB); M1 t300b guarded (≥8 GB) via chain-guarded.sh. 10-30 17:20Z t60c DONE: 1,234/14,770 (8.4%), 0 zeros, 235.7 core-h (5.2/core-h); reaper freed 52 GB on M4. M4 on t300b since 17:08Z. ~37,260 Cayley fams open (1,219 m≤80 @300 s, 22,452 m81-94 @60 s, 13,536 m≥95 @60 s, 52 probe).
 A/B 1 (t300 residue, 20 fams): K4 1.41x, K16 1.52x on completers, 0/10 timeouts converted. A/B 2 (10-30 19:20Z, multi-ab2, 30 fresh t300b m=83 fams, 300 s): K1 6/30 vs **K4 11/30** complete, 5 converted, 0 lost, both-complete median 7.7x faster; 5 real K4 certs via run-sat.sh CERTIFIED (incl c288_639_245, K1 timeout → K4 86 s). **t300b SWITCHED TO K=4 19:35Z**: hand-over-claims.sh claimed 75 unclaimed M4 batches in t300b/claims (K1 runners finish b0001/b0002 then exit), claims-k4 + chain-seq 14/2 jobs with CLAIM_DIR/PERM_SAT_BIN=perm_sat_multi/PERM_SAT_MULTI=4 (logs run-t300b-m4{a,b}-k4.log, reaper reap-t300b-m4-k4.log). b0000-b0002 stay K1 (their timeouts → later K4 pass). M1: A/B 3 multi-ab3 (K4/8/16, 30 fams b0013 m=85) then K4 guarded chain (≥8 GB). Later: rerun t300 residue + t60c timeouts at K4. A/B 3 (10-30 21:10Z, multi-ab3, 30 fams m=85): K4 6/30, K8 6/30 (0.89x), K16 5/30 (0.78x, lost 1) ⇒ K=4 stays; clauses at timeout grow with K. A/B 4 (K2/3/4/6 on multi-ab2 fams) on M1 while its t300b waits for disk. PRODUCTION CONFIRMS: t300b b0003 (m=82, K4) 77/250 CERTIFIED (30.8%), 16.6 core-h, 4.63 cert/core-h vs K1 b0000 52/250 2.78 and b0002 45/250 2.37 ⇒ 1.7-2.0x. Next pass candidates at K4: t60c m≥95 timeouts (13,536), t300b b0000-b0002 K1 timeouts, t300 residue (A/B 1: 0/10 conv). DOCS 10-30 22:30Z: doc has a Status block at top; multi-ab*/README.md + k4-tail-probe/README.md; M1-only fams/certtest copied back to M4. K4 tail probe (40 t60c m≥95 timeouts, K4 900 s) queued on M1 after A/B 4 → sets the m≥95 pass time limit. A/B 4 (23:10Z): K2/3/4/6 = 9/11/11/9 complete, 4.51/5.66/5.81/4.48 cert/core-h ⇒ K=4 optimum (flat 3-4). Tail probe running on M1. **NEW RECORD 2026-10-30 23:40Z: 24,927 mono K8** (−512, −2.0% vs 25,439): Paley(281) + vertex whose row is invariant under the order-7 multiplier subgroup (41 orbit vars, weighted orbit-collapsed extension CNF, tabu, 18 s, 3/3 restarts). Verified 3 ways (full-CNF recount, worker get_cliques_comprehensive via bound_headroom, clique_census; all give 25,439 on 3334326 control). ≥96 flips from every equivalent image of 3334326 ⇒ unreachable by local search/windows. Files single-flip-check/results/symmetric-row-min/ (paley281-h7-24927.bits, h7-24927.row), tool scripts/symmetric_row_min.py, doc docs/2026-10-30-symmetric-row-record.md. NOT in DB; inserting/seeding a fleet campaign = the owner's call. Still Paley+1 ⇒ cannot reach 0. sweep1 (h=7,5,4,composites,2, then H=1 descent from it) running. K4 TAIL PROBE DONE 10-31 01:37Z (M1): 8/40 complete by 292 s, 0 more by 900 s ⇒ 300 s limit. **t300c/** = all 13,536 t60c m≥95 timeouts (t60c + t60c/m1, md5-checked vs fresh collect_timeouts), 55 batches of 250 sorted by m, QUEUED on M4 via chain-seq after run-t300b-m4{a,b}-k4.log (14/2 jobs, CLAIM_DIR=t300c/claims, K4), reaper reap-t300c-m4.log already running; ~1,000 core-h for ~2,700 certs; no M1 share (disk). Record follow-ups 10-31: sweep1 best per h = 140/70: 31,360; 35: 31,780; 28: 27,006; 20/10: 27,460; 14: 24,927 (record row is order-14 invariant); 7: 24,927 (11/13); 5: 25,345; 4: 26,032; 2: 26,207 (tabu weak, space contains 24,927); H=1 tabu 3,000 steps from 24,927: no gain. Anti-invariant rows (non-square multiplier + complement, 8|h, `H=8a`): 280a/56a/40a/8a = 31,360/27,006/27,460/27,006, nothing new. 24,927 graph is a strict single-flip local min (39,621 flips: 1 neutral (row bit 0), core flips ≥ +638). New tool scripts/two_vertex_min.py: Paley(281)−0 + two vertices with weighted orbit clauses (K7 core + K6 pair clauses, 10,780,000 red K6 enumerated by translation), contains Paley+1, start from 24,927 reproduces it bit-identically; sweep running in results/two-vertex-min/. symmetric_row_min.py gained `exact H` (RC2Stratified proven optimum, exact.jsonl) and anti families; tests scripts/test_symmetric_row_min.py, test_two_vertex_min.py.

**2026-10-31 04:30Z record follow-ups (all in docs/2026-10-30-symmetric-row-record.md):** Rust engines src/bin/wtabu.rs (weighted tabu, incremental, tenure n/8 best for h=7/5, kicks never help) and src/bin/wexhaust.rs (Gray-code exact ≤26 vars; RC2 too slow). **24,927 PROVEN optimal among order-14-invariant rows** (all 2^21). wtabu sweeps: one-vertex h=5 25,345 / h=4 26,032 / h=2 24,927 (only 1/100 restarts — record is a rare deep basin) / h=1 random 25,545, from record 20/20 stay. Two-vertex (Paley−0 + x,y): h=20/10 = 27,000 (beats Paley+1's 27,460 at that h) but h=14/7/5 return the Paley+1 optimum (x=QR) and h=4 = 26,032 ⇒ nothing below 24,927. **src/bin/pair_scan.rs** (hoisted-only production stage, validated vs hoist_equiv_replay): record is PAIR-LOCKED (392.5M units, 0 improving, 9.8 s on 3 threads). **src/bin/offline_descent.rs** = fleet best-novel walk offline (hash-set memory, ILS kicks, recount self-check, ~11 s/stage) — running from the record: results/offline-descent/record-s1/ (1,000 stages, kick 150/60); floors < 24,927 saved as floor-COUNT.bits. This is the no-DB stand-in for "seed a fleet campaign from 24,927" (still the owner's call, unanswered).
**10-31 07:10Z:** offline_descent 1,000 stages from 24,927 → NO floor below it (drifts to ~25,1xx on 281-row plateau; 60-flip kicks → ~73k then undone: kicks are noise on a Paley core). Fleet record 3334326 also has ALL 25,439 K8s through vertex 281 ⇒ fleet descents were row searches; seeding fleet from 24,927 likely = this walk. Remaining lever = the 281-var row MaxSAT at h ≤ 2 (asymmetric). wtabu gained `ils` (restart from best + FLIPS random flips; symmetric_row_min.py `ils`); sweep4.sh (3 lanes, h=1/h=2 from record + h=1 from h5/h4/h1 seeds) running.
**10-31 08:30Z:** sweep4 ILS NULL: from the record, ≤25 random flips (of 281, h=1; or of 141, h=2) ALWAYS return to 24,927, 50 flips half the time ⇒ record = bottom of a wide funnel, nothing lower inside. ILS from other seeds stays in their funnels; best non-record row 25,119 (h1-25119.row, from h5 seed, 122 bits away, not an image). ⇒ need BREADTH (independent starts), not depth. Launched M1 (8 GB, ~3 GB disk free, idle fleet) `~/ramsey-sat/rowmin/run-h2.sh`: 4 lanes of random h=2 wtabu restarts (3.8 ms/step on M1 P-core, ~1,200 restarts/h; stop: touch STOP); wtabu now prints each restart's row. New tools: `wexhaust WCNF K` top-K + `symmetric_row_min.py top H K` (classes merged by `canonical` = min image under z→az, complement for non-square a) → top-hH.jsonl, to seed h=2 descent from the next-best order-14 rows. 15 tests pass.
**10-31 10:30Z:** h=2 is now well sampled, NOTHING below 24,927: M1 780 random restarts, 3.6M steps, 7 hits all = record or twin (1 hit per 450k steps at 10k-step restarts, 600k at 3k) + memetic (`wtabu memetic`, sweep5: seed 2 hit at 42k steps and the population filled with record images; seed 1 stuck at 25,409 ⇒ memetic ≈ random restarts, not scaled). Every 24,927 hit = record or its bit-0 twin; next h=2 basins 25,409/25,455/25,496/25,516… (same ones memetic finds). Top-14 list: record is an outlier (next 25,886, 27,006, 28,833). Two-vertex h=2 from the record: x stays QR. ⇒ remaining unexplored space = ASYMMETRIC (h=1) rows; 25,119 (from h5 seed) shows asymmetric descent beats symmetric non-record basins. RUNNING: M1 `~/ramsey-sat/rowmin/run-h1.sh` = h=1 ILS (40×3000, 15 flips) from each seed in seeds/ (16 deep h=2 basins; mkdir-claim queue, add seeds any time; stop: touch STOP1; h1.wcnf 676 MB RSS/lane on the 8 GB M1); M4 sweep6.sh = `symmetric_row_min.py census H …` (new, tested; census-hH-sS.jsonl) for h=5,8,10,4,7,8a → more seeds. Watcher b1o7nc6ii alerts on any M1 restart <24,927. Doc sections "Memetic tabu search" (results) done.
**10-31 11:43Z:** (1) h=1 ILS from the 16 deep h=2 seeds: 7 classes 25,331–25,513, all 88–106 bits from the record ⇒ h=2 seeds are a dead end. (2) **NEW best non-record row 25,021** (`results/symmetric-row-min/h1-25021.row`, recounted, asymmetric, 105 bits from the record): h=1 ILS from the rare h=5 census class 26,240. 25,119 and 25,164 also come from h=5 seeds, and all three are 12–45 bits apart ⇒ **an "h=5 region" separate from the record, 94 above it = the live lead.** h=4 seeds give 25,949+. (3) The "122 bits" for 25,119 was wrong: it is 110 (affine) / 112 (multipliers). (4) **`wtabu_flat`** (src/bin/wtabu_flat.rs, test scripts/test_wtabu_flat.py): inline-member incidence layout for uniform instances, IDENTICAL output to wtabu, ~10–12× faster at h=1 (≈1 ms/step under load; wtabu's cost was ~450k random DRAM reads per step). M1 build: `rustc --edition 2021 -O…` (plain rustc = 2015 edition fails on TryFrom). (5) RUNNING: M1 `run-h1f.sh` (wtabu_flat; seeds first, random 10k/30k-step chunks when the queue is empty; stop: touch STOP2) with 32 random h5-invariant rows queued; M4 `sweep7.sh` (short h5 census → more seeds; ILS from 25,021 with 25/40 flips and from 25,119 with 25). Watchers: b1c8wcyii (M1, uses ~/ramsey-sat/rowmin/subcheck.sh because the M1 login shell is zsh and a no-match glob kills the command) and b9akqpwx7 (M4 rand-h1/ + census). The M4 rand-h1.sh 100k-step lane was stopped after 3 chunks.
**10-31 ~12:05Z: 24,993** (h1-24993.row, 66 above the record) found TWICE: by random h5-invariant row h5r-10 (M1) and by ILS from 25,119 with 25 flips (sweep7). The h5 region is a tight cluster (elites 13–42 bits apart, all ~105 from the record, still near h5 symmetry). Random unpolished h5 rows work: 2 of 32 ended below 25,100. RUNNING: M1 queue of 45 crossover children `c5x-*` (aligned elites, uniform crossover at differing bits) + 64 more h5r + 47 h5s census classes; M4 sweep8.sh (ILS from 24,993 with f15/25/40; from 25,082/25,164/25,274 with f25). Waiters: b53oqmiv7 (c5x), b6gvcea8e (sweep8).
**10-31 12:35Z:** The h5 region floor is 24,993. Evidence: sweep8 ILS from 24,993 with f15/25/40 always returns (24,995 is a neighbour), the other elites descend to it, all 45 crossover children end ≥24,993, and all 47 h5 census classes end ≥24,993. So there are TWO deep funnels: the record 24,927 and 24,993. sweep6 census complete: no family has a non-record class below 25,345. RUNNING: family breadth test = random rows from h2/4/7/10/14/8a + a fully random h1 CONTROL (fam-h1, does ILS alone find deep funnels?), each 24 seeds, with ILS 40×3000/f15. M1 runs fam-h1/h10/h14/h2/h4 (waiter bwv8wrazn); the M4 queue-h1.sh (3 lanes) runs fam-h7/h8a (waiter bghwor7tu). M1 helper ~/ramsey-sat/rowmin/bests.sh PREFIX [count].
**10-31 13:05Z family breadth test (168 seeds, logs m1-h1-ils/fam/):**
- Deep funnels are reached ONLY from symmetric starts. A fully random row + the same ILS never got below 25,330 (24 tries).
- h14 random rows → the record 5/24 (+ the h5 region). h5 → 24,993 region. h4 → 25,021. h7 → a THIRD funnel 25,113 (h1-25113.row, also reached from one h5 seed; sweep9 shows it is that funnel's floor). h2/h10/h8a → ≥25,384.
- Funnel floors so far: 24,927 < 24,993 < 25,113 < 25,184 ….

RUNNING ~4 h:
- M1: h5r-40..95, then g-h7 ×200, g-h4 ×100, g-h10 ×100 (waiter bf79e3ydl).
- M4 queue-h1.sh (3 lanes): g-h20 ×100, g-h28 ×60, then t14-* = all 201 non-record top-h14 classes (waiter b4tjitzcw).
**10-31 15:34Z M4 half of the large run: nothing below 24,927.** t14: 109/201 reach the record (31/40 for the best ranks, falling to 15/40), the rest stay ≥25,128. g-h20 → 25,008 ×2 (h1-25008.row, an h5-region elite 19 bits from 24,993); g-h28 → the 25,021 class. M1 (partial, 249/400): g-h7 → record ×2, g-h10 → 25,021 and 25,113. Still 3 deep funnels only. RUNNING from 15:40Z: M4 queue `e-*` = one seed per class of EVERY row of the small families (h28/35/40/40a; 310 classes, scripts/family_seeds.py), waiter brqx4bcof. M1 still on g- seeds (waiter bf79e3ydl).
**10-31 18:10Z, all NULL (nothing below 24,927, still exactly 3 deep funnels):** M1 g-h7/h4/h10 ×400 (record ×2; 25,021 is a common stop reached from h4/5/7/10/28); every small-family row (e-*, 310 classes: record ×2). Four new seed ideas tried and dead: pattern rows (functions of Paley adjacency to random T; optimum = vertex copy 31,360), mixed families (order a on QR, b on QNR; best = contained symmetric row), projections (a deep row is near only ONE symmetry: record exact h14; 24,993 11 bits from h5; 25,113 44 from h2, 83 from h7), crossovers between funnels (72 children return to the nearer parent). RUNNING: long-h1 = 400-restart ILS from fully random rows (M4 12 runs, waiter bi81t94p5; M1 8 runs via ~/ramsey-sat/rowmin/long-h1-m1.sh, waiter b2tkcd7bc; M1 run-h1f.sh stopped via STOP2) — tests whether deep funnels need symmetric starts or just more ILS budget.
**10-31 18:50Z CORRECTION:** "deep funnels only reachable from symmetric starts" is WRONG beyond 40 restarts. 400-restart ILS from 12 fully random rows: L-4 reached the 24,993 class at restart 280 (25,708 at r40); 5/12 bests came after r180. Symmetric starts are a shortcut. Still nothing below 24,927; the record not yet reached from random. RUNNING: M4 lqueue/ (queue-h1n.sh, 3 lanes) = 48 lowest non-satellite mid-level endpoints of all 1,563 earlier runs continued to 400 restarts; M1 long-h1 (8 random) then ~/ramsey-sat/rowmin/lqueue/ 40 random B-NN at 400 restarts (queue-h1n-m1.sh). Watchers bdtl510g5 (M4 long) and b16vaii4h (M1 long, subcheck2.sh). M4 disk 19 GB free (screen certs ~0.6 GB/h + a macOS AssetsV2 download); watcher bwfswvx2j alerts <12 GB.

**11-01 20:20Z:** lqueue results: M4 arm A (48 mid-level endpoints → 400 restarts) gave the record (A-37, a 25,357 h28 endpoint, r191), 24,993 and 25,021; 33/48 never improved. M1 arm B: a FULLY RANDOM row (B-03) reached the record itself at r295 — first time from random. All deep results are exact known classes (row_classes.py, needs conda python). Across 80 long runs: 7 deep hits, ALL in the 3 known funnels → a deeper funnel, if any, has a much smaller basin. M1 rebooted 10-31 21:27Z (macOS 27.2 self-installed), killed its queue at 12/40 (B-12..15 partial); restarted 11-01 20:19Z (waiter wait-m1-lqueue.sh; remote status via ~/ramsey-sat/rowmin/m1q-status.sh — inline `pgrep [x]` over ssh hits zsh glob errors). M4 now runs deep-ils.sh/deep/ (improvement-only ILS, 2,000 restarts, record k10/25/50, 24,993 k15/35, 25,021 k25). M4 caches cleared 11-01 by the owner's request (Homebrew, all IntelliJ caches, docker build cache): free 16 → 36 GB.
11-01 21:50Z: M1 lqueue DONE (B-16..39 nothing below 25,232; logs archived to results/symmetric-row-min/m1-h1-ils/lqueue/). Totals: 104 long runs, 7 deep hits, all known classes; a 25,232 class (88 bits from record) is the commonest mid-level end (6 runs). M1 now runs deep-ils-m1.sh deep/ (25,113 k15/k35, record k100, 24,993 k70; waiter wait-m1-deep.sh).
11-01 23:00Z: deep-ils DONE both machines, all null. Return rates: record k10 100%, k25 99.8%, k50 58%, k100 0% (lands ~random, median 26,302) → record funnel 50–100 bits wide, nothing lower at its rim; 24,993/25,021/25,113 likewise. NOW: M4 h10top.sh = EXHAUSTIVE h=10 (2^29) in 32 parts via scripts/split_wcnf.py (parts in session scratchpad h10/, regenerable) → merge scripts/top_parts.py 10 5 results/symmetric-row-min/h10top 2000 → top-h10.jsonl → polish lowest classes at h=1 with 40-restart ILS (random rows never < 25,330 at 40). M1: lqueue2 = 100 random C-NNN at 400 restarts (waiter wait-m1-lqueue2.sh; m1sub.sh/m1q-status.sh take QDIR).
11-02 00:20Z: h=10 EXHAUSTIVE DONE: 27,460 PROVEN optimal among order-10 rows (32 parts). top 2,000 rows = 73 classes; 40-restart polish (t10q/) → 24,993 class + 25,128 (25,113 funnel, 11 bits) + 25,175 ×2 (h5 region); 5/73 < 25,330 vs random 0 → h10 starts beat random but lead to KNOWN funnels (h10 ⊃ h5, h2). Rerunning with 20,000/part (h10top20k/ → top-h10-20000.jsonl, ~700 classes; waiter bgj6q11e1) then polish all. Suite: 262 pass; 2 pre-existing errors = highspy not installed in conda (test_paley_neighbourhood MIP) — not installed (the owner's call).
11-02 00:49Z: the owner asked to PAUSE M4 Ramsey work for 2 h (he needed the machine). SIGSTOPped 48 procs (15 perm_sat_multi, cadical check, 3 wexhaust h10top20k, drivers) via ~/IdeaProjects/ramsey/.tmp/m4-pause/pause.sh; detached timer (PID in timer.pid) runs resume.sh at ~02:49Z (SIGCONT, checks PID→comm). Reusable for future pauses. perm_sat_multi timeouts are wall-clock (Instant), so the ~15 in-flight t300b families will log "timeout" after resume — conservative, re-run them later if wanted (b0045 c004/c005, b0049 c014–c026). M1 lqueue2 untouched (its waiter died with the session restart).
11-02 01:53Z RESUMED after the owner's pause: the M4 had REBOOTED (~00:50Z), so the SIGSTOPped jobs were gone and the resume timer too. OrbStack does NOT autostart after reboot (open -a OrbStack; stack came up healthy, fleets still PAUSED, Redis loaded 5.57M hashes); the GPU-fleet launchd agent DOES restart (16 idle workers). Reboot wipes /private/tmp → scratchpad files gone: h1.wcnf now persisted at results/symmetric-row-min/wcnf/h1.wcnf, h10 parts at results/symmetric-row-min/h10parts/, watcher scripts at ~/IdeaProjects/ramsey/.tmp/watchers/. Screen restart: t300b b0045/b0049 chunk dirs + logs renamed *.interrupted-20261102 (143 MB + 411 MB, deletable with the owner's OK), claims-k4/b0045,b0049 released, runners relaunched (run-t300b-m4{a,b}-k4r.log, PERM_SAT_BIN=perm_sat_multi PERM_SAT_MULTI=4, CLAIM_DIR=t300b/claims-k4), t300c chains + reapers relaunched. Batches b0006/13/20/…/83 (every 7th, 12) were the M1's t300b share: its runner DIED in the 10-31 21:27Z M1 reboot (b0006 interrupted, 11 never run) — unnoticed until 11-02. HANDED TO THE M4: released from claims-k4, claimed on the M1 (t300b/claims + HANDED-TO-M4.txt) so a restarted M1 runner skips them. M1 lqueue2 56/100: C-030 reached the RECORD (2nd random hit), C-046 25,008, C-038 25,021, C-050 25,128.

**11-02 03:03Z:** h10top20k merged: the 20,000 lowest order-10 rows form 719 classes (first 73 = the 2,000-row classes; min still 27,460). Polish of the 646 new classes (40 restarts, `t10b/`, 3 lanes) started 03:06Z; watcher `.tmp/watchers/wait-t10b.sh` flags any `best` < 24,927. M1 lqueue2 at 80/100, no sub-record.

**11-02 04:25Z:** M1 lqueue2 DONE (100 random rows × 400 restarts): record ×2 (C-030, C-086 twin), 25,008, 25,021, 25,128/25,174 (25,113 funnel), new isolated 25,184; nothing below 24,927. 156 random long runs total → 9 deep, all known classes. **04:55Z:** M1 now runs the TWO-VERTEX family at h=2 (281 vars, 15.8M mixed-size clauses → `wtabu` not wtabu_flat, 2.5 GB, 1 lane only on the 8 GB M1): `scripts/two_vertex_wcnf.py` (+test), `results/two-vertex-min/wcnf/tv2.wcnf` (sha dd6e6941), 33 seeds (record, 16 h2 classes, 16 random), `~/ramsey-sat/rowmin/queue-tv2-m1.sh 1 40 tv2q`, status `tv2q-status.sh`, watcher `.tmp/watchers/wait-m1-tv2q.sh`.

**11-02 07:40Z:** t10b DONE: all 719 order-10 classes polished (40 restarts) → 11 deep, all known classes; the RECORD from t10-542 (rank 542!), nothing below 24,927 (`t10b/ranking-all.txt`, `classes.txt`). **Two-vertex h=2 is a dead end for local search:** all 160 restarts (incl. random starts, x 67 orbits off QR) end with x EXACTLY = QR after the first descent → the family's local minima are Paley+1 graphs; tv2q STOPPED (touch STOP). M1 lqueue3 16/100: record again (D-010), 24,993 ×2. **NEW ENGINE `src/bin/wpt.rs` = parallel tempering** on flat (h=1) WCNFs: `wpt WCNF SWEEPS REPLICAS TMIN TMAX SEED THREADS [init|-] [report]`, tests `scripts/test_wpt.py` (5 pass: brute-force optimum, thread-count independence, recount). Speed on the loaded M4: 32 replicas ≈ 0.15 s/sweep on 3 threads. Calibration logs `results/symmetric-row-min/pt/`. Energy scale: T≤10 frozen, T≈100 → E≈31k, T=300 → 39k.
**11-02 10:10Z PT results:** plain tempering 40k sweeps (28 replicas, T 9–160, 3 threads): M4 25,222 (h5 region, 22 bits from 25,021), M1 25,174 (known class in 25,113 funnel); both passed 25,232 attractor → SAME funnels by a different dynamics, floors not reached, per core-hour no better than tabu-ILS. Added `quench_every quench_steps` (tabu copy of the coldest replica, prints `quench S: COST ROW`); runs pq-m4-s5 / pq-m1-s6 (quench 500/3000) from 10:12Z, watcher `.tmp/watchers/wait-pq.sh`. OPS GOTCHA: TaskStop on a backgrounded tool call KILLS local nohup children started in that call (lost the first pq-m4 launch) — launch local nohup jobs in their own call; ssh launches of nohup jobs can hang the ssh: use `ssh -n -f <m1-host> 'cd … && nohup … > out 2>&1 < /dev/null &'` (returns at once). 10:20Z: 2nd M1 lane added to lqueue3 (`lqueue3-run2.out`).

**11-02 12:55Z PT+quench DONE:** both runs (M4 seed 5, M1 seed 6; 28 replicas, T 9–160, quench 3,000 tabu steps every 500 sweeps) reached the RECORD from a random row: M4 at sweep 18,500, M1 at sweep 7,000. The cold replica itself got there (the quench does not feed back). After that, the cold end stayed in the record funnel for 94 of 111 quenches. It left only for 25,021 (h5 floor, the exact h1-25021 row), 25,155 (h5 region) and 25,132/25,163 (25,113 funnel). That makes 2 of 4 tempering runs reaching the record. Strongest evidence yet that 24,927 = the Paley+1 row optimum, but not a proof. Files: pt/quench-rows.txt and pt/quench-classes.txt, documented in the doc. NEXT launched: core-vertex row re-opt on the record graph (rowopt_pilot vertex, 21 order-14 orbit reps (0 and 3^i mod 281), 300 s each, 3 lanes, results/symmetric-row-min/core-rowopt/). Every record K8 contains vertex 281, so f0(v) = K8s through v is the most such a move can save (f0(0)=21, avg ≈621). Watcher bgqyfannh (.tmp/watchers/wait-core-rowopt.sh).

**11-02 13:30Z core-vertex re-opt DONE: 0 of 21 orbit reps improve.** 21 + 14·Σf0 = 174,489 = 7·24,927 (check OK). The cheapest single flip at a core vertex is the +61 orbit at (70,281); the cheapest core-core flip is +518. So the record is locked under every one-vertex row rewrite (all 282 vertices). Test running (~14:00Z): apply one cheap core flip ((220,152), (81,245) or (39,123)), then re-opt row 281 with rowopt_pilot for 600 s (core-rowopt/flip-*.log). Watcher buvbchiwz. lqueue3 STOPPED gracefully (lqueue3/STOP) at 61 claimed seeds to free the M1. **ORPHAN FIX:** t300b b0006/13/20/27/34/41 had been released to the M4 after the M1 reboot, but the M4 runners (one name-order pass) had already passed them, so they would never have run. Now claimed in the M4's claims-k4 (HANDED-TO-M1-20261102.txt) and running on the M1 with CLAIM_DIR=t300b/claims-m1r, PERM_SAT_MULTI=4, 300 s: runner A has 3 jobs, runner B 2 jobs via chain-after-wtabu.sh, reaper reap-t300b-m1r.log. Watcher b5de1gjvq. When done, copy results back to the M4's t300b/. perm_sat_multi is SINGLE-threaded per job, ~0.75–0.95 GB RSS (PERM_SAT_MULTI = clauses per colour, not threads).

**11-02 13:45Z WHY THE CORE IS FROZEN (structural):** flipping ANY core edge of Paley(281) creates exactly **784** K8s that avoid vertex 281 (the mono K6s in the 70-vertex common other-colour neighbourhood; edge-transitivity plus the colour swap z→cz; checked by a direct Python count for both colours). A flip saves only the record K8s containing both 281 and that edge: at most 266 (so the best core flip is +518), average ≈13. After one flip, re-optimising row 281 (SATLike, 600 s, 3 flips tested) gained 0. So any j-edge core change costs ≈784·j; the joint (core vertex + 281) search is priced out and was NOT run. Status: the record is locked against pairs, every one-vertex rewrite, and core changes, and is the h1 optimum by tabu + PT. Going lower needs a non-Paley core; none is known.

**11-02 14:05Z lqueue3 archived** (m1-h1-ils/lqueue3/, 61 seeds): record ×1 (D-010), 24,993 ×2, 25,128 ×1, all known; median 25,516. Census total 217 random runs → 13 deep, all known. **Conclusion recorded in the record doc header: 24,927 looks final for Paley(281)+1.** Compute is now all on the Cayley screen: M4 t300b (49/90 done, 3,129 cert, 0 zeros), M1 orphans with 5 jobs (runner B started b0013 13:45Z). Still waiting on the owner: DB insert / fleet seed of 24,927; delete the 554 MB *.interrupted-20261102 dirs.

**11-02 22:20Z RECORD IN THE DB (the owner: "Add it to the DB and keep chugging"): graph 5578937**, via `POST /api/ramsey/graphs` with lineage_depth 0 (prune keeps it), full edge_data, graph_hash ed1754a2…6dbd6f, clique_count 24927, subgraph_size 8, identified_date 2026-10-30. Read back via API: same sha256, clique_census 24,927. Bit layout check: DB graph 3334326 exported = graph3334326-25439.bits (same sha) and counts 25,439. Lowest in DB now; next 25,439. Fleet NOT seeded (offline walk already = that, and both fleets paused for the screen). **Near-miss probe started 22:30Z:** new bin `src/bin/perm_sat_near.rs` (copy of perm_sat_multi + NEAR_CAP: counts mono K8 of EVERY CEGAR model through each rep, capped, prints lowest total as "near": [total, iter, bits]; NEAR_CAP unset = byte-identical output to perm_sat_multi). Tests scripts/test_perm_sat_near.py 4/4 + test_perm_sat.py 20/20 on it. Run results/cayley-families/near-probe/ (25 t300b fams: all non-288 orders ≤290 + 10 order-288, 300 s, cap 20,000, 3 nice jobs on M4). Question: do late CEGAR models get near the c0 ≲ 850 needed (order 288: total 36·c0, delete 6) to beat 24,927 after deletion+repair? Exhaustive small-m unions gave best c0 = 8,272 (nearcal).
**11-03 04:50Z near-miss + count-tabu NULL (doc section "Near misses from the solver's own unions"):** perm_sat_near probe (25 t300b fams orders 285–290, 300 s, NEAR_CAP 20k) → all null; CEGAR models have c ≈ 49–63k per vertex (bar for beating 24,927 at order 288 after deleting 6: c ≲ 820). New bin `src/bin/orbit_count_tabu.rs` (count-minimising tabu over orbit unions, tests scripts/test_orbit_count_tabu.py 4/4): 6 fams best c 24,224; **calibration: it does NOT find Paley(281) in Z281 m=28 (4 restarts → c 20.6–24.2k) or m=70** ⇒ count landscape has no funnel to needles; count-guided search in symmetric families is blind, only exact methods (enumeration/SAT) find needles. Stopped; compute stays on zero screen. Remaining exact idea (not built): MaxSAT/“≤B mono orbits” lazy-clause search.

**11-04 14:20Z t300b M4 share DONE, 0 zeros:** 84/90 batches, 20,952 fams (m 81–94) at K4 300 s → 5,407 complete (25.8%, all CERTIFIED), 15,545 timeouts, 0 zeros. Missing = the 6 M1 orphan batches (b0006/13/20/27/34/41, 1,500 fams); **M1 OFFLINE since ~11-03 04:00Z** (Tailscale last seen 1d ago), watchers wait-m1-back.sh + wait-m1-orphans.sh still looping. t300c running on M4 (14 jobs from ~10:10Z, +2 from 14:06Z; 55 batches).
**11-05 01:25Z M1 back (was ASLEEP on battery, not rebooted; now on AC, pmset sleep 0):** runners + reaper survived. b0006/13/20 (done before sleep) copied to M4 t300b (md5 verified): 79/42/98 certified, 0 zeros → t300b 87/90 batches, 21,702 fams, 5,626 cert, 0 zeros. b0027, b0034 running on M1, b0041 queued; wait-m1-orphans.sh (b5de1gjvq) still watching.
**11-05 16:05Z t300b COMPLETE: 22,452/22,452 fams, 5,894 certified (26.3%), 16,558 timeouts, 0 zeros** (last M1 batches b0027/34/41 copied back md5-verified; all 90 batches on M4). **t300c:** M4 21/55 batches (5,250 fams, 935 cert, 0 zeros); **M1 now runs t300c b0049–b0054** (1,286 fams; pre-claimed on M4 in t300c/claims + HANDED-TO-M1-20261105.txt; M1 runners run-t300c-m1-a/b.log 3+2 jobs, reaper reap-t300c-m1.log). Watchers: wait-m1-t300c.sh (also alerts if M1 unreachable 2 h), wait-m4-t300c.sh. When M1 finishes: copy t300c/b00{49..54}.{jsonl,jsonl.check,log} back to M4 t300c/.
**11-06 14:50Z M1 t300c share 1 DONE** (b0049–b0054: 130/1,286 certified, 0 zeros, copied back md5-verified). **M1 share 2 = b0046–b0048** (pre-claimed on M4; runners run-t300c-m1-c/d.log, reaper reap-t300c-m1b.log, watcher wait-m1-t300c2.sh). t300c expected done ~11-07 03:00Z on both. Told the owner 11-06: count 24,927 is final for Paley+1; recommended (his call, NOT approved yet) a bounded ~2-day fleet run seeded from graph 5578937 after t300c, plus scoping NEW family classes for the zero screen (more seconds on the residue converts poorly).
**11-07 03:40Z:** M4 t300c share DONE (t300c 52/55: 12,786 fams, 1,982 cert, 0 zeros; b0046–48 on M1). **t300k4 started** (1,809 K=1 300 s timeouts: t300b b0000–02 + t300 residue; 8 batches; M4 b0000–05 12+2 jobs guarded 9 GB; M1 b0006–07 chained after its t300c runner c). **M4 DATA VOLUME 99% FULL: 13 GB free of 926** — not the screen (1.4 GB); measurable ~176 GB (Library 52, Applications 48, MySQL 28, IdeaProjects 21); ~700 GB unaccounted (TCC-protected, e.g. OrbStack group container). Told the owner; watcher wait-m4-t300k4.sh kills t300k4 runners below 5 GB. Don't start big jobs on M4 until resolved.
**11-07 CORRECTION: M4 disk is NOT full.** the owner's Settings shows ~500 GB free; macOS capacity keys: df/plain free 14.4 GB, ForImportantUsage 502 GB, Opportunistic 122 GB ⇒ ~488 GB purgeable (macOS frees on demand). df-based free (~14 GB) is the wrong metric on this Mac; check with a Swift `URL.resourceValues(.volumeAvailableCapacityForImportantUsageKey)` snippet. No MySQL risk; fleet run not blocked by disk.
**11-07 THE OWNER APPROVED ("Yes") a bounded ~2-day FLEET RUN seeded from graph 5578937 (24,927), to start when the M4's t300k4 runners finish.** Script `ramsey/.tmp/fleet-record-run/start.sh` (refuses until both run-t300k4-m4{a,b}.log say finished): POST /campaigns (no PrePersist on Campaign → dates sent explicitly; totalPairs R·B = 19811·19810 = 392,455,910), POST /stages ACTIVE base 5578937 SEQUENTIAL_WITH_SINGLES, waits for QM to seed stage_config, PUT /fleets/m4-max RUNNING. ids → .tmp/fleet-record-run/ids.txt. M1 fleet stays PAUSED (never co-run). At 48 h: report + pause unless still finding sub-24,927 minima.
**11-07 04:51Z t300c COMPLETE: 13,536 fams, 2,044 certified (15.1%), 11,492 timeouts, 0 zeros.** M1 now on t300k4 b0006–07 (run-t300k4-m1.log).

**2026-11-07 11:05Z: M1 t300k4 share DONE** (b0006 34/250, b0007 5/59 certified, 0 zeros; md5-verified copy-back via .m1-copy-t300k4-20261107). **NEW METHOD: symmetric sub-families of the timeouts** — for each timed-out Cayley family, one sub-family per S-conjugacy class of prime-order subgroups of its symmetry group S (on parts); covered parent ⇒ no K8-free colouring of it with a non-trivial symmetry in S. Tools: scripts/sym_subfamilies.py (6 tests, 6/6 mutants caught, deterministic M4=M1), scripts/sym_tally.py (5 tests, 4/4 mutants), results/cayley-families/run-sym-batches.sh (generates per claimed parent batch, deletes sub lines after, md5 in bNNNN.gen). Probe: ~54 subs/parent, m' 50–79, 99/100 certified at 60 s, median 0.5 s. **Run 1 = sym-sub/run1/ (27,460 t300b b0003+ & t300c timeouts, 687 batches of 40, lowest m first); M1 runs b0000–b0119 (pre-claimed on M4) from 11:02Z, 5 jobs, 60 s; watcher .tmp/watchers/wait-m1-symsub.sh; M4 joins after the fleet run; add t300k4 timeouts as more batches.**

**2026-11-07 15:20Z: t300k4 COMPLETE: 1,809 fams, 266 certified (part1 71/590 = 12%, part2 residue 195/1,219 = 16%), 1,543 timeouts, 0 zeros.** Timeouts → sym-sub run1 p0687–p0725 (m 47–82; concat md5 4e88a763…). **FLEET RUN STARTED 15:03:35Z: campaign 17, first stage 5564058, base graph 5578937, m4-max RUNNING, m1 PAUSED; leash 2026-11-09 15:03Z.** Watcher .tmp/watchers/wait-fleet-c17.sh (15-min polls → .tmp/fleet-record-run/progress.log; exits on NEW RECORD <24,927 / STALL / LEASH). At leash: report best (compare in stages), pause m4-max unless still finding sub-24,927 minima, then start run-sym-batches.sh on M4 for run1 b0120+ with reaper + watcher. M1 sym-sub at 15:10Z: b0000–b0009 done, 259 parents covered / 181 partial, 0 zeros; sustained ~3,700 subs/h (NOT 7,800 — first-minute rate was optimistic), ~36 subs/parent ⇒ run1 ≈ 1.0M subs; M1 share ≈ 2–2.5 days.

**2026-11-09 15:25Z: FLEET RUN FROM RECORD = NULL.** Campaign 17, 1,483,857 stages in 48 h, nothing below 24,927; lowest non-record bases were 24,988 (record with row edge {25,281} flipped, then 14 neutral row swaps), nothing below 25,190 after the first 10k stages; floor per 150k-stage block rose 25,282→25,363; ILS kicks to ~2.8M all fell back to 25,3xx. Record has a NEUTRAL edge {0,281}; its hash was not in processed_graph_hashes (inserted directly). m4-max PAUSED (still mapped to c17, stage left ACTIVE). Written up in docs/2026-10-30-symmetric-row-record.md. **Sym-sub M1 share 1 DONE: 2,900/4,800 parents covered, 0 zeros, 227,816 subs (224,470 cert, 3,346 timeouts), ~47.5 subs/parent ⇒ run1 ≈ 1.4M subs; md5 + full regen verified.** NOW: M1 runs b0627–b0725 (watcher wait-m1-symsub2.sh, ~43 h); M4 runs b0120–b0626 as two 7-job runners (run-symsub-m4a/b.log, watcher wait-m4-symsub.sh, stops <5 GB free).


## Former MEMORY.md index entry (moved here 2026-11-27, verbatim)

- [Frozen Paley Core — RESOLVED 2026-10-11](frozen-paley-core.md) — **READ FIRST. 2026-11-02: record 24,927 looks FINAL for Paley(281)+1 (h1 optimum by tabu+PT, every 1-vertex rewrite locked, any core flip = +784 core-only K8s); compute all on Cayley screen.** **2026-10-11: QR is the UNIQUE completion of Paley(281)−0 (1,182 cubes UNSAT, 260 core-h, uncertified) ⇒ Paley(281) has NO one-vertex extension, and NO K8-free K282 colouring contains Paley(281)−v ⇒ frozen-Paley-core fleet descent can never reach 0.** Older notes: Core frozen at Paley(281), base rigid, row search only. Aug 8 'misses by 36' was WRONG: vertex nbhd gives K7-free 140 (verified), need 141 → Paley+1 extension is OPEN (exact 281-var SAT). **Cube-and-conquer resolved P137 (no extension, 10.3 core-days, uncertified) on 2026-10-05.** **2026-10-08: NO SYMMETRIC Paley(281)+1 extension (all h, DRAT-checked).** **2026-10-10: "Paley(281)−v + 2 vertices" symmetric families ALL UNSAT, incl. swap h=1 via lex-leader SB + 1,182 cubes (467 core-h, M4+M1, uncertified).** Record **24,927** (2026-10-30; **IN DB 2026-11-02 as graph 5578937**, snapshot row, the owner approved; **FLEET RUN 11-07→11-09 (campaign 17, 1.48M stages) NULL, m4-max PAUSED**; proven optimal for order-14 rows, PAIR-LOCKED, offline fleet walk + ILS NULL (record = bottom of wide funnel; 2nd-best row 25,119), h=2 well sampled + memetic NULL 10-31 (next basin 25,409); h=1 ILS: h=2 seeds dead end, **h=5 region → 24,993 (best non-record, h1-24993.row, 66 above record; region floor); deep funnels reached from symmetric starts in 40 restarts; CORRECTED 10-31 18:50Z: 400-restart ILS from a fully random row also reached 24,993 (symmetric = shortcut, not required); 11-01: a random row reached the RECORD itself; 80 long runs → only the 3 known funnels; deep-ils.sh (2,000-restart improvement-only from record/24,993) running on M4; 3rd funnel 25,113 from h7; large family-seed run on M1+M4 from 13:05Z: M4 half null (t14 109/201 → record), new h5-region elite 25,008; all small-family rows (310 classes) queued on M4 15:40Z**; wtabu_flat = wtabu ×10–12 identical output; M1 run-h1f.sh + M4 sweep7.sh RUNNING: Paley(281)+row invariant under order-7 multiplier subgroup, scripts/symmetric_row_min.py, results/symmetric-row-min/; 3 counters agree) — previous fleet record 25,439 (graph 3334326, Sep 7) **2026-10-15: Cayley orbit sweep 1,171 groups (cyclic H, m≤26) → only Paley(281); non-cyclic ext stage 1 (m≤22) 0 zeros; m=23/24/25 0 zeros; m=26 DONE 10-26 (0 zeros, 0 near misses c≤8 at NEAR_T=56) ⇒ non-cyclic ext m≤26 COMPLETE; offline-claims fix (OFFLINE_CLAIM_DIR) after M1 outage 10-22; 10-26 near-miss calibration: best cyclic c≈8,300 (useless); perm_orbits block-family screen wave 1 m≤34 DONE 10-26 (4,125 families, 3.8e11 unions, 0 zeros); wave 2 (443 fams, fixed pts/non-cyclic/swap) running M4+M1; perm_sat CEGAR+CaDiCaL (any k-set = valid clause ⇒ LRAT/DRAT certs): ALL 4,568 m≤34 families CERTIFIED 0 zeros; m>34 set A 1,881/2,342 certified (hard tail BEYOND method, 8 levers null 10-27); WAVE 3 mixed Z_N: m≤100 27,979/28,221 certified, 101-150 16,319/20,440 (both machines, M1 tiny re-check 678/678), 151-200 8,875/15,616 DONE, 0 zeros; prime-power fields q≤512 87/107 certified 0 zeros; CAYLEY 27≤m≤100 (210,872 fams, orders 281-300) 10 s pass DONE 10-28 (156,428 cert, 54,444 timeouts, only Paley, 206 core-h), 60 s pass 1 m≤80 DONE 5,936/8,622 (69%), pass 2 m 81-94 DONE 8,326/30,778 (27%); t300 DONE 1,551/2,770 (56%, survivors ∝ t^-0.5), t60c DONE 1,234/14,770 (8.4%), t300b (22,452 at 300 s) COMPLETE 11-05 (22,452: 5,894 cert, 0 zeros; M1 slept on battery 11-03→11-05, now on AC), t300c COMPLETE 11-07 (13,536: 2,044 cert, 0 zeros); t300k4 COMPLETE 11-07 (1,809: 266 cert, 0 zeros); SYM SUB-FAMILIES of timeouts (run1, 29,003 parents, 726 batches): M1 share 1 DONE 11-09 (2,900/4,800 covered, 0 zeros); M1 b0627–b0725 + M4 b0120–b0626 RUNNING from 11-09 15:09Z; M4 disk df shows 14 GB free but ~488 GB is PURGEABLE (Settings: 502 GB) — not a problem, **SWITCHED to perm_sat_multi K=4 19:35Z**; t300c (13,536 m≥95 timeouts, K4 300 s) QUEUED behind t300b on M4 (A/B 2: 11/30 vs 6/30 complete at 300 s, certs CERTIFIED; hand-over-claims.sh); NULLS iso-dup + relabel restarts (tail = instance hardness); A/B 3 K4/8/16 on M1; planner rates POOLED; records since 1989 = near-miss+delete+repair**
