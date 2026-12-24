# Every approach tried, with outcomes

**Contents:** [A. Local search on 282 vertices](#a-local-search-on-282-vertex-colourings-the-fleet-maroct-2026) · [B. Exact methods around
Paley(281)](#b-exact-and-windowed-methods-around-paley281-junoct-2026) · [C. Exact screens of structured families](#c-exact-screens-of-structured-families-at-n--282-octdec-2026-track-c--the-hunt) ·
[D. The c204 ladder](#d-the-c204-ladder-k8-free-colourings-built-up-from-mathons-77-colouring-novdec-2026) · [E. Rejected without running](#e-ideas-considered-and-rejected-without-running-and-why) ·
[F. Quick checks](#f-quick-checks-minutes-each-resultsquick-checksreadmemd) · [G. Rented compute](#g-rented-burst-compute-on-vastai-2026-12-11-kit-resultsvast-trial-20261211) ·
[H. December passes and the test below 282](#h-december-2026-whole-family-passes-the-test-below-282-distance-colourings)

The short version is [Closed approaches](../docs/closed-approaches.md).

Grouped by family, roughly in the order they were tried. Each entry gives the **method**, the **scale**, the
**outcome** (numbers), and **why** it failed or what it taught. The raw detail is in the sources named in brackets.
In counts, "K8" means monochromatic 8-cliques.

## A. Local search on 282-vertex colourings (the fleet, Mar–Oct 2026)

**A1. Exhaustive balanced 2-flip descent** (the app fleet, campaign 2; Apr–May 2026).
- **Method:** every red × blue edge pair is evaluated exhaustively by Bron–Kerbosch counting on 14+ workers, and the
  best improving move is taken (about 392M pairs per stage).
- **Outcome:** from a Paley(281)+1 seed, 817,828 → 775,842 K8 over 2 months, then a hard wall on 2026-05-25.
- **Why:**
  - Only red × blue pairs were ever searched (no same-colour pairs, no single flips).
  - The wall was partly a move-shape artefact: a census of all 39,621 single flips found 4 improving flips.
  - The deeper reason: the descent had wandered far from the Paley structure, into a basin ~28× worse than a 5-minute
    construction (A6).
- [raw `project_2flip_wall.md`, `project_overview.md`]

**A2. Simulated annealing** (2026-03/04): 45,000+ iterations over three phases, **0 improvements**. Every 2-pair move
was a cliff of +1,500 to +8,000 K8 at ~980K. [[`fleet-era/investigations/retired-trajectory-methods.md`](../archive/fleet-era/retired-trajectory-methods.md), raw
`project_sa_decision.md`]

**A3. Variable-depth search** (Lin–Kernighan style; 2026-05-03): 51,994 attempts at literature settings, **0
improvements**. The landscape has no compensating-move chains, so improvements come from changing basin, not from
deeper chains. [[`fleet-era/investigations/retired-trajectory-methods.md`](../archive/fleet-era/retired-trajectory-methods.md), raw `project_vds_history.md`]

**A4. Tabu + clique-guided mutation** (2026-05-04/06): 48.5 h, 6.75M iterations, **0 improvements**, at tenure 30–200.
The bottleneck is the move space, not the trajectory policy. [[`fleet-era/investigations/retired-trajectory-methods.md`](../archive/fleet-era/retired-trajectory-methods.md), raw
`project_tabu_decision.md`]

**A5. Ordering work by clique participation** (backtest, 2026-06-12): over 4,637 historical improving moves, the
winners were uniform in participation rank. **No signal.** [raw `project_ordering_backtest.md`]

**A6. The Paley(281) + one-vertex construction** (2026-06-14).
- **Method:** row-optimise only the new vertex against a frozen Paley(281).
- **Outcome:** **27,401 K8** in 5 minutes, 28× better than A1's two months.
- **What it taught:** structure beats wandering descent. This became campaign 10. [raw
  `project_construction_finding.md`]

**A7. Descent from the construction** (campaign 10, Jun–Sep 2026): 27,401 → 25,840 (June).
- **ILS kicks** (A8) gave 25,835 (Jul 20).
- **A faster engine** gave 25,565 (Sep 2) and 25,439 (Sep 7).
- **Final best: 24,927** (graph 5578937; Oct–Nov).
- **Why it can never reach 0:** every record graph's 281-vertex core is bit-identical to Paley(281), and a theorem
  (B6) shows no K8-free K282 contains Paley(281) − v. [raw `project_frozen_paley_core.md`]

**A8. Iterated local search kicks** (2026-07-19+): escalating balanced kicks of 30, 60, 90 and 120 pairs. The x4 kick
gave the first result below 25,840. These are incremental bests, not a route to 0. [raw `project_ils_perturbation.md`]

**A9. Multi-seed basin program** (Jul 2026): 6 independent Paley+1 seeds, with basin floors of 25,840 / 25,881 /
25,996 / 26,185 / 26,385 / 26,677 (3.2% spread). So **~25.8K is a characteristic floor of Paley+1**, not basin luck.
[raw `project_multiseed_program.md`]

**A10. Fleet engineering** (Jul–Oct): throughput went 88 → 1,342M units/s through:
- hoisted pair evaluation;
- a row selector;
- a GPU (Metal) hybrid;
- event-driven stage turnover;
- storing graphs as deltas.

It sped the search up ~15× but changed no floor. [raw `project_incremental_carry.md`,
`project_row_selector_oct2026.md`, `project_stage_turnover.md`, etc.]

## B. Exact and windowed methods around Paley(281) (Jun–Oct 2026)

**B1. Vertex row re-optimisation** (`rowopt_pilot.rs`; 2026-06-12/13): an exact per-vertex clause model with SATLike.
- On graph 8348 (775,642), all 282 vertices are **row-locked**.
- On the 27K construction, every Paley vertex is row-locked: the best single flip costs +170 to +605 (an avalanche).

**B2. Two-vertex joint re-optimisation** (`joint_pilot.rs`): **0 of 214 pairs** improved (marginal, max-coupling and
random pairs). [raw `project_joint_reopt.md`]

**B3. Windowed complete MaxSAT** (`wmaxsat_pilot.rs`; z3; 2026-06-25/28).
- **Scale:** exact optimisation of windows of |F| = 8 … 128 edges; about 1.1M windows in total.
- **Graphs:** graph 8644, and Paley(281) with mono-7 minimised subject to mono-8 = 0.
- **Outcome: 0 escapes.** Both are locked to local windowed moves at those sizes.

**B4. The Codex offline SAT period** (Aug 30 – Oct 3).
- **Runs:**
  - boundary-repair SAT and clause sharing;
  - a 72 h CaDiCaL portfolio;
  - joint-row SATLike, row windows and week-long Z3 windows;
  - forced core departure, targeted and wide repair;
  - ~138K core-distance solves.
- **Outcome: all null** (nothing below 25,439).
- [[`../2026-09-09-durable-boundary-progress.md`](../archive/2026-09-offline-sat/2026-09-30-handoff-log.md) and the September docs; raw `project_codex_offline_sat_sep2026.md`]

**B5. Seidel switching, cyclotomic and circulant bases:**
- Seidel switching: 0 hits in 8M;
- cyclotomic colourings on Z_281 with e ≤ 20: only Paley itself;
- cyclotomic primes 293–1021: empty;
- circulants on 282–286 vertices: empty (also in the literature: Exoo–Tatarevic).

[raw `reference_r88_literature.md`]

**B6. Completion uniqueness** (2026-10-10/11): all 1,182 symmetry-reduced cubes UNSAT (260 core-h, CaDiCaL + Kissat).
- **Result:** QR is the **unique** K8-free completion of Paley(281) − v.
- **So:** Paley(281) has **no one-vertex K8-free extension**, and the frozen-core descent (A7) can never reach 0.
- The symmetric cases are DRAT-certified; the h = 1 case is not.
- [[`../2026-10-10-completion-uniqueness.md`](../experiments/paley-281/2026-10-10-completion-uniqueness.md)]

**B7. Paley neighbourhood and extension pilots** (Oct 2026): the extension SAT and symmetric-extension SAT (October
docs). Null, consistent with B6.

## C. Exact screens of structured families at n ≥ 282 (Oct–Dec 2026; "Track C" / "the hunt")

Every family is solved **completely** by lazy-clause SAT (`perm_sat`, later `perm_sat_up` with IPASIR-UP, ~10×
faster). Each "complete" verdict is **certified independently** (`scripts/check_perm_cert.py`, LRAT). A zero at
n ≥ 283 would prove R(8,8) ≥ n + 1, deleting vertices if needed.

- **Cayley colourings:** every group of order 282–300, orbit partitions of up to 26 parts, plus orders 301–400.
  **Empty.** [[`../2026-10-13-cayley-lazy-sat.md`](../experiments/symmetry-screens/2026-10-13-cayley-lazy-sat.md)]
- **Prescribed automorphism groups** that are not transitive (bicirculants Z141 × 2, Z94 × 3, Z47 × 6, Z71 × 4, with
  multipliers):
  - tens of thousands of families;
  - sub-family splitting of timeouts (symsub);
  - primitive groups of degree 282–400;
  - coset actions with small stabilisers;
  - imprimitive almost-simple actions.

  **The only zeros found were Paley(281) itself** (order 281). [[`../2026-10-26-prescribed-automorphism-screen.md`](../experiments/symmetry-screens/2026-10-26-prescribed-automorphisms.md)]
- **Automorphism theorem:** no K8-free colouring of K282 has an automorphism of prime order 97 or 149–241 (Ramsey
  upper bounds alone). [[`../../results/automorphism-theorem/README.md`](../experiments/symmetry-screens/automorphism-theorem.md)]
- **Field screen:** cyclotomic colourings of GF(q) for prime powers q = 283…512, unions of cyclotomic classes, with
  and without Frobenius. In 283–512, **48 of 54 complete with no zero; 6 timed out at 600 s** (n = 289, 343, 361),
  run on the old solver. Re-run for 4 h each on `perm_sat_up` (2026-12-04/05,
  [`../../results/field-screen/open6/`](../experiments/symmetry-screens/field-families.md)): the 6 are 3 distinct partitions. GF(7³) is **CERTIFIED** empty. GF(17²)
  and GF(19²) time out again; all 5 of their symmetric sub-families are certified empty, and a 72 h run and a cube
  split were both stopped as too slow, so they stay **OPEN**.
  The [separate 513–1024 batch](../ledgers/inventory-audit-2026-12-14.md) has six verified completions in 218 inputs.
- **Doubled (Mathon-type) families at 282** ([`../../results/repair/gspace/dcirc/`](../experiments/doubled-families/doubled-circulants.md), 2026-11-30):
  - every doubled circulant with a multiplier symmetry on N = 110–141 points, with and without ∞: **empty**;
  - the full Z140 + ∞ family (d140i) and 6 more of the 11 groups of order 140 (+ ∞): **empty**, complete within
    ties (uncertified, because the certificates do not record ties);
  - **open after 2-hour timeouts:** Z141 (d141) and groups 5, 7, 9 and 11 of order 140. *All were certified by 12-08* (lex runs
    and case trees), as were the one-orbit families on 142 and 143 points;
  - the encoding searched for K8 in the 282-vertex double and never found Mathon's known 220 (d109i) in 2 h. Plan v4
    replaces it with one descendant check per orbit ([`03-insights.md`](03-insights.md) §8).
  - **the Kronecker sub-family of d141** (2026-12-05, [`../../results/twograph/`](../experiments/doubled-families/kronecker-check.md)): s = χ47·χ3 off the axes, free on
    the axes, 2^24 members. **Empty**, and every double has more than 3.5M mono K8. A brute-force descendant check
    (37 µs per member at cap 1,000) settled it in 14 s.
- **Final counts:** g288 sub-families 816,067, of which 811,934 certified and 4,133 timed out (done 12-06, reruns to 12-10).
  Wave-3 sub-families, the coset reruns and the Cayley reruns are done. Orders 301–400 finished on 11-25: 716,126 of 729,051
  families with up to 100 parts certified. In all, about 4.47 million families at 282 or more vertices are certified one by one, and
  none holds a zero (inventory of 2026-12-22).
- **Lex-aware cube trees and wave 3 at 282–286** ([method and experiments](../experiments/wave-3/cube-trees.md)):
  - **Method:**
    - lex symmetry breaking made the families of 70–200 parts tractable;
    - a family too hard for one run is cut into pieces by fixing a few parts (depth 10 = 1,024 pieces);
    - each piece is solved under a 30 s cap and re-split into 4 on timeout.
  - **Wave 3 at 282–286.** The [status table](../STATUS.md) counts the 2,674 families by order and
    distinguishes direct proofs, fully checked trees, restrictions, sampled trees and open searches.
  - **Certification:** every leaf was certified until 12-12; since then a random 5% plus a partition check
    ([`03-insights.md`](03-insights.md)).
  - **Budget:** 12 CPU-h per tree from 12-09. From 12-13:
    - a tree is parked early once its pending pieces alone cannot finish (rule R1). Backtested on 182 trees, it lost
      no within-budget closure and saved 136 CPU-h on 37 parked trees;
    - one extension when ≤ 3 CPU-h is estimated to remain;
    - parked trees resume in order of a branching-process estimate of the CPU left.
  - **First resumes:** the first 6 closed for 23.8 CPU-h in all, about 4 each, against about 11 for a fresh tree.
  - **No zero.**
- **Why it might still matter:** the literature's diagonal records since 1989 all came from **near-misses** (a
  structured colouring with very few bad-clique orbits) followed by deletion and repair. The screens keep only exact
  zeros, so they discard exactly those seeds ([`06-open-questions.md`](06-open-questions.md)).

## D. The c204 ladder: K8-free colourings built up from Mathon's (7,7) colouring (Nov–Dec 2026)

**D1. The idea** (plan v2/v3).
- c204 = D(P(101) + ∞), on 204 vertices, has **0 mono K7**, so it is K8-free with room to spare.
- **The ladder:** add one vertex at a time. Each new vertex starts as a copy of an existing one (a copy start) and is
  then repaired by `repair.rs`: exact incremental K8 bookkeeping, tabu + SA acceptance, Cremer-style preparation,
  ejection and risk chains.
- **Outcome:** **K221 → K244** (K242 on 11-22, K243 on 11-25, K244 on 11-29). Rung cost grew ~5–6× per rung.
- [[`../../results/repair/README.md`](../experiments/ladder-k246/repair-ladder.md), [`HISTORY-2026-11.md`](../experiments/ladder-k246/notebook-2026-11.md)]

**D2. The Mathon ∞ lift:** a c202-core K244 plus the anti-twin pair ∞0/∞1. An exact ILP sets ∞'s edges to the extras.
This gave **K246** (11-29), which is +2 once per c202-core lineage. [`gspace/inf/infins.py`, `make246.py`]

**D3. Finishers** (deep descent, risk chains, exact row rebuilds by Kissat and WalkSAT, lifts of rung-245 lows).
- **Outcome:** rung 245 reached 12; lifted K247 states reached 23.
- **All of those were DEAD states** (D5): weeks of finishing went into traps.

**D4. Symmetric extras on c204** (A3 of plan v3): orbits of subgroups of Aut(c204) ⊇ PSL(2,101) as extras, solved
by perm_sat_up and an orbit-tied local search (`symc`, and `symcw` with breakout weights).
- Small orbits reach zeros: z17a = K221, an order-3 orbit ladder to **K234**.
- One big orbit (50 or 51 extras) is far from a zero (5,769–8,002).
- **The order-3 ladder stalled at rung 11 (K237).**
- [[`../../results/repair/gspace/sym/README.md`](../experiments/ladder-k246/symmetric-extras.md)]

**D5. The dead basin** (found 2026-11-30): the most important lesson of the ladder era.
- **Low states were trapped:**
  - 85% of rung-245 tries, and every state below ~100 conflicts, held a rigid blue K8: the 7 "red-heavy" extras
    (a full blue K7) plus one more vertex;
  - breaking it costs ≥ 4,000 conflicts.
- **The fix:**
  - `repair --guard-file` (moves may never complete a rigid K7 into a K8);
  - `repair_ladder.py --avoid` (never start from such a copy).
- **Result:** the viable frontier fell 104 → 48 → 10 → 9.
- [[`../../results/repair/dead/README.md`](../experiments/ladder-k246/dead-basin.md)]

**D6. G-space doubling and doubled local search:**
- adding new points to the 102-point two-graph in pairs was tight (rung 2, K216, never closed);
- a free local search over doubled colourings failed calibration: at k = 6 on 76 vertices it stalls near 1,700,
  although a zero double exists;
- larger Mathon doubles D(P(137)+∞) and D(P(149)+∞) carry 1.93M and 1.65M K8.

[[`dead/README.md`](../experiments/ladder-k246/dead-basin.md), [`gspace/sym/README.md`](../experiments/ladder-k246/symmetric-extras.md)]

**D7. Point-like one-row extension SAT** (n246 + one point-like vertex): even the planted calibration timed out at 30
min (6.9M clauses). Closed; it is also predicted infeasible ([`03-insights.md`](03-insights.md) §4).

**D8. Engine work, Dec 2026:**
- **Branch-free local-row compress and a guard index:** 1.09–1.22×, verified byte-identical against a recorded
  oracle ([`dead/speed/README.md`](../experiments/ladder-k246/repair-speedups.md)).
- **Breakout weights in repair.rs** (`--breakout B`, plan v3 B2): built and verified exact. **Null** on the viable
  plateaus: the 9-, 10- and 48-states, at B = 300/1000/3000, 30 min each, none improved.
- **Exact window repair** (`repair --window U`) of the K245 9-state and the K247 18-state: **unsat for every window
  up to 120 vertices** (7,140 free edges). Both are far from a zero, so low counts here do not mean nearly solved.
- **Near-miss mining, first look** (`dead/nearmiss/`): the best member of f343_e171 (Cayley on GF(343)) carries
  **7.67M** mono K8. Not a near-miss.
- [[`dead/bw/README.md`](../experiments/ladder-k246/breakout-weights.md)]

## E. Ideas considered and rejected without running (and why)

- **Direct SAT on all of K282:** ~10^14 clauses.
- **GPU for the ladder search:** each step evaluates ~28 small clique counts of tens of µs; GPU launch latency
  dominates. It only pays for batch scoring of every flip, which the fleet already did.
- **More copies of ∞, or copies of ∞ as rung moves:** measured null.
- **Generalised Paley (k-th power residues) for 2-colour R(8,8):** they bound multicolour numbers. Closed by reading
  Dawsey–McCarthy.
- **Paley-digraph and Mathon-type 2024 papers:** directed or multicolour results. Not applicable.

## F. Quick checks (minutes each; `../../results/quick-checks/README.md`)

- **Cayley sum graphs** (2026-12-05): x ~ y iff x + y is a nonzero square in GF(p), a family no screen had covered.
  Mono K8: 2,265,550 on GF(281), 737,289 on GF(283) minus 0 (282 vertices), 3,431,556 on GF(293), against 0 for
  Paley(281). Not near-misses; dropped.
- **Mono-K7 count as a ladder capacity predictor** (2026-12-05): a random-row estimate says one-vertex extensions need
  fewer than ~89n mono K7. n246 carries 7,111,264, more than Paley(281)'s 5,979,680, yet the ladder reached it.
  Copy rows avoid core K7s by construction, so the count predicts nothing; dropped.

## G. Rented burst compute on Vast.ai (2026-12-11; kit `../../results/vast-trial-20261211/`)

- **What:** trees the M4 parks at its 12 CPU-h budget are resumed on rented CPUs over SSH. Results come home every
  5 min, and **only home certification counts**.
- **The trial ($1.00):** 7 parked trees closed, mostly on a $0.095/h Ryzen 9900X at ~$0.10–0.15 per closure.
  - The $1 bought ~111 M4-core-hours: ~7 h of the whole M4, or ~14 h at the share the trees get on it.
  - By December 12 the M4 had fully certified all seven trial results and all five from run 2.
- **Probes ($0.043):** a per-thread speed probe and a `--sat` ranking replaced Cinebench (insights §22).
- **Run 2 (evening, "$1 more, a little more is ok if work is in-flight"):**
  - **Box 1:** a 9900X in Virginia closed 4 trees in ~1.5 h for ~$0.25 (~$0.06 each). One tree (y168_a83) ended
    OPEN at the depth limit and went to the home reopener.
  - The host then vanished (21:41Z). Its three in-flight trees were recovered from the last pull.
  - **Box 2:** a whole dual 9654 failed its gate.
  - **Box 3:** a 9900X in Washington resumed the remaining 9 trees and ran until 01:16Z.
  - **Final:** $1.093 for 93 M4-core-hours, 5 closures, 1 OPEN tree to the reopener, 3 trees advanced.
- **Lane sweep ($0.167):** whole dual-socket hosts peak near 96 lanes (insights §22).
- **December 11 costs.** The Zen 5 desktop hosts finished selected parked trees for about $0.06–0.15 each.
  - AWS spot Graviton would cost 2–4x more per unit of work: estimated, mostly its $0.09/GB egress.
  - Home certification costs ~6 min of 6-job checking per CPU-hour of solve, as it would for any closure.

### December 16 compute comparison

Moved to [Rented machines compared](../experiments/solver-and-machines/rented-compute-benchmarks.md): five machines on the same 16
cases, and CPU and GPU tests on the NVIDIA GB10. In short, a GB10 does the work of about 16 M4 Max cores for about $0.08 an
hour, a Ryzen 9 9900X about the same, a 61-lane Threadripper 9975WX about 37, and the GB10's GPU does not help the solver.

### December 16 search results

The Threadripper contributed 397.88 additional solver CPU-hours to eight resumed trees.
The Ryzen contributed 15.57 CPU-hours and 1,805 new leaf results across three unfinished
trees. These figures exclude work already in the checkpoints. The [timeline](01-timeline.md)
gives the local sample checks for the eight finished trees.

The batch cost $2.49 including startup, or about $0.006 per additional solver CPU-hour
across both hosts. This excludes local verification. To compare future batches, record the
work remaining at handoff, new CPU-hours and local proof checks separately. A short resume
can finish a tree that has already used days of local compute.

### December 18–19: retry rule, home-only certification, cheap GB10s

- **Retry rule (P3 → production, 12-19 03:10Z).** A cube that times out at 30 CPU-s is rerun once with
  `PERM_UP_SEED=1` (CaDiCaL seed + randec + shuffle) before it splits. Solver `perm_sat_up-20261218S` (= 20261217B with
  the seed switch; identical unseeded), `--split-at-cpu 30 --retry-seeds 1`. Tree test: −48% and −24% solve CPU vs a
  CPU-capped control, both trees 5% sample-checked (full checks queued 12-19). Now in the M4 runners and the GB10 kit.
- **C3: full certification of all 81 sampled 282 bases, at home only** ([`results/c3-main-20261218/`](../experiments/wave-3/full-certification.md)). The M1 checks the
  40 cheapest, then the M4's queue from its dear end; exclusive claims keep a base from being checked twice. At 03:16Z
  47 of 81 certified, 0 failures; check costs 0.39× (M4) to 0.55× (M1) of the solve CPU.
- **gb10q ([`results/gb10q-20261218/`](../experiments/solver-and-machines/gb10-queue.md)).** Parked 282 trees solved on Vast GB10s bid at ≤ $0.03/h all-in, $3 cap,
  certificates and checks at home. 4 closures for $0.089 in its first ~2 h.

## H. December 2026: whole-family passes, the test below 282, distance colourings

**H1. Whole-family passes with `sat` settings** (12-20 to 12-22; [`../../results/zerohunt-20261220/`](../experiments/wave-3/whole-family-passes.md)).
- **Method:** every open wave-3 family solved whole by CaDiCaL's `sat` configuration (lex 256, no seed), at 300, then 1,200, then
  3,600 CPU-seconds, each pass on the previous one's timeouts.
- **Outcome at 282:** 13 of 259, 18 of 241 and 3 of 220 refuted, all certified, for 1.6, 4.3 and 73 CPU-h each. **At 283–286:** 13 of
  949 and 39 of 909, for 6.0 and 7.6 CPU-h each; 32 of 864 at 3,600 s for 27. No zeros.
- **What it taught:** `sat` settings refute families that case trees stall on, but the return collapses as the limit rises
  ([`03-insights.md`](03-insights.md) §23, §26). At 283–284 it mostly repeats what is known at 282 (§25).

**H2. Full proof checks of the sampled trees** ("C3", 12-18 to 12-20; [`../../results/c3-main-20261218/`](../experiments/wave-3/full-certification.md)): 81 of 81 passed. This is why
sampled trees may now be called certified, with the caveat.

**H3. The retry rule** (12-19; [`../../results/ptests-20261218/`](../experiments/wave-3/parked-tree-tests.md)): a stalled case is rerun once with a new seed before it is split. −48% and
−24% CPU on two whole trees.

**H4. The test below 282** (from 12-21; [`../../results/below282-20261221/`](../experiments/below-282.md)).
- **Why:** if colourings of this kind stop well short of 282, the open families at 282 are probably empty.
- **Method:** every wave-3-type family with at most 100 parts on 140–281 vertices (60,839) and a sample of about 3,600 larger ones, up to
  300 CPU-seconds each.
- **What it showed before it even started:** the `sat` settings miss known Paley colourings in all nine test families of 120 or more
  parts, so a timeout there is weak evidence (§24).
- **Outcome (12-23):** up to 100 parts, 2,181 families have a colouring, the largest on 196 vertices. At 200–281, the solver refuted 46,144 (5% of the proofs checked) and 1,935 timed out. In the larger sample
  7 of 3,644 have one (180–187 vertices), 1,605 are empty and 2,032 timed out. About 500 CPU-hours.

**H5a. Smaller families inside the open ones** (from 12-23; [`../../results/orbit-restriction-20261223/`](../experiments/wave-3/orbit-restriction.md)).
- **Method:** delete whole circles from an open family and prove what is left empty, by depth-14 case trees. Every larger family that contains it is then ruled out.
- **Outcome on the first day:** 70 open families at 282–286 ruled out, 16 of them at 282, for about 95 CPU-hours of trees. One of the six trees found a colouring and ruled nothing out.
- **Failed variant:** solving the smaller families whole (0 of 106 at 300 CPU-s, 0 of 34 at 3,600).

**H5. Distance (Toeplitz) colourings:** solver, checker and runner built and tested on small cases (12-21). Nothing launched
([`../toeplitz-runbook.md`](../experiments/toeplitz.md)).
