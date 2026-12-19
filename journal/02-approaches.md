# Every approach tried, with outcomes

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
was a cliff of +1,500 to +8,000 K8 at ~980K. [`fleet-era/investigations/retired-trajectory-methods.md`, raw
`project_sa_decision.md`]

**A3. Variable-depth search** (Lin–Kernighan style; 2026-05-03): 51,994 attempts at literature settings, **0
improvements**. The landscape has no compensating-move chains, so improvements come from changing basin, not from
deeper chains. [`fleet-era/investigations/retired-trajectory-methods.md`, raw `project_vds_history.md`]

**A4. Tabu + clique-guided mutation** (2026-05-04/06): 48.5 h, 6.75M iterations, **0 improvements**, at tenure 30–200.
The bottleneck is the move space, not the trajectory policy. [`fleet-era/investigations/retired-trajectory-methods.md`, raw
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
- [`../2026-09-09-durable-boundary-progress.md` and the September docs; raw `project_codex_offline_sat_sep2026.md`]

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
- [`../2026-10-10-completion-uniqueness.md`]

**B7. Paley neighbourhood and extension pilots** (Oct 2026): the extension SAT and symmetric-extension SAT (October
docs). Null, consistent with B6.

## C. Exact screens of structured families at n ≥ 282 (Oct–Dec 2026; "Track C" / "the hunt")

Every family is solved **completely** by lazy-clause SAT (`perm_sat`, later `perm_sat_up` with IPASIR-UP, ~10×
faster). Each "complete" verdict is **certified independently** (`scripts/check_perm_cert.py`, LRAT). A zero at
n ≥ 283 would prove R(8,8) ≥ n + 1, deleting vertices if needed.

- **Cayley colourings:** every group of order 282–300, orbit partitions of up to 26 parts, plus orders 301–400.
  **Empty.** [`../2026-10-13-cayley-lazy-sat.md`]
- **Prescribed automorphism groups** that are not transitive (bicirculants Z141 × 2, Z94 × 3, Z47 × 6, Z71 × 4, with
  multipliers):
  - tens of thousands of families;
  - sub-family splitting of timeouts (symsub);
  - primitive groups of degree 282–400;
  - coset actions with small stabilisers;
  - imprimitive almost-simple actions.

  **The only zeros found were Paley(281) itself** (order 281). [`../2026-10-26-prescribed-automorphism-screen.md`]
- **Automorphism theorem:** no K8-free colouring of K282 has an automorphism of prime order 97 or 149–241 (Ramsey
  upper bounds alone). [`../../results/automorphism-theorem/README.md`]
- **Field screen:** cyclotomic colourings of GF(q) for prime powers q = 283…512, unions of cyclotomic classes, with
  and without Frobenius. In 283–512, **48 of 54 complete with no zero; 6 timed out at 600 s** (n = 289, 343, 361),
  run on the old solver. Re-run for 4 h each on `perm_sat_up` (2026-12-04/05,
  `../../results/field-screen/open6/`): the 6 are 3 distinct partitions. GF(7³) is **CERTIFIED** empty. GF(17²)
  and GF(19²) time out again; all 5 of their symmetric sub-families are certified empty, and a 72 h run and a cube
  split were both stopped as too slow, so they stay **OPEN**.
  The [separate 513–1024 batch](../results-readmes/results/inventory-audit-20261214/README.md) has six verified completions in 218 inputs.
- **Doubled (Mathon-type) families at 282** (`../../results/repair/gspace/dcirc/`, 2026-11-30):
  - every doubled circulant with a multiplier symmetry on N = 110–141 points, with and without ∞: **empty**;
  - the full Z140 + ∞ family (d140i) and 6 more of the 11 groups of order 140 (+ ∞): **empty**, complete within
    ties (uncertified, because the certificates do not record ties);
  - **open after 2-hour timeouts:** Z141 (d141) and groups 5, 7, 9 and 11 of order 140;
  - the encoding searched for K8 in the 282-vertex double and never found Mathon's known 220 (d109i) in 2 h. Plan v4
    replaces it with one descendant check per orbit (`03-insights.md` §8).
  - **the Kronecker sub-family of d141** (2026-12-05, `../../results/twograph/`): s = χ47·χ3 off the axes, free on
    the axes, 2^24 members. **Empty**, and every double has more than 3.5M mono K8. A brute-force descendant check
    (37 µs per member at cap 1,000) settled it in 14 s.
- **Status on 2026-12-05:** g288 large sub-families at 3,760 of 4,081 batches (745,095 families certified, 6,905
  timeouts, 0 zeros); perm wave 3 sub-families done; coset timeouts (rerun900, 42 batches) paused.
- **Lex-aware cube trees and wave 3 at 282–286** ([method and experiments](../results-readmes/results/cube-tree/README.md)):
  - **Method:**
    - lex symmetry breaking made the families of 70–200 parts tractable;
    - a family too hard for one run is cut into pieces by fixing a few parts (depth 10 = 1,024 pieces);
    - each piece is solved under a 30 s cap and re-split into 4 on timeout.
  - **Wave 3 at 282–286.** The [status table](../STATUS.md) counts the 2,674 families by order and
    distinguishes direct proofs, fully checked trees, restrictions, sampled trees and open searches.
  - **Certification:** every leaf was certified until 12-12; since then a random 5% plus a partition check
    (`03-insights.md`).
  - **Budget:** 12 CPU-h per tree from 12-09. From 12-13:
    - a tree is parked early once its pending pieces alone cannot finish (rule R1). Backtested on 182 trees, it lost
      no within-budget closure and saved 136 CPU-h on 37 parked trees;
    - one extension when ≤ 3 CPU-h is estimated to remain;
    - parked trees resume in order of a branching-process estimate of the CPU left.
  - **First resumes:** the first 6 closed for 23.8 CPU-h in all, about 4 each, against about 11 for a fresh tree.
  - **No zero.**
- **Why it might still matter:** the literature's diagonal records since 1989 all came from **near-misses** (a
  structured colouring with very few bad-clique orbits) followed by deletion and repair. The screens keep only exact
  zeros, so they discard exactly those seeds (`06-open-questions.md`).

