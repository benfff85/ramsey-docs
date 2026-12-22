# Timeline, 2026

**Sources:** the raw memory snapshot, the dated docs in `../`, `fleet-era/` in ramsey-docs (moved there from ramsey-mw on 2026-12-04), and
`results/repair/HISTORY-2026-11.md`. Times are UTC. Entries from before June are coarser, because the app-era notes
are summaries.

## Spring: the fleet era begins

- **Before April:** the app is built: a Java middleware with MySQL and a Redis queue, Rust Bron–Kerbosch workers, and
  a UI. Campaign 1 searches 288-vertex colourings.
- **Apr 2:** simulated annealing retired: 45K+ iterations, 0 improvements.
- **Apr 4:** SAT analysed. Direct encoding is infeasible (~10^14 clauses); windowed MaxSAT is proposed.
- **Apr 19:** campaign 2, at 282 vertices from a Paley(281)+1 seed, starts at 817,828 K8.
- **May 3:** VDS retired (51,994 attempts, 0 improvements).
- **May 6:** tabu retired (48.5 h, 0 improvements).
- **May 25:** the campaign stops at the balanced 2-flip wall, 775,842.

## June: structure beats search; Paley is the frontier

- **Jun 10:** a census of all single flips shows the wall was partly a move-shape artefact.
- **Jun 12:**
  - single flips ship to the fleet;
  - the ordering backtest is null;
  - the row-optimisation pilot is validated.
- **Jun 13:** graph 8348 is row-locked (0/282) and joint-locked (0/214 pairs).
- **Jun 14:** **the Paley(281)+1 construction gives 27,401**, 28× better. It is reseeded as campaign 10.
- **Jun 16:** campaign 10 reaches 25,840.
- **Jun 25:**
  - the literature confirms Paley(281) as the 50-year frontier;
  - the owner's directive: never wind down; build tooling for decades;
  - the windowed complete MaxSAT pilot starts.
- **Jun 27–28:**
  - windowed MaxSAT runs ~1.1M exact windows with 0 escapes;
  - cyclotomic, Seidel-switching and circulant long shots are closed.

## July–August: basins, ILS, a faster fleet

- **Jul 2–13:** the multi-seed basin program. Six Paley+1 seeds floor at 25.8–26.7K, so the floor belongs to the
  construction.
- **Jul 15–28:** fleet kernels:
  - Bron–Kerbosch optimisations (1.40×);
  - the hoisted pair evaluation (stage cadence 186 s → 23 s).
- **Jul 20:** an ILS kick breaks 25,840 and reaches **25,835**.
- **Aug:** campaign 3 benchmark. More throughput work: a GPU hybrid and event-driven stage turnover.

## September–October: exact methods; Paley+1 closed

- **Aug 30 – Oct 3:** the Codex offline SAT period, all null. The fleet reaches 25,565 (Sep 2) and **25,439** (Sep 7),
  then is paused on Sep 9.
- **Oct 3:** the row selector and GPU are recovered (fleet 644 → 1,342M units/s); the M1 is paused.
- **Oct 7–8:**
  - graph delta-lineage storage;
  - Dragonfly v2;
  - the fleet is shown to be turnover-bound.
- **Oct 10–11:** **QR is the unique completion of Paley(281) − v.** Paley+1 can never reach 0.
- **Oct 13:** Cayley lazy-SAT screen (all groups of order 282–300).
- **Oct 19:** literature scan: near-miss-then-repair is how records happen.
- **Oct 26 onward:** the prescribed-automorphism screen (bicirculants and more).
- **Oct 27:** the 283–512 field screen completed 48 of 54 inputs without a zero and timed out on six at 600 s.
  The wider 513–1024 batch started separately. The [14 December audit](../results-readmes/results/inventory-audit-20261214/README.md)
  verified six completed proofs among its 218 inputs.

## November: the hunt and the c204 ladder

- **Nov 2:** best K282 **24,927** (graph 5578937) approved into the DB.
- **Nov 11:** the sub-family screen's first zeros are Paley(281) itself. The new solver perm_sat_up is ~10× faster.
- **Mid-Nov:** plan v2. The ladder from Mathon's c204 (K8-free, 0 K7): exact repair rungs from ~K221.
- **Nov 22:** K242.
- **Nov 25:** K243 (a del64 row rebuild by SAT, 11,455 s).
- **Nov 26:** repair engine 1.55–2.1× faster; WalkSAT and Kissat finishers.
- **Nov 28:** web scan by four research agents (`results/research-2026-11-28/`).
- **Nov 29:**
  - K244 (risk hops);
  - two K245s and **K246** by the Mathon ∞ lift (22:39Z);
  - plan v3.
- **Nov 30:**
  - A3 symmetric extras (K221, K234 orbit ladder);
  - doubled circulants and Cayley+∞ families, all closed;
  - **the dead-basin discovery and `--guard`;**
  - the capacity analysis (the construction saturates near 246);
  - Mathon doubles at 137/149: null.

## December

- **Dec 1:**
  - doubled local search fails calibration;
  - `--avoid` fixes the copy-start gap;
  - guarded ladders run on both machines;
  - the M1 is paused 02:49–04:49Z at the owner's request.
- **Dec 2–3:** guarded ladders bring the viable rung-245 frontier **104 → 10** (M1 I1-22). The M4 gets two more
  slots.
- **Dec 4:**
  - repair.rs speedups (1.09–1.22×, verified byte-identical, mutation-tested);
  - breakout weights built (A/B running);
  - the six open field families re-run on perm_sat_up (4 h each);
  - **the 9-state lifted to a K247 at 44, then polished 44 → 25 → 22** (viable);
  - this journal started;
  - **published** as https://github.com/benfff85/ramsey-docs (CC BY 4.0, scrubbed);
  - all app-repo docs moved there (ramsey-mw PR #233 removed them);
  - field family f343_e171 complete, no zero.
- **Dec 5:**
  - K247 lift chain 22 → **14** (24 rounds; stuck at 14 for the last 11);
  - field families: the six October names turn out to be **three distinct partitions**. GF(7³) is certified empty.
    GF(17²) and GF(19²) time out again at 4 h, and all 5 of their symmetric sub-families are certified empty.
    A 72 h run and then a cube split were tried and stopped (cube cases ran past 1,800 s), so both stay OPEN;
  - the external 4 TB NVMe is attached. Proof certificates and the checker's temporary CNF/LRAT files (the real
    ~970 GB/day writer) moved onto it, and internal SSD writes fell to 68 GB/day;
  - g288big at 6 lanes: 3,760 of 4,081 batches by 22Z, 745,095 families certified, 0 zeros;
  - two quick nulls (`results/quick-checks/`): Cayley sum graphs carry 0.74M–3.4M mono K8 at 281–293 vertices,
    and mono-K7 counts do not predict ladder capacity (n246 has 7.1M, more than Paley(281));
  - **plan v4** (`docs/2026-12-05-plan-v4.md`): exact SAT on doubled (two-graph) families through the descendant
    criterion (`03-insights.md` §8), and an exact circulant map near 282.
  - first plan-v4 step (N1b): a descendant checker (`results/twograph/`) validated exactly against clique_census
    (7 of 7, up to 282 vertices; its mutation fails) shows the 2^24-member Kronecker sub-family of d141 is empty,
    with every double above 3.5M mono K8.
