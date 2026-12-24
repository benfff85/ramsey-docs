# Open questions

[Journal](README.md) · [Plan](../PLAN.md) · [Closed approaches](../docs/closed-approaches.md)

## Live now (2026-12-23)

1. **Do families like wave 3 have K8-free colourings near 282 at all?** Half answered on 12-23 ([report](../experiments/below-282.md)). With up to 100 parts, the largest found has 196 vertices:
   the solver refuted 47,158 families above that, and 2,048 had no answer. With 101–224 parts, as at 282, more than half timed out. The seven found have 180–187 vertices.
2. **How many of the open families at 282 fall through [smaller families inside them](../experiments/wave-3/orbit-restriction.md)?** The first 56 smaller ones, up to 95 parts, reach 108. Those of 95 to 150 parts reach
   most of the rest, but in a sample one of 118 parts closed only 1 case of 20 at depth 14. What do they cost? And what can be done for the open families that contain no useful smaller one?
3. **How do you find a rare zero in a family of 120 or more parts?** The current settings miss Paley(281) there in 300 CPU-seconds
   ([lessons §24](03-insights.md)). Would an hour help? Would local search over the parts work better? Would cutting into cases? Not
   decided.
4. **How should a stalled case be split?** Splitting on the solver's own rules is the current method. Looking ahead, or splitting on the parts that
   matter to the symmetry breaking, has been designed as a test (P1) and not run.

## Not tried by us

Roughly in order of promise. None of these is evidence, so none should be assumed closed.

1. **Distance (Toeplitz) colourings at full size.** The colour depends only on \|i − j\|: 281 free choices at 282, and no symmetry. Is there
   a K8-free one above 220 vertices that is not a circulant? The tools are [built and waiting](../experiments/toeplitz.md).
2. **A K8-free 281-vertex colouring other than Paley(281)** whose best one-vertex extension beats 24,927. None is known. The number of
   one-colour K7s does not predict it, so each candidate has to be extended.
3. **Near-miss mining.** The diagonal records since 1989 came from structured colourings with a handful of bad cliques, which were then
   repaired. Our exact screens keep only zeros and throw near-misses away. Everything structured that we have counted is far
   off (24,000 or more), so this needs a solver that minimises instead of deciding.
4. **Block-circulant colourings** have never been used for R(8,8), as far as the literature shows.
5. **Twisted doubles at 288 vertices,** the first size where they can exist.
6. **More theorems of the “no such symmetry” kind.** We have [ruled out](../experiments/symmetry-screens/automorphism-theorem.md) prime orders 97 and
   149 to 241. Each further prime (101 to 139) would shrink the list of families worth searching.
7. **A search that scores conflicts by what they cost to remove,** not by their number. Low counts were traps on the ladder.
8. **A new kind of added vertex for the ladder.** The known kinds run out at 35 to 40 of the 78 needed.

## Waiting for a decision or spare capacity

- **A checked proof for the unrestricted Paley(281) case.** About 260 CPU-hours of solving again, since no proofs were kept, plus a 5% check.
- **The remaining families on GF(17²) and GF(19²).** All their symmetric sub-families are certified empty. Finishing them would take
  thousands of core-hours, and their best members are only 4 to 9 times better than random.
- **The multi-orbit doubled families at 282 to 286** (210 to 390 free choices), at 242 CPU-hours or more each.

## Answered since they were asked

| Question | Answer |
|---|---|
| Can the one-orbit cyclic doubled families at 282–286 be decided? | Yes: all empty, certified by 12-08 ([report](../experiments/doubled-families/README.md)) |
| Do longer whole runs settle the hard families? | No. 2 of 15 at 8 hours and none at 24. Case trees are cheaper |
| Does a longer limit for `sat` passes keep paying? | No. At 282: 1.6, 4.3, then 73 CPU-hours per family ruled out |
| Is the solve time heavy-tailed, so that restarts help? | Yes, for stalled cases: one retry with a new seed saved 24% to 48% |
| Does the count of one-colour K7s predict how far a ladder can grow? | No |
| Why do large servers collapse above about 100 solver processes? | Too few memory channels are filled ([lessons §22](03-insights.md)) |
| Can a better formula rank the stalled trees? | Not so far. Extrapolating the trend with depth was worse (1.88× error against 1.22×) |
| Do breakout weights help the ladder? | No |