## D. The c204 ladder: K8-free colourings built up from Mathon's (7,7) colouring (Nov–Dec 2026)

**D1. The idea** (plan v2/v3).
- c204 = D(P(101) + ∞), on 204 vertices, has **0 mono K7**, so it is K8-free with room to spare.
- **The ladder:** add one vertex at a time. Each new vertex starts as a copy of an existing one (a copy start) and is
  then repaired by `repair.rs`: exact incremental K8 bookkeeping, tabu + SA acceptance, Cremer-style preparation,
  ejection and risk chains.
- **Outcome:** **K221 → K244** (K242 on 11-22, K243 on 11-25, K244 on 11-29). Rung cost grew ~5–6× per rung.
- [`../../results/repair/README.md`, `HISTORY-2026-11.md`]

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
- [`../../results/repair/gspace/sym/README.md`]

**D5. The dead basin** (found 2026-11-30): the most important lesson of the ladder era.
- **Low states were trapped:**
  - 85% of rung-245 tries, and every state below ~100 conflicts, held a rigid blue K8: the 7 "red-heavy" extras
    (a full blue K7) plus one more vertex;
  - breaking it costs ≥ 4,000 conflicts.
- **The fix:**
  - `repair --guard-file` (moves may never complete a rigid K7 into a K8);
  - `repair_ladder.py --avoid` (never start from such a copy).
- **Result:** the viable frontier fell 104 → 48 → 10 → 9.
- [`../../results/repair/dead/README.md`]

**D6. G-space doubling and doubled local search:**
- adding new points to the 102-point two-graph in pairs was tight (rung 2, K216, never closed);
- a free local search over doubled colourings failed calibration: at k = 6 on 76 vertices it stalls near 1,700,
  although a zero double exists;
- larger Mathon doubles D(P(137)+∞) and D(P(149)+∞) carry 1.93M and 1.65M K8.

[`dead/README.md`, `gspace/sym/README.md`]

**D7. Point-like one-row extension SAT** (n246 + one point-like vertex): even the planted calibration timed out at 30
min (6.9M clauses). Closed; it is also predicted infeasible (`03-insights.md` §4).

**D8. Engine work, Dec 2026:**
- **Branch-free local-row compress and a guard index:** 1.09–1.22×, verified byte-identical against a recorded
  oracle (`dead/speed/README.md`).
- **Breakout weights in repair.rs** (`--breakout B`, plan v3 B2): built and verified exact. **Null** on the viable
  plateaus: the 9-, 10- and 48-states, at B = 300/1000/3000, 30 min each, none improved.
- **Exact window repair** (`repair --window U`) of the K245 9-state and the K247 18-state: **unsat for every window
  up to 120 vertices** (7,140 free edges). Both are far from a zero, so low counts here do not mean nearly solved.
- **Near-miss mining, first look** (`dead/nearmiss/`): the best member of f343_e171 (Cayley on GF(343)) carries
  **7.67M** mono K8. Not a near-miss.
