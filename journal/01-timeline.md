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
- **Oct 27:** the field screen of GF(q), q = 283–1024. Six families time out at 600 s.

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