- **Dec 6:**
  - The owner put the M2 on hold; the plan runs on the M4 and M1 only.
  - **Plan v4 N1 ruling: no descendant solver.** A descendant check forbids the same assignments as the D-level
    encoding. The real gap was that **no exact screen had ever used its symmetries**.
  - **`PERM_UP_LEX` (lex-leader symmetry breaking) added to perm_sat_up**, test-first: brute-force orbit oracle,
    3 mutations caught, 13/13 tests pass.
  - **The certificate checker now handles ties and lex**, with a Python re-implementation tested exhaustively, and
    corrupted certificates are rejected.
  - **First results:**
    - Z101 + ∞ at k = 7 in 7.1 s (was 187 s), CERTIFIED;
    - **C70 × C2 + ∞ and C14 × D10 + ∞ at k = 8 (282 vertices) closed, 0 zeros, in 62 s and 640 s.** Both had
      timed out at 2 h.
  - **Gate 1's calibration passed:** with lex, perm_sat_up **found Mathon's 220** (Z109 + ∞, S = QR(109)), which
    the plain search had missed in 2 h. Four counters confirm the decoded colouring.
  - **D10 × D14 + ∞ closed** (4,520 s). **10 of the 11 groups of order 140 + ∞ are now closed;** group 5 is running.
  - **Lex is not uniformly faster:** Z140 + ∞, which the plain search closed in 4,182 s, ran past 4 h with lex. Two
    things are being checked: whether that is luck or the encoding (an A/B in `results/repair/gspace/dcirc/lexab/`),
    and d141 with both settings.
  - **N3 started a week early** (`dsemi.py`: R orbits of Z_N, plus ∞). The known answers c204 and Mathon's 220 lie
    inside its two-orbit families, and lex finds a K7-free zero of Z51 × 2 in 77 s.
    - **Z70 × 2 + ∞ (282) closed in 68 s and is CERTIFIED.** That is a new symmetry type (cycle type 70²·1).
    - Running: Z47 × 3 (282) and a queue of seven more semiregular types at 282–286.
  - **Certificates (12:57Z):** lex reruns certified groups 1, 2, 3, 6, 8 and 10 of order 140 + ∞ in 31–1,350 s (the
    plain closures had taken 834–7,071 s). With 9 and 11, that made 8 of the 10 closed groups certified. **By 13:54Z
    all 10 were:** group 7's rerun closed again (5,941 s), and C140 + ∞ (d140i) closed again without lex (6,272 s,
    0 zeros), with both certificates checked. Lex had timed out on d140i at 4 h: on this small cyclic group (48
    elements) lex is about 3× slower than plain.
  - **`dbicay.py`: any group on R orbits, plus ∞** (test-first, 10 of 10 mutations caught). Its first families are the
    three non-abelian groups of order 70 on two orbits + ∞ (282) and D142 at 284 and 286, queued at 13:07Z.
  - **Lex is decisive for finding zeros (15:03Z).** On z281_h4_0 (70 parts) lex recovered exactly Paley(281) in
    190 s, and plain found nothing in 3,600 s. Pass 4 (orders 282–300, 165 families of 6–80 parts) ended at 15:04Z:
    151 closed and all CERTIFIED, 0 zeros, 14 timeouts at 600 s.
    - Those 14 rerun with lex (`mult/lex4/`, 1 h cap).
    - Pass 5, the 22 families of 82–113 parts at 282–300 with lex and a 2 h cap, includes z282_h4_p95 (the Klein-four
      multiplier circulants at exactly 282).
    - The first certified lex closure without ties came from the self-test (z287_h10_2).
  - **Z71 × 2 (284) CERTIFIED (15:2xZ):** no two-graph on 142 points with an automorphism of cycle type 71² has a
    K8-free double.
  - **The d109i timing arms (15:29Z):** neither found Mathon's zero in 4 h with lex (36.8M and 50.4M checks on the
    loaded M4). On doubled families a zero can cost lex hours.
  - Plain runs of d141i and Z142 (both 284, 24 h) started on the freed cores.
  - **The Cayley lex rerun's first batch (16:25Z):** 49 of 100 old 300 s timeouts closed and CERTIFIED; the control
    gave exactly Paley(281). The big queues then got a 30 s first pass, and `results/long282/` started (2 h lex runs
    of open families at 282–286, duplicates of circulant passes removed).
  - **lex4 done (18:10Z): 7 of 14 CERTIFIED, 0 zeros.** Every |H| = 6 or 8 family closed (up to 77 parts); every
    |H| = 4 family (72–80 parts) stayed open at 1 h. Those 7 got 6 h lex runs (`mult/lex4b/`, 18:13Z), and
    semi143 plain (286, 24 h) took the third freed core.
  - **Two 71-part families at exactly 282 closed in long282:** c282_1_135_m71 in 1,709 s (CERTIFIED) and
    c282_3_96_m71 in 1,700 s.
  - bi-D70x2i (282) ended open at its 4 h cap, 0 zeros.
  - **d141 lex timed out at 12 h (19:23Z)**, 0 zeros, 41.6M checks. Its plain hedge runs to 12-07 11:26Z. Z142 + ∞
    (286) plain took the core, so every cyclic one-orbit doubled family at 282–286 is closed (d140i) or has a 24 h
    plain run going (d141, d141i, Z142, Z143, Z142 + ∞).
  - **g288big finished (19:30Z): 816,067 sub-families, 802,581 CERTIFIED, 13,486 timeouts, 0 zeros.** The timeouts
    (136 batches) joined the lex queue; lex lanes had already taken g288big's slots from 18:48Z.
  - **rerun900-lex finished (23:01Z): 1,249 coset families at 282–300, 288 CERTIFIED, 961 timeouts at 120 s,
    0 zeros.** Its 60 timeouts at 282–286 became 36 new long282 families (the rest were duplicates). They run on 3
    more lanes from 23:18Z.
  - long282 so far: 4 of the first 6 closed and CERTIFIED (c282_1_135_m71, c282_3_96_m71, c284_4_3_m71,
    c286_3_13_m82); c285_1_3_m79 and c286_1_3_m83 were open at 2 h.
  - The M1 is fully used by its 8 ladder slots (no new record since K246 on 11-29). It was left alone, but it now
    holds the M4's lex binary and checker (`~/ramsey-sat/lexkit/`, controls passed: a certified closure and Paley(281)
    from the lex z281 family), ready to take long282 families.
  - **The M1 joined the 282–286 runs (23:36Z, the owner's go-ahead):** 3 lanes on the 15 largest long282 families (94–95
    parts) beside 5 of its 8 ladder slots. It runs the M4's binary and checker, and the M4 mirrors its results to
    `results/long282/m1/`.
  - **Three 12 h Track N runs ended open (23:37–23:39Z, 0 zeros):** cay140-5 plain (282), d141i lex (284) and
    semi47x3 lex (282). The semi queue closed and certified **semi71x2i (286)** in 339 s; semi35x4i, semi47x3i and
    bi-C5xD14x2i were open at 4 h. The freed cores went to two more long282 lanes (`run3.sh`).
  - long282 runs 9 lanes in all (6 on the M4, 3 on the M1). The first 59-part families of the second fill closed in
    about 200 s each, CERTIFIED.