- [`dead/bw/README.md`]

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

We timed the same 16 reference cases on five machines. One unit of throughput is the work of one
reference M4 Max core in the December 8 SAT run. For each solve we divided its CPU time by the reference
time for that case. We divided the number of available cores on each Mac or tested lanes on each rental by the median ratio.

| CPU | Concurrent probe lanes | Timed solves | Relative speed per lane | Estimated capacity in reference cores |
|---|---:|---:|---:|---:|
| Apple M1 | 1 | 16 | 0.546 | 4.4 |
| Apple M4 Max | 1 | 16 | 1.063 | 17.0 |
| Ryzen 9 9900X | 23 | 193 | 0.684 | 15.7 |
| Threadripper PRO 9975WX | 61 | 463 | 0.611 | 37.3 |
| NVIDIA GB10 (ARM64 CPU) | 19 | 193 | 0.851 | 16.2 |

The Mac estimates extrapolate a low-priority single process to 8 and 16 cores. Both Macs were already
busy, and performance and efficiency cores differ. The rented machines repeated the cases under load
after a 20-second warm-up. All timed solves matched the reference clause counts. These measurements
describe this solver and input set. They cannot predict how many families will finish in an hour.

The 9975WX delivered about 2.4 times the probe throughput of the 9900X. In the actual search we used
60 and 21 solver processes respectively. We sent different parked trees to each host and returned
checkpoints about every five minutes. The M4 checked the returned assignments against the original
tree, checked coverage, and independently verified a seeded sample of leaf proofs on completed trees.
The [status table](../STATUS.md) keeps those results separate from fully certified exclusions.

### GB10 CPU benchmark

On 2026-12-16 at 23:54 UTC we ran the same SAT solver on a GB10 host. We compiled the Rust
code and its C++ dependency for Linux ARM64 and used the CPU only. The container exposed
20 cores, ten each of CPU parts `0xd85` and `0xd87`, with a 19.2-core quota. The probe cycled through
16 previously solved inputs, staggered the workers over 10 seconds and excluded starts before
20 seconds. The 60-second window took 65 seconds including time for active solves to finish.
All 193 timed runs matched the reference clause counts, with zero failed attempts.

**The GB10 roughly matched the Ryzen 9 9900X** and delivered about 43% of the 9975WX's
estimated throughput. Its median CPU time per case was 1.175 times the M4 reference.
The 10th and 90th percentiles were 0.841 and 2.032. With this much variation,
a single short run cannot establish a speed advantage over the Ryzen. As a cross-check,
weighting by total CPU time gives 15.8 reference cores (19 × 628.76 / 754.785).
These estimates apply to CPU solving only. We did not measure GPU performance or proof transfers.

At the interruptible rate of $0.07686/hour, 10 GB of disk brought the estimate to $0.0796/hour,
or $0.00492 per reference core-hour before transfers. The trial cost less than $0.01
including startup attempts. Only the benchmark ran. Search counts and proof coverage are unchanged.

### GB10 one-hour CPU test

From 00:05:12 to 01:05:12 UTC on December 17 we tested another GB10 with the same CPU configuration.
The workers cycled through the same 16 solved cases. We kept 19 workers busy for an hour after a
20-second warm-up. We allowed in-flight solves to finish, then released the host. The test used
no GPU time and made no changes to the search ledger.

The median CPU-time method gives **15.9 reference M4 cores**, compared with 16.2 in the short test.
For a sustained workload we also measured how much work finished per second of wall time.
For each completed solve we credited the M4 reference time for that input and divided the sum by
the interval length. This measure includes scheduling and process startup overhead.

| Minutes after warm-up | Solves finished | Reference cores delivered |
|---|---:|---:|
| 0–10 | 2,877 | 15.64 |
| 10–20 | 2,877 | 15.63 |
| 20–30 | 2,852 | 15.50 |
| 30–40 | 2,876 | 15.63 |
| 40–50 | 2,868 | 15.58 |
| 50–60 | 2,876 | 15.64 |
| **Full hour** | **17,226** | **15.60** |

The median calculation uses solves that started during the measured hour. The table counts solves
that finished during it. Both totals were 17,226 because 19 solves crossed each boundary.
All 17,322 attempts, including warm-up and drain, matched the reference clause counts. None failed.
The first and last intervals delivered the same throughput to two decimal places.