---

# The ranking of December 5, as it was

Kept for its reasoning and numbers. **Written then: “open” and “running” below are out of date.** Where it disagrees with the lists above, those win.

## For R(8,8) ≥ 283 itself

1. **Doubled (two-graph) families, solved one descendant per orbit** (new 2026-12-05; plan v4 Track N).
   - **Why:** D(A) is (8,8)-good iff every descendant of A's two-graph is (7,7)-good ([`03-insights.md`](03-insights.md) §8). That is
     how R(7,7) ≥ 205 and R(9,9) ≥ 565 were found, and k = 8 is the case where the Paley two-graphs stop short
     (q = 109). A two-graph on 141 points with all descendants (7,7)-good proves R(8,8) ≥ 283.
   - **Open families (12-06):**
     - d141 (Z141, 71 bits): lex and plain runs going;
     - group 5 of order 140 plus ∞ (groups 7, 9 and 11 were closed by lex on 12-06);
     - d141i (Z141 + ∞, 284 vertices).
     - After those come less symmetric families on 141–143 points (N3, started 12-06): Z70 × 2 + ∞ closed and
       certified; Z47 × 3 and seven more semiregular types queued (`dcirc/semi/`); the non-abelian groups of order
       70 on two orbits + ∞ and D142 at 284/286 queued (`dcirc/bicay/`, `dbicay.py`).
     - Twisted cyclic families add nothing (12-06 analysis): for regular Z_N with N even they are impossible (the
       condition at d = N/2 contradicts itself), and with a fixed point or odd N the twist is trivial.
   - **Gate passed 12-06:** lex-leader symmetry breaking found Mathon's 220 (d109i), which the plain D-level search
     missed in 2 h. The time to the first zero is being measured.
2. **Exact circulants near 282** (new 2026-12-05; plan v4 C2).
   - **Why:**
     - Exoo and Tatarevic searched circulants on 282–286 heuristically.
     - Our Cayley screen covered only sub-families of ≤ 26 parts.
     - The October lazy SAT could not recover Paley inside Z281.
     - So exact circulants on composite n in 282–300 are an old question nobody has closed.
   - **Steps:**
     - calibrate on Z281: recover Paley, then enumerate every zero;
     - every multiplier sub-family on 240–300;
     - full families at 282–300 where feasible.
   - **What a hit means:** a second (8,8)-good circulant on 281, or any on 270–280, would be the first non-Paley
     structured seed near the bound.