- **Dec 7:**
  - **run2 ended (02:42Z):** 12 of 13 CERTIFIED. g285_s4_16_1_m59 was open at 2 h, though three 59-part families of
    the same shape closed in about 200 s.
  - **The M4 was 2.2× oversubscribed** (35 solver jobs on 16 cores, 0.45 of a core each), and nice levels barely
    change shares on macOS (46% at nice 5, 43% at nice 15). So the lex lane cut planned for 12-08 came forward: the
    cap went 9 → 5, and g288big's 7 lanes drain to 2 by pre-claiming.
  - **The 8 h tier (A2) started 03:00Z** (`results/long282/t8h/`), with z282_h4_p95 first in its second list.
  - **Isomorphic copies (03:05Z).** Identical solver counts in two "different" families led to
    `scripts/fam_iso.py` (a label-free invariant, then an explicit vertex map checked on every edge). The 48 long282
    families are only 14 new classes; 34 are copies of a circulant family or of each other. The copies were stopped
    or skipped on both machines, and `long282/add2.py` now keeps them out.
  - **Labelling alone moves solve times by up to 3.2×** (193–626 s for one class). So the solver A/B has to average
    over relabelled copies.
  - **Track N:** bi-D142 and bi-D142i CERTIFIED; the three order-70 two-orbit families at 282 are open at 4 h.
  - **dedupe-288 (03:50Z):** all ~42,000 g288big and Cayley lex-rerun families are being classed, so the 288 backlog
    can be rebatched to one family per class. Two sample batches held 19% copies.
  - **X1 (04:23Z):** the SL(2,q) homogeneous spaces at 288, 320, 336 and 360 are closed and CERTIFIED with 0 zeros, in
    under 0.01 s each (8–18 parts, `results/sl2/`).
  - **The M1's fleet was stopped (04:12Z, the owner's call)** to free memory for exact lanes, which now number 4–5 there.
  - **Track S started (04:18Z):** a paired A/B over relabelled copies (`results/solver-ab/`).
  - **The outreach and the literature (05:06Z, the owner):**
    - The Kuznetsov email is recorded as a possible future action, not sent (`docs/2026-12-07-outreach-options.md`).
    - A December deep-research report was checked against the docs (`docs/2026-12-07-literature-update.md`): the
      1518 attribution, new 2026 items, a proof that no regular two-graph exists on 141–143 points, and distance
      colourings as a lead.
  - **The note is public (the owner's call):** `docs/2026-12-07-note-r88-draft.md`, a living draft linked from the public
    README. `data/` gains the 217 and 218 circulants and the K247 14-state.
  - **Kejriwal's paper (arXiv 2612.04412) read in full:** it confirms our field and circulant results independently, and
    its Paley(281) extension attempt (34,600 conflicts) is the heuristic version of our exact non-extension result.
  - **Kejriwal's 346 undecided graphs at 282+ (05:26Z):** each holds an explicit monochromatic K8, checked with our own
    code. None can give R(8,8) ≥ 283 (`results/kejriwal-undecided/`).
  - **The 8 h tier's first closures:** g285_s4_16_1_m59 CERTIFIED (M1), and g282_s6_18_1_m94 (282 vertices, 94 parts)
    closed with its certificate check running. lex4b's z290_h4_1 CERTIFIED (161 of 187 multiplier circulants).
  - **Wave 3 at 282–286, first pass done:** 640 CERTIFIED, 2,034 open, 0 zeros.
  - **The 288 dedupe was stopped** after 6.6 h with no result: phase 2 blew up on big groups of families it could not
    decide.
- **2026-12-07, afternoon and evening (M4 + M1):**
  - **A3 cube trees built, test-first** (`scripts/cube_tree.py`, 17 tests, mutants caught). It does adaptive or fixed
    splits, ties, plain mode, and a partition check tested against brute force.
  - **Cubes calibrated at 282:** on c282_1_135_m71, a 6-part split cost 0.37× the CPU of the whole run, certification
    included. Every arm was CERTIFIED.
  - **Cube trees started:** d141 (plain) and semi47x3 (lex) on the M4, semi35x4i (lex) on the M1, from 18:15Z.
  - **X2 closed by a theorem:** no twisted doubled families exist at 282–286. Brute force over every two-graph on
    ≤ 8 points confirms it and its converse.
  - **Track N ended open with 0 zeros:** the 24 h plain runs (d141i, semi142, semi143), the semi queue's 4 h lex runs
    and the three five-orbit hunts (2 h each).
  - **g282_s6_18_1_m94 CERTIFIED** (M1). Gate 3 recounted: 2 of 13 8 h runs closed (15%). The A2 depth ladder stops
    at the running 24 h runs, and cubes take over.
- **2026-12-07 22:34–23:18Z: the first cube-tree closures. Plan v5's Gate 5 answered yes.**
  - semi142 (Z142 doubled, 284), semi142i (Z142 + ∞, 286) and **d141 (Z141 doubled, 282)** are CERTIFIED BY CUBE
    TREE: 16,384 lex cubes each, every leaf LRAT-certified, the leaves partitioning the colourings.
  - Solving cost 0.35, 0.47 and 9.74 CPU-h, after 28–38 h of whole runs had left them open.
  - The 24 h whole runs were stopped (all open, 0 zeros). The 553 open wave-3 282 families are in triage.
- **2026-12-08 00:38–05:18Z: three more doubled families closed by cube trees, and the wave-3 282 families started.**
  - d141i (284, 3.5 CPU-h), cay140-5 (282, 2.8; all 11 groups of order 140 + ∞ are now closed) and semi143 (286,
    8.1) were CERTIFIED BY TREE. Every one-orbit cyclic doubled family at 282–286 is closed.
  - Triage priced 387 of the 553 open wave-3 282 families. Depth-10 trees closed the first two cheap ones.
  - z282_h4_p95 (about 446 CPU-h) runs on 18 lanes, and c282_1_5_m94 (about 95) on the M1.
  - `results/ledger/cube-tree-closures.tsv` lists the 8 cube-tree closures.
- **2026-12-08 05:23–08:31Z: wave-3 closures, and Track S ends with Gate 2 = keep the base settings.**
  - Depth-10 trees CERTIFIED 5 more wave-3 282 families (7 in all, 13 cube-tree closures). One of them,
    y720_180-80-20_f2_a91, cost 5.7 CPU-h against a 0.6 CPU-h triage price: the hard-corner lesson.
  - Track S (66 pairs, about 11 CPU-h):
    - len16 ran at 0.85× the base's CPU (CI to 1.00) and lost 1 pair;
    - unsat ran at 1.12× and lost 9, including the Paley(281) control.
    No setting is adopted, and the combined arm was cancelled unrun. Relabelling a family moves a run's CPU by up to
    6.4×.
  - z282_h4_p95 is past its red-leading corner: 1,060 cases in 62.8 CPU-h, and the sample's estimate of about
    350–450 CPU-h stands.
- **2026-12-08 08:4x–09:1xZ: closures by restriction (602 at 283–300, 0 CPU) and base families for wave 3.**
  - Deleting fixed points restricts a family onto its fewer-fixed-point sibling, and K8-freeness survives. Checked
    from the family lines, this closes 84 open wave-3 families at 283–284 (87 counting other sources) and 515 at
    287–300.
  - The 1,906 open wave-3 families at 282–286 lie on 135 (N, sizes) groups. Each group's pure Z_N family, never
    generated before, contains all of them. The 72 bases at 282 were built, checked and are being priced: at 30 s
    the top 4 are open in all 10 cases, and the two y240 bases in 5 of 10. The top base is being reopened at 1,800 s.
  - Track S's combined arm and ytreesr.py's member tree were stopped in favour of this.
- **2026-12-08 09:1x–19Z: the member-tree engine gets 3–20× cheaper, and wave 3 moves.**
  - **Re-split cap:** 120 s instead of 3,600 s. A91 cost 0.29 against 5.69 CPU-h, still certified. Leaf-check chunks
    were sized to the lanes (certification 38 → 4 min).
  - **Base Z_N families tested and dropped:** they fragment at every cap and with every symmetry set.
  - **The lower-bound members are genuinely hard.** a85 projected to about 80 CPU-h at cap 120.
  - **Relative-translation lex symmetries** (a85: 48 → 1,344) and cap 30: 3× on hard cases. Production from 14:19Z
    (`ytrees3.py` on `famx/`).
  - **OPEN trees.** Two trees ended OPEN at the depth limit (about 10 CPU-s per attempt under load). The reopener
    (cap 900, depth 40) closed them. A watcher once missed an exit-2 line, so the tally now lists NEEDS ATTENTION.
  - **By 19Z:** 36 cube-tree closures (30 in wave 3) and 635 by restriction. Wave 3 at 282–286 has 824 of 2,674
    closed. No zeros.
- **2026-12-09 00–19Z: budgeted member trees, and the M1's certification bottleneck.**
  - **Round-robin leaf-check chunks:** contiguous chunks had left a reopened tree's expensive leaves in one final
    chunk, about 2 h alone.
  - **A/Bs:** split 3 against split 2 was a wash; a longer cap saved about 20% at depth 16 on y210 but lost 2× on a85.
  - **`ytrees5.py`:** a 12 CPU-h budget per family. 7 costly families are deferred with state saved (about 83 CPU-h).
  - **M1:** c282_1_5_m94 solved all 16,384 cases (142 CPU-h). Its in-run check (5 jobs) projected to 45 h, so it was
    restarted standalone on 8 jobs (about 16 h). g282 is chained behind it.
  - **By 19Z:** 64 cube-tree closures (58 in wave 3) and 676 by restriction. Wave 3 at 282–286 has 893 of 2,674
    closed. z282_h4_p95 is 56% done. No zeros.
- **2026-12-10 00:4xZ: a cost breakdown of the member trees** (insight §20). Capped attempts take 53% of solve CPU,
  and certification takes 21% of runner time. A lower cap, preload, a faster rebuild and proofs during the solve are
  each worth at most about 5% (proofs: 1.27× here, more on expensive trees; corrected 04Z: they would not cost the checker's independence). The engine is near a local
  optimum.
- **2026-12-10: c282_1_5_m94 closed, and the zero search covers default's blind spot.**
  - **c282_1_5_m94** (282, 94 parts) CERTIFIED BY CUBE TREE at 11:33Z: 16,384 leaves, 142 CPU-h of solving and about
    as much to certify.
  - **The plan review** (insights §20–21):
    - Track B un-stalled (5 of 5 lanes, a restriction-pruned 287–300 pass);
    - the M1 gets a wave-3 runner after g282;
    - `reopener2` (a `sat` reopen before giving up);
    - the `sat` zero sweeps: 0 zeros in all 1,756 open 282–286 families and six hard 282 families. The 287–300 sweep
      refutes about 6% of its families, all certified, and restriction extends them.
- **2026-12-10, end of day.**
  - **Closures:** cube trees 87 (+18, among them c282_1_5_m94). Restriction passed 1,000.
  - **The `sat` zero sweeps** covered 19,461 open families with 0 zeros and 518 certified refutations.
  - **Track B** is close to its first passes.
  - **The M1** runs g282, with a wave-3 runner queued behind it.
- **2026-12-11, early.**
  - **z282 (282 vertices, Z282, 16,384 cubes) solved at 03:14Z:** 348 CPU-h, no zero.
    - The 5% sample certification is running. Full certification comes later, so it is "solved", not "certified",
      until then.
    - A briefly published "about a day more" estimate was wrong. The remaining cubes were trivial, and queue means
      mislead.
  - **Vast.ai** is now a tested option:
    - the skill is rewritten and a safety net is installed, for $0.0043;
    - the measured lessons are bidding at `min_bid` or above, counting real cores not vCPUs, building for linux/amd64
      at `x86-64-v2`, and the 255-vCPU VM cap;
    - it is not used for the search.
- **2026-12-11, morning: the Vast trial.**
  - About $1 of rented CPU, driven over SSH, **closed four trees the M4 had parked at its budget**. All four are 5%
    sample-certified at home.
  - **Per-lane speed is what matters:** a Zen 5 box runs about 1x the M4 per lane, while a dual Zen 2 EPYC ran 6.15x
    slower, though Cinebench rated them equal.
  - **The M4's wall-clock 30 s cap gives oversubscribed cubes only about 12 s of CPU,** so the parked trees over-split.
    A CPU-time cap is proposed.
- **2026-12-11, 10:35Z: the Vast trial ended at $1.00, with seven parked trees closed.**
  - All seven are 5% sample-certified at home, most for about $0.10–0.15 each on a $0.095/h Ryzen 9900X.
  - The kit is in `results/vast-trial-20261211/`.
- **2026-12-11, afternoon: Vast value is now measured before money is committed.**
  - **Cinebench mispredicts this solver.** Per thread, the 9995WX is 1.04 M4 lanes, the 9900X 0.85, and the dual
    7B12 0.16. The two Zen 5 boxes differ 2x per Cinebench point.
  - **`sat_probe.py`** (kit `bundle-scripts/`) runs every lane for 3 min on 16 reference cubes of a closed tree:
    - it reports M4 lanes per box lane and $ per M4-lane-hour;
    - `bad` must be 0;
    - mutation-tested: an older solver build gave same_clauses 0.0 and bad 2.
  - **`vast-manager.py --sat`** ranks offers by $ per M4-equivalent lane-hour, using the measured factor of the model,
    else of its class.
  - **Upload:**
    - rsync -z already compresses about 3.5x;
    - split cubes' certificates (29% of the bytes, never read by the home check) now stay on the box;
    - zstd would save about 2% of a bill, so it is not built.
  - **Correction:** the first egress figure, 0.12 GB/h per 1k Cinebench points, counted raw bytes. The billed figure
    is 0.045.
- **2026-12-11, 12:52Z: a tree solved on rented CPUs is fully certified at home** (`y336_168-112_f2_a43`, 7,855
  leaves).
  - The full check took 72 min on 6 jobs.
  - Measured value of the trial: $1 bought about 111 M4-core-hours (each box's logged CPU over its measured speed per
    lane). That is ~7 h of the whole M4, or ~14 h at the share the trees get on the shared M4.
- **2026-12-11, 13:09–13:19Z: two paid probes ($0.038).**
  - A dual EPYC 9654 (Zen 4) runs 0.49 M4 lanes per thread at full SMT load. A slice of it read 0.81 unpinned, because
    on a slice the SMT siblings sit idle.
  - A dual Xeon E5-2686 v4 runs only 0.07.
  - Both boxes' solves were all correct.
  - The ranking now prices Zen 4 server hosts, and old Xeons drop out.
- **2026-12-11, 17:02Z:** the Vast tooling (CPU table, total-cost ranking, `--sat`, slice filter) is merged into
  ramsey-mw. A listed minimum bid can be unwinnable: a Xeon Gold 6542Y offer parked our bids, so it was not measured.

- **2026-12-11, evening: run 2 on Vast, and what it taught.**
  - **Box 1:** a 9900X in Virginia closed 4 parked trees for ~$0.25 (~$0.06 each) and sent one OPEN tree to the
    reopener. Its host vanished at 21:41Z, and its 3 in-flight trees were recovered from the last pull.
  - **Box 2:** a whole dual 9654 failed its gate.
  - **Box 3:** a 9900X in Washington resumed the remaining 9 trees until 01:11Z at the latest.
  - **Bugs fixed:** a status line that always said exit 0, pull matching that broke across midnight, a guard that
    killed boxes while they loaded, and remote starts that blocked.
  - **Lane sweep ($0.167):** dual-socket hosts peak near 96 lanes.
  - **AWS spot Graviton** looks 2–4x dearer per unit of work.
  - **Market:** availability fell 45% from Friday morning to evening while prices held. Every `vast-manager.py` run now
    saves a market snapshot to the external NVMe.
  - **Certification:** six of the trial's seven trees are fully certified.
- **2026-12-12, 00:16–00:23Z: why big dual-socket hosts collapse ($0.037).**
  - Not the kernel (3–7% of solve CPU) and not the filesystem (certificates in RAM made no difference).
  - The dual 7B12 has memory on only a few of its 8 NUMA nodes, so starved memory is the likely cause.
  - Vast containers cannot bind memory.
  - **Also:** PR #235 (market snapshots) merged, and run 2's fifth closure (y480_160-120_f2_a31) came in at 00:20Z.
- **2026-12-12, 00:37–00:48Z.**
  - **The dual-socket cliff is memory population** ($0.462). A dual 9654 with 503 GB scaled to ~110 M4-eq at 192–368
    lanes, against 21–24 for the same CPU with 126 GB. A high-RAM 7K62 control was outbid mid-sweep.
  - **All seven trial trees are now fully certified at home.** The last, y1680_140-80-60_f2_a139 (14,356 leaves), was
    certified at 00:48Z.
  - Run 2's first closure entered full certification (certq2).
- **2026-12-12, 01:16Z: run 2 ended at $1.093.**
  - 5 closures, all sample-certified (full certification running).
  - 1 OPEN tree sent to the reopener; 3 trees advanced and parked again.
  - 93 M4-core-hours (the trial got ~111 for $1.00).
  - **Today's Vast total:** ~$2.8 of the ~$4.8 credit. That covers the trial, the probes, run 2, and three tests of
    big hosts (lane sweep, NUMA diagnosis, big-memory confirmation).
- **2026-12-12, 02:52Z: run 2's first closure is fully certified** (`y224_224-56_f2_a15`, 4,990 leaves).
- **2026-12-12, 03:05Z on: a memory-aware Vast ranking and a permanent machine table** ($0; ramsey-mw PR #236).
  - the owner asked whether the channels show before renting, and to keep per-machine scores for good.
  - Vast lists RAM, never channels, so RAM / 32 GB stands in. `node_check.sh` reads the real layout ~2 s after
    boot. `machine-scores.tsv` keeps every measured machine by Vast's stable `machine_id`; seven are backfilled.
- **2026-12-12, 03:46–04:01Z: a dual EPYC 9K84 probed at a $1 bid** ($0.23, the owner's request).
  - It peaked at 132.9 M4-eq at 288 lanes, against the ranker's 110 estimate, with no collapse past the knee the RAM
    estimate put at 192.
  - The factor filter now trusts a lane sweep's own numbers (ramsey-mw baca365).
- **2026-12-12, 09:38Z: y168_168-56-56_f2_a83 closed** by the `sat` reopen after two default reopens left 52 cubes
  open. Fully certified, 6,235 leaves; part of it was solved on Vast in run 2.
- **2026-12-12, 11:39Z: every closure solved on Vast is fully certified at home:** the trial's 7 and run 2's 5.
- **2026-12-13, 20:42Z: the M4's tree runners moved to an evidence-based budget** (`a3/ytrees6.py`).
  - Early park by rule R1: backtested on 182 trees, it loses no within-budget closure and saves 136 CPU-h.
  - The deferred pass started, ranked by estimated CPU left: 8 parked trees with estimates of 1.2–15.1 CPU-h resume
    first.
  - Ten 5% sample-check closures that day, the 27th at 18:44Z.
- **2026-12-13 21:10Z to 12-14 00:11Z: the first six resumed parked trees closed** (a113, a289, a241, a61, a89,
  a15): 23.8 CPU-h in all, about 4 each.
  - One resume (a41) was re-parked by rule R4 when its estimate went infinite.
  - The first automatic early park (R1) came at 21:22Z: a99, saving 5.5 CPU-h.
- **2026-12-14 00:58Z: the first deferred pass ended**: 8 resumes, 6 closures, 2 re-parked by R4, 27.4 CPU-h in all.
- **2026-12-15, evidence audit.** Individual LRAT checks passed for all 960 multiplier replays and
  both [M1 whole-family replays](../results-readmes/results/long282/README.md). The
  [999-name audit](../results-readmes/results/inventory-audit-20261214/README.md) accounts for 966 direct
  checks and 33 linked names. Restoring evidence for earlier results adds no new exclusions.
- **2026-12-15, 15:49 UTC.** The M1 completed the search for `g282_s2_6_1_m94`. Verification restarted
  separately on a 5% sample of 830 of its 16,585 leaves. This coset tree is distinct from the two
  whole-family replays.
- **2026-12-16, 02:16 UTC.** The Ryzen 9 9900X returned three partial trees with 1,805 newly closed
  leaves. Their certificates and hints matched the local copies. The trees remain open.
- **2026-12-16, 03:22 UTC.** After the Threadripper PRO 9975WX finished `y434_217-62_f3_a125`, the M4
  confirmed that all 8,236 leaves partition the family and verified 412 sampled proofs. The result enters
  the [sample ledger](../results-readmes/results/ledger/cube-tree-sampled.tsv). Full certification requires
  checking every leaf. See the [benchmark and return checks](02-approaches.md#december-16-compute-comparison).
- **2026-12-16, 04:14 UTC.** The M4 checked the partition of the second returned tree,
  `y440_220-40-20_f2_a199`, and all 737 sampled proofs out of 14,734 leaves passed.
- **2026-12-16, 05:30 UTC.** The M1 [coset tree](../results-readmes/results/long282/README.md)
  passed its partition check and all 830 sampled proof checks. The 67 internal split files are
  outside the 16,585-leaf denominator.
- **2026-12-16, through 09:17 UTC.** Eight trees resumed on the Threadripper passed local partition and
  sample checks. The table gives the verification time in UTC. Each row remains pending full certification.

| Family | Leaves | Proofs checked | Check finished |
|---|---:|---:|---:|
| `y434_217-62_f3_a125` | 8,236 | 412 | 03:22 |
| `y440_220-40-20_f2_a199` | 14,734 | 737 | 04:14 |
| `y840_140-84-56_f2_a769` | 12,283 | 615 | 05:27 |
| `y200_200-40-20-20_f2_a99` | 8,509 | 426 | 05:41 |
| `y240_240-20-20_f2_a151` | 8,029 | 402 | 06:44 |
| `y220_220-20-20-20_f2_a89` | 10,684 | 535 | 07:47 |
| `y420_140-105-35_f2_a41` | 6,826 | 342 | 08:33 |
| `y240_240-40_f2_a49` | 14,302 | 716 | 09:17 |

The eight trees cover 83,603 leaves. The M4 checked every partition and 4,185 proof files,
rounding the 5% sample up separately for each tree. The last rental ended at 08:53 UTC.
The final check ran locally after shutdown.

**December 16, 17:00 UTC.** Two local searches also passed partition and sample checks.
The M4 checked 88 of 1,759 leaves for `y480_160-60-60_f2_a449` and 205 of 4,090 for
`y1680_140-80-60_f2_a601`. Together with the last two returned trees, these moved four
Wave 3 families from open to sample checked since the 07:53 UTC snapshot. The number
open at 282 fell from 351 to 347. Fully checked exclusions stayed at 396 for that order.

**2026-12-16, 23:54 UTC.** The [GB10 CPU benchmark](02-approaches.md#gb10-cpu-benchmark)
measured 16.2 reference M4 cores across 19 workers. We reran 16 solved cases and matched
the reference clause counts on all 193 timed solves. No new families were searched.

**2026-12-17, 01:05 UTC.** A [one-hour CPU test](02-approaches.md#gb10-one-hour-cpu-test) on a
second GB10 delivered 15.60 reference M4 cores by elapsed time. All 17,322 attempts matched
the reference clause counts. This was a benchmark using solved cases.

**2026-12-17, 02:28 UTC.** The [Vast ARM survey and GB10 CUDA tests](02-approaches.md#vast-arm-options)
found 24 rentable GB10s. CUDA sustained 172.6 million checked corrections per second in the final test alongside
19 SAT workers. The repeated four-batch comparisons showed a 3% SAT cost. The callback profile
favors CPU solving. These comparisons used previously solved cases and a fixed graph.

**2026-12-18, 01:42 UTC.** The owner adopted a new [30-day plan](../docs/2026-12-18-plan-claude.md), running to
January 16, after two rounds of review. Plan v5's remaining calendar is replaced.
- **What changed:**
  - All 168 fresh 282 families are estimated at 25+ CPU-h, so the fresh queue is expected to give about 40–50 more
    finished searches and leave about 270–290 parked trees.
  - Offline tests of the split choice and a CPU-time cap come before any rented burst.
  - Certification is priced by pilots. The owner approved full checks of 10 restriction-linked bases as an exception
    to the 5% sampling policy; they cover 29 names.
  - The M4 ladder retires after the worker comparison.
  - Distance (Toeplitz) colourings get a time-boxed search with a candidate gate. All 30 Paley(281) prefixes from 251
    to 280 vertices pass the simple non-circulant distance test, so the test alone cannot mark a colouring as new.
- **Restriction links:** `restricts_to()` on the generators confirmed all 151 links from 79 sampled 282 trees to open
  families at 283 (79) and 284 (72).

**2026-12-18, 10:18 UTC.** The owner ended the [M4 worker trial](../results-readmes/results/cpu-solver-20261217/load/README.md)
11.9 hours in and kept **20 workers** (14 exact search, 2 ladder, 4 proof replay) permanently, in place of 26.
- **Measured:** 1,469 vs 1,190 completed subtrees per hour at the same solver CPU (10.5 cores). The median CPU
  before a timeout rose from 18.5 to 23.7 s, steady every hour, and splits fell from 34% to 25%.
- **Why it ended early:** the queue serves the easiest families first. Families started in the trial needed a median
  30.8 CPU-h by triage estimate, against 26.2 in the baseline. Two hard hours took the running rate below the
  planned 1,520-per-hour bar, which would have restored 26 workers on a biased comparison.
- The trial settings are protected against an automatic restore. Plan backtests (P1–P3) may start once their inputs
  are ready.

**2026-12-18, 11:48–12:26 UTC.** Both ladders were retired (the M4's last two runs and all three M1 slots), since
no run was near its bar. Then the [P3 restart screen](../results-readmes/results/ptests-20261218/README.md) ran.
- **Setup:** 20 hard pieces from four parked trees, each solved by the default search plus 8 seeded searches at
  30 CPU-s.
- **Result:** the default closed 1 piece. On the other 19, seeds closed 14 (74%), and 85 of 152 seeded runs (56%),
  median 13.2 CPU-s.
- **Checks:** 10 seeded proofs passed `check_perm_cert_cube.py`.
- **Why:** a timeout is often bad luck, and a fresh seed closes about half of them. One seeded 30 s retry before
  splitting is now the leading engine change, pending a tree test.

**2026-12-18, 14:06–14:17 UTC.** The owner paused the proof replay at cube 919 of 14,225 (historical and long282
done). This freed its four lanes for the two most time-sensitive items:
- **The retry tree test:** both P2 trees replayed with one seeded retry before each split, via the new
  `cube_tree.py --retry-seeds`. The owner pre-approved a production switch if it saves at least 15% of solve CPU.
- **The C3 pilot:** full checks of 10 sample-checked 282 trees whose 19 open siblings at 283–284 restrict to them,
  29 names for 9.80 solve CPU-h.

**2026-12-18, 17:10–18:25 UTC.** Five things happened in this window.
- **The C3 pilot passed 10 of 10.** Checking cost 0.42× the solve CPU (range 0.23–0.63).
- **The owner approved full checks of all 81 remaining sample-checked bases, on home machines only.** Vast was
  considered and rejected. A full check is itself the trust step, and its LRAT proofs run to gigabytes per case, so a
  rented box's verdict could not be re-verified at home.
- **The M1 was moved from tree search to checking.** Its costly 282 block (triage 60–68 CPU-h per family) had parked
  16 of 16 trees since 12-10 without a closure. The machine now checks the 40 cheapest bases, then takes the M4's list
  from its most expensive end, coordinated by claim files (`results/c3-main-20261218/`).
- **The retry tree test.** Identical searches cost 1.19× more CPU in the later arm, so CPU-seconds on the loaded M4
  are not a fixed unit. The gate now adjusts for this per tree. The early read is near break-even, not P3's size of
  win: most top-level timeouts have cheap subtrees.
- **A stale ledger was fixed.** `implied_closures.py --all` had been crashing since 12-16 on list-valued JSON lines,
  and `bookkeep.sh` hid this (stderr discarded, pipe exit status). The fixed run gives 1,152 implied closures
  (+21, including the pilot's 19).

## 2026-12-18 22:47 – 12-19 00:25 UTC: retry rule clears the gate on y720; suggestd reaper; gb10q live

- **Retry tree test:** y720 complete in both arms: retry 3.48 solve CPU-h vs cpu arm 5.83 (−40% raw, −48%
  speed-adjusted at 1.157); 89/133 retries closed. The early "break-even" read came from the easy cubes finished first;
  the gain is in the deep tail (44 vs 278 splits). y840's cpu arm (P2) finishes overnight; no switch until it does.
- **C3:** 27/81 FAMILY CERTIFIED by 22:53Z, no failures; estimate all 81 ≈ Sun 12-20 evening ET (±8 h).
- **M1 suggestd:** respawns ~4 min after a kill and spins again; `suggestd_reaper.sh` kills it every 15 s (the owner's idea).
- **gb10q (the owner: ≤$0.03/h, 20 GB, $3 total, several hosts ok):** controller + kit in `results/gb10q-20261218/`
  (README). Home side tested on a scratch y105 tree (merged tree FAMILY CERTIFIED, 1,036 leaves; crashed-merge resets
  cert-less cases). First box: machine 156024, bid $0.0241/h, gate per_thread 1.223 = 23.2 M4-eq, same_clauses 1.0,
  4 parked trees out under locks; cert pulls remove finished certs from the box.

## 2026-12-19 03:10 UTC: production on the retry rule; GB10 closures

- M4 runners switched to solver 20261218S + `--split-at-cpu 30 --retry-seeds 1` (the tested combination; −48% on
  y720, −24% on y840 vs P2's CPU-cap arm, −39% both; complete data, each tree 5% sample-checked). Rollback `a3/ytrees6.py.bak-20261219-preretry`. Budget/estimate count
  retry CPU. GB10 kit rebuilt on S; the running GB10 switched in place 03:27Z (S built on the box, smoke-tested
  equal to A unseeded on 4 reference cubes, trees re-queued with state saved).
- gb10q: three closures by 02:15Z (y1680_a209, y660_a109, y336_a125), all 5%-sample checked at home; outbids after
  58 min and 10 min, recovered with ≤ 5 min lost; rsync exit-24 fix (02:02Z). Spend $0.077 at 02:54Z.

## 2026-12-19 ~04:15 UTC: outside review

- Another model's review (via the owner) found: the tree test's trees were 5% sample-checked, not certified (two summarizers
  matched "CERTIFIED" inside "CERTIFIED WITHIN UNITS"); several tools summed `cpu` without `retry_cpu`; two trees is a
  small sample; the decision table and the public priorities had drifted. All verified and fixed (plan §12 entry).
  `p3tree/fullcheck.py` will fully check both retry trees once P2 exits.

## 2026-12-19 05:43 – 12:00 UTC: full certification of the retry trees; two faults found

- P2 finished 05:43Z: CPU cap alone vs wall cap −14.9% on the two trees (9.22 vs 10.84 CPU-h), just under its 15% gate;
  the deployed retry rule includes the cap. `p3tree/fullcheck.py` then fully checked both retry-arm trees on P2's two
  lanes: **y840_140-60-40-40_f2_a169 FAMILY CERTIFIED BY TREE 06:38Z, y720_180-80-20_f2_a161 07:55Z.**
- gb10q closed 8 more trees (13 in all, $0.231), but two 5% sample checks FAILED (y224_224-56_a127 06:17Z,
  y480_160-120_a49 08:50Z). Found at the 11:40Z check-in: stale half-written M4 certificates that the controller took
  for complete ones; 59 stale leaves in 18 trees. Fixed and repaired 11:51–11:53Z (gb10q README "Stale certificates").
- The M1's C3 runner stopped at 04:58Z on its disk guard (largest base, 6 jobs) and sat idle until 11:56Z, when it was
  restarted with 4 jobs and an 8 GB floor. C3 at 57/81 FAMILY CERTIFIED, 0 failures.
- Production under the retry rule, first 8.7 h: 6 of 11 new trees closed in their first pass (vs 6 of 18 just before,
  on slightly easier trees). Early.

## 2026-12-19 12:00 – 15:40 UTC: the certificate repair finishes clean; the M1 re-split; Korea GB10s back

- **Outcome (15:37Z): repaired, nothing wrong.** All 13 closed trees re-solved their stale leaves at home (3.4 h of
  tree runs, 2 lanes) and each re-passed its 5% sample check; then all 41 re-solved leaves (with the closed
  descendants of those that split) were checked one by one: **41 of 41 CERTIFIED WITHIN UNITS**. Two hiccups, both the
  6-hourly bookkeep's `compress_sampled.py` gzipping a tree's certificates once no process named it: y420_a181's check
  ran on half-compressed files (rc 1; rerun by `repair_followup.py`, passed 15:36Z), and 6 of a127's leaves read as
  'no output' in the one-by-one check (rechecked from decompressed copies by `repair_recheck.py`: 6 of 6). Of the 5
  parked trees, y168_a55 and y248_a185 have since closed on the GB10s with every certificate complete; y660_a89,
  y372_a61 and y840_a419 re-solve theirs when resumed.
- **M1 C3 stopped again 12:59Z** (8 GB floor, 4 jobs, same base y440_a199): heavy-leaf bases need ~45 GB of temporary
  proofs. Re-split 13:50Z: the M1 takes the 15 light bases (`queue-m1c.tsv`), the M4 the 7 heavy ones on the NVMe.
  y440_a89 FAMILY CERTIFIED on the M1 at 15:24Z. C3 at 61/81.
- **GB10s:** both Korea machines back 13:35/13:41Z at $0.0299/h; 16 closures so far for $0.32. Value read: the gate's
  23 M4-eq is against 12-08 reference times; like for like a box is ~16, one M4 Max (the owner: as expected).
- **Vast market recorder** started 13:53Z (`scripts/vast_market_recorder.py`): the whole raw market every 30 min to the
  NVMe, ~150 MB/day.
- **C3 76/81 at 22:40Z** (M4 30, M1 46; 0 failures). The M1's light queue ended 22:25Z; the 5 heavy bases stay on the
  M4 at 16 jobs (all 81 expected ~03:00–03:30Z 12-20); `tail_jobs.py` raises the last base to 16 jobs.
- **M1 on fresh 282 families from 23:05Z** (the owner): the 8 cheapest unclaimed (triage 45.7–48.1 CPU-h), solver 20261218S
  + retry rule (first use on the M1; reference probe bad 0, clause counts identical, 1.09 M4 lanes/lane), 6 lanes,
  24 M1 CPU-h budget. `m1trees.py --assign`, retry CPU now counted; `m1assign.py --cheapest`.
- **12-20 02:51Z: C3 complete, 81 of 81 FAMILY CERTIFIED BY TREE, 0 failures** (M4 35, M1 46; 251,622 leaves,
  834 solve CPU-h, 267 check CPU-h). Last base y240_240-40_a49 (14,302 leaves). y440_a199, the base that twice
  filled the M1's disk, passed on the M4 at 16 jobs in 77 min. Production resumed 02:52Z by `resume_after_c3.py`
  (it checks 81 certified and 0 failures first).
- **12-20 ~04:00Z: family names made reproducible for outsiders.** the owner asked whether an outside researcher could read
  `y440_220-40-20_f2_a199` from ramsey-docs alone: roughly, but not exactly (N = lcm was undefined, "copies" was wrong,
  the multiplier's role and the dot numbering were unstated, and no generator files were public). Fixed in the PRIMER
  and the index guide, and `data/families/` now holds the generator, both family files and a verifier that rebuilds all
  3,209 lines from their names (all exact; parts match the index).

## 2026-12-20 05:15 – 10:10 UTC: Sonnet swarm; lane sweep; zero hunt refutes 13 families (all certified)

- **Brainstorm.** 10 Sonnet subagents read MAP.md and the plan. Seven ideas were agreed and written to
  `ramsey/sonnet-swarm-brainstorm.md`; Codex commented at its bottom. the owner: "Yes do 1 and 2", meaning the zero hunt on
  the 259 open 282 families and the M4 lane-count measurement. Production was paused for both
  (`a3/PAUSE-PRODUCTION` 05:12Z → 07:26Z).
- **Lane sweep (05:2xZ, `results/lanesweep-20261220/`).** ABCCBA arms of 14/18/22 lanes on identical reference cubes,
  300 s measured each. Delivered M4 lanes: 14 → 21.80, 18 → 22.21, 22 → 21.77. Flat within ~4%; 14,547 solves, 0 bad.
  **The M4 stays at 18.**
- **Seed smoke test (05:51Z).** `PERM_UP_SEED=1` made `sat` miss the Paley(281) zero in 2 of 3 labellings within
  300 CPU-s (unseeded: 0.1–0.4 s). The hunt ran unseeded. A false desktop alarm fired from the control and is
  annotated; alarms now need n ≥ 282.
- **Zero hunt (06:02–07:25Z, `results/zerohunt-20261220/`).** 259 families, `sat`, lex 256, 300 CPU-s cap, 18 jobs,
  21.4 CPU-h. **0 zeros**, 246 timeouts, **13 UNSAT**. Seven of the 13 were parked trees that had used 73.1 CPU-h
  between them.
- **Certification (07:27–09:57Z).** `check_perm_cert.py`: **13 of 13 CERTIFIED** (LRAT). Open at 282: 259 → 246.
  Code `C` rows went into `a3/ytrees.tsv` so that no runner restarts them, and `tally.py` now exempts certified
  families.
  - Cost of the 2.5 h gap: a fresh M4 tree closed y840_140-60-40-40_f2_a449 08:05–08:59Z (2.8 CPU-h duplicate).
- **Found while marking them.** 24 families claimed for the M1 on 12-10 (`m1/assign-20261210.txt`) never ran and
  still carry `started m1` claims, which keep the M4 fresh queue off them. Three of the 13 refuted families were among
  them.

## 2026-12-20 10:10 – 17:55 UTC: the whole-family `sat` pass ladder becomes the first tool for open 282 families

- **the owner, ~12:30Z, on the recommendation of a longer pass: "Yea try it."** run2 = 1,200 CPU-s per family on all 241
  open 282 families (`results/zerohunt-20261220/`, `run2.sh`). Production paused 12:37Z; four tree runs stopped
  with their state saved (code 5).
  - Phase A (the first 36 of a fixed shuffle) refuted 6 by 13:23Z, so phase B ran.
  - **17:51Z: 241 solved, 18 refuted, 223 timeouts, 0 zeros, 77.9 CPU-h** (4.3 CPU-h per refutation). The 18 came
    at 340–1,109 CPU-s, in five family types (160-120 ×6, 168-112 ×4, 155-124 ×4, 155-93-31 ×3, 155-62-62 ×1).
    11 were parked trees with 118 CPU-h already spent. Marked code `C` pending at once (`mark_c.py`).
- **15:12Z: the M1's 8-family cheap list ended.** It closed 2 (5% sample checks) and parked 6 in ~38 h. The health
  check did not flag the idle M1 (its rule allowed "list done"); fixed 15:5xZ: it now flags an idle M1.
- **15:45Z: the M1 starts run3-m1,** 3,600 CPU-s on run2's early timeouts, to measure the cap curve. Paley(281)
  control first (0.5 s). 4 jobs, then 6 from 16:36Z (the owner noticed the fans were off: the E-cores were idle).
- **~16:50Z, the owner, after the numbers (3.9 CPU-h per refutation against ~115 for the M1's trees): "once ready go right
  to the 3600s full family pass, make sure all the docs are updated with this full family pass approach."**
  - `run2.sh` stopped by hand (shell only) so that it would not resume production; `run4.sh` took over.
  - The M1 keeps the first 56 of run2's timeouts; **17:51Z run4 starts on the M4 with the other 164** (3,600 CPU-s,
    18 jobs), production still paused. run4.sh pulls the M1's results every 5 min, marks refutations pending,
    certifies alongside (run2's 18 first) and resumes production when run4 ends (expected ~03–04Z 12-21).
  - Plan amended (§3 and §5 A0): the pass ladder 300 → 1,200 → 3,600 s comes before more tree budget.
- **gb10q:** a cheap Korean GB10 (m156024, $0.0299/h) was back for parked trees from ~14:50Z; spend $1.03 of $3.


## 2026-12-20 20:30 – 20:50 UTC: the pass ladder extends to 283–286, and GB10s join it

- the owner asked how many families the approach had closed and whether the GB10s had the best work lined up. Counts:
  32 refuted at 282 (run1 13, all certified; run2 18, 5 certified so far; run4 1 by its 36th solve), and 21 more at
  283/284 by restriction. The GB10 queue was not optimal: all 109 parked trees in it were also waiting for tonight's
  3,600 s solve (88 not yet solved), and the 951 open 283–286 families had never had a whole-family pass. the owner: "Yes"
  to all three proposals:
  1. gb10q skips trees whose family is still waiting in run4/run3-m1 (25 of 109 eligible at 20:34Z);
  2. gb10q whole-family mode: a box runs `zdrive.py` (19 one-thread `sat` solves) on families it claims from
     `zerohunt-20261220/run5/claims/`, which it shares with the M4. Records and certificates come home every 5 min,
     certification is at home, and a zero raises the alarm and halts. A box with no pass work left takes trees;
  3. `run5.sh` replaced `run4.sh`'s main shell (stopped by hand at 20:46Z). When run4 ends (~03Z) the M4 runs
     `hunt5.py` on the 951 families at 300 CPU-s, then resumes production.
- Tested on the Mac before use (fake box; Paley control, an UNSAT family, a timeout; the claims; certify).
- A bug in the first `mklist5.py`: it rebuilt a 4-way set union inside a comprehension for each of 2,674 families,
  and ran for 9 min. Hoisted, it takes 48 s.

### 2026-12-21

- **run3-m1 ended ~01:50Z: 0 of 56 refuted at 3,600 CPU-s** (all timeouts, per the M1's `run3-m1/results.jsonl`; home had 52 of them at 01:55Z, and `run5.sh` pulls the rest). The
  M1 then sat idle a few minutes.
- **M1 back on cube trees 01:56Z:** the 16 run3-m1 families that no tree had claimed (triage 53.2–59.0 CPU-h; the
  other 40 are parked trees or claimed), claimed in `a3/ytrees.tsv` as `started m1` (backup
  `ytrees.tsv.bak-20261221-m1run3`), list `a3/m1/assign-run3m1-20261221.txt`; `m1trees.py . 6 --assign
  assign-run3m1-20261221.txt --budget 24` (solver 20261218S + retry rule, 6 lanes, same as 12-19). These families
  have now failed every whole-family pass up to 3,600 CPU-s, so trees are the next tool for them.
- **run5 on the GB10s (12-20 20:53Z–23:39Z): 949 of 951 families at 300 CPU-s, 13 refuted, all 13 CERTIFIED at home
  (by 22:19Z), 0 zeros, 78.5 GB10 CPU-h (~6 per refutation).** Refutation times 12–289 CPU-s. Both boxes switched to
  parked trees when the pass ran dry; both were later outbid (00:31Z, 01:09Z) and replaced by gb10q (01:27Z, 01:49Z).
  y465_155-93-31_f4_a371 and _a61 were never claimed by a box (not yet explained); the M4's `hunt5.py` runs them.
- **run4 at 02:05Z: 2 refuted of 109** (y240_120-80-80_f2_a169 at 2,030 CPU-s, y360_180-60-40_f2_a199 at 2,385),
  108.2 CPU-h. With run3-m1's 0 of 56 (56.0 M1 CPU-h), the 3,600 s rung at 282 cost (108.2 + 56.0) / 2 =
  **82.1 CPU-h per refutation**, 54 on the M4 alone. (Corrected 12-21: first written as ~54 for both machines, which
  dropped the M1's zero-yield hours.) run2's last 2 checks passed at 02:16Z and 03:03Z: all 31 refutations of the
  300 s and 1,200 s passes at 282 are independently checked.
- **~03:25Z, the owner: "Yea do the 1200s pass once ready" → run6** (1,200 CPU-s, 283–286): 913 families (run5's timeouts
  still open, `mklist6.py`; 25 more closed by restriction since run5 began). `zq.json` points gb10q at run6 (new boxes
  only; the box on trees keeps them). `run6.sh` replaced `run5.sh`'s main shell (stopped in its run4 wait loop, the
  same hand-over as run4.sh → run5.sh): run4's end → run5's 2 unsolved → run6 on the M4 → production resumes.
  `health_check.py` now watches `run6.sh` (backup `health_check.py.bak-20261221-run6`).
- **04:28Z: both GB10s moved from parked trees to run6.** gb10q chose a box's mode only at its gate, so the two boxes
  rented at 01:23Z and 01:45Z (when run5 had nothing left) kept parked trees while run6's 913 families waited for the
  M4, still on run4. Their trees were weak: 3 parked at budget in 3 h, none closed, every estimate `inf`. Fix
  (`results/gb10q-20261218/README.md`): a box on trees whose pass has at least 76 unclaimed families stops its trees
  cleanly (state saved, B rows, first in line for the next box) and starts zdrive. Both switched within 3 min (6 trees
  saved, 2 queued trees released) and claimed 304 families. run6 should now end around 10Z with the M4 joining at
  ~05:30Z, instead of ~01Z on 12-22 on the M4 alone.
- **The admin console is public (the owner 12-21: fine to mention in the docs).** Built 12-20 at the owner's request: a read-only
  site that shows every family's status (closed = full certificate, solved = 5% sample, refuted = proof check pending,
  candidate = a zero awaiting independent verification), its trees and passes, the machines at work and the compute
  history. A Python collector reads the ledgers and run logs (never writes them) → Spring Boot + SQLite on the M4 →
  React. The 12-21 review gave it one definition of closed (the family index first, then newer checker verdicts),
  tree CPU that counts a retried case once, and a zero alarm on every page. Source: github.com/benfff85/ramsey-console (GPL-3.0).
- **Z1 (distance / Toeplitz colourings) tooling built, not run (the owner 12-21: "implement the solver and verification, only
  trivial POC compute, cover the console").** Plan `docs/superpowers/plans/2026-12-21-toeplitz.md`; spec = the
  30-day plan's §4 Z1, §10 and the Z1 amendments. Edge {u,v} takes the colour of |u−v| (n−1 variables, no d/n−d
  folding), so the search is over one colour list per n. Two arms, both still unlaunched:
  - **prefix:** n = 282, k = 8, distances 1..L fixed to Paley(281)'s QR list, L = 270, 260, … at 8 CPU-h each;
  - **reach:** k = 8, n = 200 upward with nothing fixed, 1 CPU-h each, 200 CPU-h reserve. Stops at once on a
    checked UNSAT, because a colouring of n+1 vertices restricts to one of n.
  - **Built:** `perm_sat_up --toeplitz` (production solver S plus one input mode; cert = R/B cliques, Z witnesses);
    `check_toeplitz.py` (rebuilds the CNF, checks every record, LRAT via cadical + lrat-check, fails closed);
    `toeplitz_gate.py` (§10 gate: Paley controls, registry, preserve → stop → alert → four-counter recount);
    `run_toeplitz.py` (two-arm runner, CPU budgets, guards, heartbeat, dry run by default);
    `docs/toeplitz-runbook.md`; and a console panel plus history series (ramsey-console, uncommitted).
  - **k = 4 controls (the only compute, seconds):** Paley(17) passes as a witness; n = 18 gives a checked UNSAT
    (R(4,4) = 18); K4-free distance colourings: 27, 13, 9, 1, 2, 1 at n = 10, 12, 13, 14, 15, 16. Paley(17) and
    Paley(281) share distances 1..4 (1101), so a wrong-base test needs L ≥ 5.
  - **Self-review fixes, test first:** a 282 witness is preserved and alerted before its proof check; a stopped
    attempt whose certificate already holds a Z record raises an alert; the heartbeat continues through long checks.
    Tests: 42 Python, 25 crate, 31 collector, 9 Maven. Mutants caught: 12/12 checker, 11/12 gate (one equivalent),
    27/27 runner, 12/12 collector.
  - **Open:** no global stop interface exists. A 282 witness writes Z1's own ZERO-STOP and an alert; stopping
    production is manual.
- **12:15Z: run7, a 3,600 CPU-s pass over the 866 still-open run6 timeouts at 283–286, on the GB10s only** (the owner:
  "Raise the cap $2, use both GB10s for the 3600 pass only if you can get them cheap").
  - gb10q's cap is now $5; the $0.03/h ceiling is unchanged. The M4 stays on production.
  - **Final run6 figures:** 909 families run plus 4 closed by restriction from certified 282 parents.
    - 39 refutations (4.3%), at 7.6 CPU-h each against run5's 6.0, so yield held up as the cap quadrupled.
    - 870 timeouts; 0 zeros.
  - Both cheap GB10s were outbid by 12:19Z, and the rest cost $0.053–0.072/h all-in, so run7 waits for a cheap box.
- **12:40Z: the M4 moved from production trees to run7** (the owner: "Yes").
  - **Why:**
    - M4 tree closures fell from 25 to 15 to 3 a day as the median triage of the closed families rose from 32 to
      40 to 50 CPU-h.
    - Today's queue is triaged at 51–55 CPU-h, and its trees parked early with no estimate.
    - run7's expected cost is 23–50 CPU-h per refutation.
  - **Driver:** `run7.sh` runs 18 jobs. At the 200-family checkpoint, fewer than 4 refuted stops the M4's share and
    resumes production. The full pass is about 2 days on the M4 alone.
- **~20:10–21:05Z: the owner lets run7 run to its end, with any GB10 within $0.03/h; daily backup set up.**
  - Claude had suggested stopping run7 after 286: all 19 run6 refutations at 283/284 belong to families whose 282 parent
    was already solved with a 5% sample, and the other 383 gave none. the owner chose the full pass. At 14.4 families an hour
    the M4 alone needs about 45 h more (641 left at 20:29Z).
  - gb10q now retries a refused machine every market check (was 30 min) and prices upload by the work, so two machines
    with dear upload can join a pass (`results/gb10q-20261218/README.md`, 12-21 20:46Z).
  - `single-flip-check` had no backup. It is now copied to the external NVMe once a day (`05-tools.md`).
  - **Certification wording (the owner):** 5% sampling is enough. A sampled tree may be called certified with the caveat shown,
    "certified (5% sample)". The ledgers and public pages still use the old split.
- **22:40–23:35Z: the test below 282 set up; the M1 started on it** (the owner: "When run 7 completes throw all m4 and gb10 compute
  at the < 282 zeros, add those families to the console as well, move the m1 to them now"). `results/below282-20261221/`.
  - **Controls changed the design.** The pass settings find known Paley colourings in families of 30–70 parts within
    seconds (5 of 6) and miss all 9 with 120 parts or more, with or without lex, `sat` or default (300 CPU-s). So a
    timeout at 120+ parts is weak evidence of emptiness. That includes the `sat` passes on the open 282 families
    (101–224 parts); their refutations are unaffected.
  - **Census:** every family with at most 100 parts on 140–281 vertices (60,839). **Sample:** ~3,500 larger ones.
  - `run8.sh` replaced `run7.sh`'s main shell: the end of run7 on the M4 now starts this test, not the 282 trees.
  - Console: a "Below 282" page with its own table, so the 282–286 counts are unchanged.
  - **M1 slip:** SIGTERM to `m1trees.py` leaves its `cube_tree.py` running; both jobs ran for ~8 min until the tree was
    stopped directly. Stop both next time.
- **23:37Z: the first colouring below 282,** on 185 vertices: y148_148-37_a75 (111 parts, 14 CPU-s, M1), recounted.
- **12-22 00:28Z:** run7 at 376 of 866 with 15 refuted; the M4's share should end ~03:55Z and all of it ~09:45Z. The M1's
  first 226 families: 119 answered (118 within 60 s; 1 is that colouring), 107 timeouts. the owner: 300 CPU-s for everything, then decide
  on a longer pilot. All documents brought up to date (plan Revision 4, "certified (5% sample)" wording).