The interruptible bid was $0.07686/hour. Including 10 GB of disk brought the rate to
$0.07964/hour, or $0.00510 per delivered reference core-hour before transfer costs.
The full rental cost about $0.082 with startup and teardown. These prices describe one rental.
A search that returns large proof archives would need a separate transfer and storage estimate.

### Vast ARM options

At 02:02 UTC on December 17 we found 29 distinct rentable ARM64 machines. For each machine
we kept the cheaper of its on-demand price and a planning bid 26% above its advertised minimum.
Both include 10 GB of disk. The bid is an estimate and can fail or be interrupted.

| Listed CPU | Accelerator | Machines | Effective CPU cores | Lowest on-demand $/h |
|---|---|---:|---:|---:|
| Cortex-A725 | GB10 | 24 | 20 | 0.2961 |
| Neoverse-V2 | RTX PRO 6000 Max-Q | 1 | 16 | 1.2943 |
| Neoverse-V2 | GB200 | 3 | 36–144 | 9.3880 |
| Neoverse-V2 | GB300 | 1 | 72 | 8.4392 |

Four GB10s came in under $0.10/hour at the planning bid. Two were verified, one was unverified
and one was marked deverified. The median across all 24 was $0.3335/hour. The inexpensive
offers depended on bidding. We paid about $0.081/hour including disk for the CUDA test.
At the delivery rate from the [one-hour CPU test](#gb10-one-hour-cpu-test), that price buys a reference
core-hour for about $0.0052 before network charges. Recheck both transfer prices and the
available CPU quota before renting. We have no solver measurements for Neoverse-V2.

### GB10 CUDA benchmark

The GB10 can count many independent clique extensions at once. Our SAT solver uses a different
operation. It looks for a witness in a changing partial assignment and can learn a clause as soon
as it finds one. We ran the two workloads side by side to measure competition for the same machine.

#### Kernel profile

We sampled legal red and blue edge pairs from the [282-vertex graph](../data/k282-best-24927.txt).
We kept pairs that need a correction. The four sets covered a mix of endpoint counts, shared
endpoints only, disjoint endpoints only and a second mixed sample grouped by shape. Each of the four kernels returned the same counts as the Rust worker for all
1,048,576 requests. We also checked every 127th request with a separate list-based recursion.

| CUDA method | Median kernel time for 65,536 mixed requests |
|---|---:|
| One thread per request | 10,955 µs |
| One warp per request using full adjacency rows | 4,642 µs |
| One warp with a 64-bit local graph | 363 µs |
| One warp with 32-bit or 64-bit masks according to candidate count | 305 µs |

These are device event times at 128 threads per block. For the last row, median input and output
copies took 30 and 8 µs. The median wall time for a synchronous submission was 942 µs. The
difference includes host scheduling and synchronization. With the same kernel, a batch of
three-vertex seeds took 1,115 µs versus 143 µs for four-vertex seeds. The mix matters.

#### Concurrent CPU and GPU throughput

We warmed up for 20 seconds and measured 205 seconds per SAT window. GPU rates use complete
five-second intervals inside those windows. Each GPU submission used
65,536 requests, with four submissions per wait and a full CPU comparison of the returned arrays.
The GPU replayed prebuilt requests. The CPU solved the 16 reference SAT cases independently.

| Workloads | Windows | Delivered reference M4 cores | Million checked corrections/s |
|---|---:|---:|---:|
| GPU only | 1 | — | 134.6 |
| 19 SAT workers | 3 | 15.48 | — |
| 19 SAT workers and GPU | 2 | 14.99 | 157.3 |
| 18 SAT workers | 2 | 15.35 | — |
| 18 SAT workers and GPU | 2 | 14.91 | 158.4 |

All 9,434 SAT attempts matched the expected status and clause count. Of those, 8,608 finished
inside measured windows. The averages on the first machine imply a 3.2% SAT cost at 19 workers and 2.8%
at 18. The difference between worker counts is small relative to the variation between windows.
We would keep 19 workers for SAT alone. Concurrent CUDA is attractive only with useful independent
work. The interruptible rental stopped during the final GPU-only repeat, so we excluded that
partial window. We used a second GB10 for the replay and callback tests within the original time limit.

#### Replay with the worker’s filters

On the same graph we held the cutoff at 24,928, which accepts ties with the current score
or improvements. The Rust row selector and pair classifier produced 119,000 correction requests
from 392,455,910 red–blue edge pairs. Of those requests, 19,264 had three distinct vertices.
The ordering of the edges, the requests and the Rust counts matched checksums from the Mac.

The replay’s single-threaded request generation took a median 299 ms. The 19-thread Rust count
then took 12.7 ms. Replacing only that count with CUDA took 1.51 ms for a single submission
including packing and scattering. This saves about 11 ms on a path dominated by request generation.

We also tested a way to avoid most of that preparation. Sort the opposite-color edges by the number
of existing cliques they break. For each edge, stop scanning as soon as the remaining edges cannot
meet the lower bound. Check the remaining cross-edge colors and send only eligible requests to
the counter. The sorted CPU filter alone took 5.17 ms with one thread and 1.21 ms with 19.
Moving selection and counting to CUDA took 1.96–3.60 ms across four block sizes, including
uploads, synchronization and return of pair IDs and counts. Sorting took another 0.43 ms.
We compared every returned ID, seed set and count with Rust, regardless of output order.

This is a fixed-cutoff test of the correction step on one graph. It excludes building edge tables
(2.94 seconds from scratch), resolving pairs that need no correction, updating the cutoff,
ranking candidates and coordinating workers. It cannot establish a full search speedup.

#### SAT callback measurements

We reran the same 16 solved inputs with timers around the SAT solver’s pending checks.
The instrumented and original binaries agreed on status, clause counts and check counts.
Across 3,574,941 checks, each nonempty call averaged 2.38 checks. About 53% handled just one
and 88% handled four or fewer. The largest handled 40. The solver can learn a clause at the
first witness and backtrack, invalidating queued work.

The timed search for a clique averaged 2.32 µs per check. A nonempty call took 6.76 µs on
average including learning and instrumentation. The clique search accounted for roughly 21% of
summed elapsed solver time on this reference set. These are GB10 timings for these cases.

That second interruptible rental stopped after the replay and callback runs. We returned to the
first machine for a minimal CUDA test. For four items, the median time to send inputs, add an
integer on the GPU and read back outputs was 8.10 µs when the CPU spun and 17.79 µs when
it blocked. Each median uses 4,000 observations after 96 warm-ups. Even a trivial round trip
cost more than the average useful callback on the other GB10. The two measurements give a
scale comparison across similar hosts. We have no evidence of faster SAT solving with CUDA.

#### Batching and synchronization

The final rental also tested how often to wait for the GPU. We repeated each configuration
twice for seven seconds with 65,536 requests per submission, checking every result. With blocking
waits, issuing one, four or sixteen batches before waiting yielded 95, 139 and 170 million
corrections per second respectively. The deepest queue used about 0.09 CPU cores. Busy-waiting
reached 201 million at the same depth and consumed one CPU core. These short runs used the
same four batches repeatedly. They exclude the cost of generating new work.

In a final run with 19 SAT workers and 16 batches per blocking wait, the GPU sustained
172.6 million checked corrections per second over 239 seconds. During the 205-second SAT
measurement inside that run, the workers delivered 14.85 reference cores. All 1,025 attempts
passed. This single follow-up used a different queue depth and is separate from the table.
The three rentals on two machines cost about $0.087 in total, including startup and transfers.

#### Implications for the M4 Max

We would keep the SAT checks on the CPU. Across 800 recent records from four active M4 Max
trees, total solver CPU time divided by recorded checks was 25.6 µs. That includes propagation,
clause handling and every other solver operation. It is an upper bound on the average time
available to save per check. We did not measure Metal dispatch latency in this test.

For the separate graph search, the worker already batches corrections with Metal. The promising
next comparison there is the sorted filter on the CPU feeding the existing Metal counter,
measured in complete stages per second. The GPU needs enough independent work to amortize
[synchronization](https://developer.apple.com/library/archive/documentation/3DDrawing/Conceptual/MTLBestPracticesGuide/CommandBuffers.html).

The [Apple Neural Engine](https://developer.apple.com/documentation/coreml/mlcomputeunits) could
run a prediction model to help order or split difficult cubes. First compare a simple scheduling
rule against the current policy on held-out families using CPU-hours per finished tree. Keep
all branches and verify results with the existing solver and proof checks. We have no measured
benefit from a learned model.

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
- **C3: full certification of all 81 sampled 282 bases, at home only** (`results/c3-main-20261218/`). The M1 checks the
  40 cheapest, then the M4's queue from its dear end; exclusive claims keep a base from being checked twice. At 03:16Z
  47 of 81 certified, 0 failures; check costs 0.39× (M4) to 0.55× (M1) of the solve CPU.
- **gb10q (`results/gb10q-20261218/`).** Parked 282 trees solved on Vast GB10s bid at ≤ $0.03/h all-in, $3 cap,
  certificates and checks at home. 4 closures for $0.089 in its first ~2 h.