3. **Near-miss mining** (the literature's actual path to diagonal records).
   - **Why:** every diagonal or near-diagonal improvement since 1989 started from a structured colouring with very
     few bad cliques, then deleted vertices and repaired (Exoo R(5,5) from Cyclic(43); Exoo–Tatarevic R(5,10);
     Tatarevic R(12,12)).
   - **What we have measured:**
     - symmetric Cayley near-misses at 285–290: 24k–63k;
     - f343_e171: 7.67M;
     - the open field families: 927K (n = 289) and 11.2M (n = 361);
     - Cayley sum graphs: 0.74M–3.4M.
     - Deleting d vertices only helps when the count is about 1,000 or less. Nothing structured is close.
   - **Still untried:** recording near-misses inside the exact screens (perm_sat_up is a decision procedure, so this
     needs MaxSAT-style objectives or relaxed runs). Gate 3 of plan v4 repairs any doubled family that leaves ≤ 100
     coherent sets.
4. **Two open field families**, Cayley colourings with Frobenius: Z17² (n = 289, 80 parts) and Z19² (n = 361, 99
   parts).
   - All their symmetric sub-families are certified empty (2026-12-05), so a zero would have no extra symmetry.
   - A cube split was tried and stopped: k = 6 cases ran past 1,800 s, and most k = 10 cases past 600 s. Finishing
     them would take thousands of core-hours.
   - Their best members (927K and 11.2M mono K8) are only 4–9× better than random, so a zero is implausible. The runs
     would be for formal closure, not hope.
   - **Correction, 2026-12-14.** The 513–1024 batch started. Six of 218 inputs have checked proofs,
     four at 529 and two at 625. Two other proof files are incomplete. See the [audit](../ledgers/inventory-audit-2026-12-14.md).
5. **The rest of the structured backlog:**
   - g288big (finishing about 12-06) and its ~9,800 timeouts, batched for a lex rerun
     (`results/coset-families/g288/big/lexrerun/`);
   - the 29,074 Cayley-family 300 s timeouts at 281–300, queued for lex on 12-06
     ([`results/cayley-families/lexrerun/`](../experiments/symmetry-screens/cayley-lex-rerun.md));
   - the coset timeouts (rerun900);
   - the OPEN cube families;
   - the automorphism classes not excluded by the automorphism theorem.
6. **A K8-free ~281-vertex base whose best one-vertex extension beats Paley(281) + 1** (24,927 mono K8). None is
   known. A base's mono-K7 count is not a usable proxy (12-05 null), so each candidate base has to be tested by
   extending it.
7. **Block-circulant colourings** have never been used for R(8,8) (lit scan). There is also no published exhaustive
   non-cyclic Cayley screen beyond ours (orbit partitions ≤ 26 parts).

## For the c204 ladder (a record for that construction; cannot reach 282 by `03-insights.md` §4)

8. **K247 by lift:** the 9-state lifted to 44, then polished 44 → 22 → **14** (`dead/frontier/k247-lift-best.txt`).
   The chain was flat for its last 11 rounds. A zero is not a bound, but it would show the construction is not yet
   capped. Plan v4 stops half the ladder slots on 12-20 if no new viable low appears.
9. **A new kind of extra:** both heavy classes are full and copies are capped. Is there a row type compatible with
   many extras? For example, rows that are complements of copies on part of the core, or ∞-like rows for other
   two-graph points.
10. **Back off to a lower rung and climb capacity-aware:** keep the heavy-class slots unused as long as possible.
    This is speculative, because rungs would then get expensive earlier.

Closed since the 12-04 ranking: breakout weights (built, verified exact, null on the plateaus).

## Questions of method

- **Rented compute.** Which hosts minimize the cost per fully checked family once the harder parked
  trees and local verification time are included? The [December 16 comparison](02-approaches.md#december-16-compute-comparison)
  measures solver throughput. The early trials favoured trees with little work left.
  - **Why do big hosts collapse above ~100 solver processes? ANSWERED 12-12: memory population.**
    - A dual 9654 with 503 GB scaled to ~110 M4-eq; the same CPU with 126 GB collapsed to 21.
    - Remaining: a Zen 2 control (the high-RAM 7K62 was outbid mid-sweep), and whether `--sat` should model physical
      cores × the per-core factor, capped by memory.
  - **Should `--sat` rank by each model's measured peak throughput,** not per-thread speed × threads? The dual 7B12 at
    96 lanes, ~$0.0055 per M4-lane-hour, is the best value measured but ranks low.
  - **Graviton's per-core speed** is unmeasured (AWS spot looks 2–4x dearer per unit of work, mostly egress). So is
    whether a Xeon Gold 6542Y's $0.014 bid wins: both attempts were killed by our old rule while loading.
  - **A CPU-time cap in perm_sat_up** (proposed) would stop the M4 over-splitting, the reason parked trees close so
    fast on rented lanes.

11. **Exact break-cost tooling as a search objective.** `rigid.py` showed counts lie. A search that minimises
    (count + λ·rigidity), or keeps a pool of states by (count, breaking cost), is untested (plan v3 B3).
12. **Certify the remaining uncertified claims:**
    - the h = 1 case of the completion-uniqueness theorem (not DRAT-certified);
    - tied perm_sat_up results, including the closed doubled families. Since 12-06 the checker verifies ties and
      lex. **All 10 closed groups of order 140 + ∞ are certified** (12-06 13:54Z), and so is Z70 × 2 + ∞. Group 5 is
      still open.
13. **Extend the automorphism theorem** (no automorphism of prime order 97 or 149–241) to primes 101–139. Fixed
    points are joined uniformly to every orbit, which caps them. Each prime ruled out shrinks the families worth
    screening (plan v4 Track T).
14. **A GPU** is idle on the M4. It suits batch scoring of every flip, not the ladder's sequential search or CDCL.
    Massively parallel walkers would be a redesign with uncertain value.
15. **Is the solve time over labellings heavy-tailed for the hard families (12-07)?** Isomorphic copies of easy
    families varied 1.6–3.2×. Every hard class run more than once at 2 h was open every time (z282_h4_p95 ×3,
    z286_h4_p83 ×3, z285_h4_p86 ×4). If the tail is heavy, restarting under random relabellings (`fam_relabel.py`)
    beats one long run. If not, depth is the only lever. A test: 8 relabellings of one 2 h-open class at 2 h each.
    **12-18:** being tested at the cube level instead (`results/ptests-20261218/p3/`): stalled pieces with 8 solver
    seeds each. Relabelling a cube under lex changes the question (03-insights), and the 2 h-open class z282_h4_p95
    needed about 350 CPU-h as a tree, too much for a 2 h screen to say anything.
16. **How to split a hard family into balanced cubes (12-07).** Splitting c284_4_3_m71 on its two largest parts put
    the whole difficulty into one case (208 s; the other three took under 1 s). Options: adaptive re-splitting of the
    cases that time out; parts chosen by lookahead (`tools/CnC`); or splitting on lex-relevant parts. This needs a
    pilot before A3's runs.
17. **How much of the 288 backlog is isomorphic copies (12-07)?** Two g288big batches held 19% copies within
    themselves. The full classification ([`results/dedupe-288/`](../experiments/symmetry-screens/dedupe-288.md)) decides how far the backlog shrinks.
18. **Wave 3's 590 open classes at 282 (100–200 parts).** They are distinct, and open at 30 s. The 300 s pass may
    find a zero if one hides there; if not, they are the largest open set at 282 and need a cheaper depth tool than
    2 h runs.
19. **Distance (Toeplitz) colourings at 282+ (12-07, plan v5 X3).** The colour depends only on |i − j|. That gives 281
    free bits at 282, no symmetry, and none of our screens covers them. Is there any K8-free one above 220 that is not
    a circulant? Prefix growth adds one bit per vertex, Kuznetsov's method. Ask him first
    (`docs/2026-12-07-outreach-options.md`).
- **(12-07) How hard are the 282 doubled families in cubes?**
  - d141, semi47x3 and semi35x4i are in 8-part cube trees.
  - If they close, every open 282 family goes to cubes (Gate 5), and the 283–286 families follow.
  - If cases hit the 1 h cap en masse, the families are beyond reach at this scale. Then record the open list as the
    result.
- **(12-07) Twisted doubled families at 288.** They exist only for groups whose Sylow 2-subgroup carries a class that
  dies on every cyclic subgroup (C4 × C2 and Q8 do, D8 does not). Is any such family small enough to screen? This is
  Track B.
- **(12-12) Does the memory knee generalise?** It was fitted on four hosts.
  - Untested: DDR4 hosts built from 16 GB sticks, which have more channels than RAM / 32 GB says; Zen 5 servers;
    Intel.
  - Does SMT add anything on a fed Zen 5 host? The 9995WX ran 184 lanes, never 96.
  - Are one-stick desktops slower per thread? Two 9900X boxes differ 20%, but by two methods.
  - Cheap to learn: every probe now records the node layout, and `machine-scores.tsv` accumulates.
  - Partly answered 12-12: a 251 GB dual 9K84 behaved as ~16 channels, not the 8 the RAM estimate gave, so small
    sticks do occur on DDR5 hosts. The estimate stays cautious, and the probe settles each machine.
- **Can a better estimate rank the parked trees? (12-13)**
  - **How the current estimate did.** The branching-process estimate assumes the frontier split rate persists at
    deeper levels.
    - Good to about ±25% on small estimates.
    - 6× pessimistic on y360_180-60-40_f2_a289 (11.9 estimated, 1.96 CPU-h actual).
    - Too optimistic on y210_210-70_f2_a41, whose split rate rose from 20% to 37% one level deeper.
  - **A depth-trend fit might do better.** Split rates usually fall with depth (a61: 39 → 27 → 15 → 9%), so such a
    fit may rescue some of the 24 parked trees rated infinite.
    - Backtest it before use: replay a tree to a cut, predict, and compare with the actual remainder.
  - **Is R1's 0.8 margin too cautious?** The bolder one-generation rule saved twice as much, but deferred 4 closures.
  - **Partly answered 12-14 (`a3/est_backtest.py`): a linear depth trend is worse, not better.**
    - At the 12 CPU-h cut, the median error is 1.88× against the frontier estimate's 1.22×, and it blows up when the
      fitted trend rises.
    - The frontier estimate stays.
    - Untested: a trend clamped to non-increasing split rates.
- **Does the retry rule's gain hold in production, and on the M1? (12-19)**
  - The tree test was two trees. Verify on the next production closures: CPU per closed tree against triage-matched
    trees from before 03:10Z. The parked-tree deep passes (`--fallback-parked`) run under the rule too, so the parked
    tail should shrink; watch B → 0 transitions.
  - Untested: a second retry (2 seeds × 30 s simulated 58% vs 53% for one), a shorter first attempt with a retry
    (1 seed × 15 s closed only 32%), and the M1, whose adaptive 10 s first attempts change the economics (P2's own
    M1 gate).
  - Does seeding change proof size enough to matter for the check cost? (Check/solve for retry-closed trees is not
    yet measured separately.)
- **C3 on the M1's small disk (12-19).** The largest remaining bases (y440_a199 76 CPU-h, y240_240-40_a49 72,
  y840_a769 67, y220_a89 64) each decompress to ~10 GB, and six checkers' temporary proofs added ~13 GB more. Is 4
  jobs enough to stay above the 8 GB floor, and should the biggest go to the M4 (NVMe) instead?
- **The `sat` cap curve (12-20; partly answered).** 300 s refuted 13 of 259 (5.0%); 1,200 s refuted 18 of the 241
  then open (7.5%), at 4.3 CPU-h each. The 3,600 s pass ran on the other 220 (run3-m1 on the M1, run4 on the
  M4; [`results/zerohunt-20261220/README.md`](../experiments/wave-3/whole-family-passes.md)).
  - **Answered 12-21.** 3,600 s refuted 3 of the 220 left at 282, at 73 CPU-h each: near the stop rule, so no longer pass.
  - At 283–286: 13 of 949 at 300 s (6.0 CPU-h each), 39 of 909 at 1,200 s (7.6); 3,600 s: 32 of 864 (27; ended 12-22).
  - Why do the refuted families cluster by type? Five types in run2, none of them among run1's five.
- **21 orphaned M1 claims (12-20).** Families claimed `started m1` on 12-10 that never ran (24, less 3 refuted by the zero hunt). Assign them to the M1 when
  its current list ends, or release them to the M4 fresh queue (which means removing the claim lines).
