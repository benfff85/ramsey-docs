# Structural and mathematical lessons

These are the findings most likely to transfer. Each states the claim, the evidence, and where to verify it. Sections are numbered in
the order they were learned, because other pages cite them by number. The short form is [Known traps](../docs/known-traps.md).

**By topic:**
- **Mathematics of the problem:** [§2 Paley(281) is isolated](#2-paley281-is-isolated) · [§8 Doubling seen point by point](#8-mathon-doubling-in-descendant-form-one-140-vertex-check-per-orbit-2026-12-05) · [§5 Doubling is special to groups of seven](#5-mathon-doubling-special-to-k--7-at-204) · [§11 No regular two-graph at 141–143](#11-no-regular-two-graph-can-give-a-doubled-colouring-at-282286-2026-12-07) · [§13 When twisted doubles exist](#13-twisting-needs-a-sylow-2-subgroup-that-is-neither-cyclic-nor-elementary-abelian-2026-12-07) · [§4 Why the ladder cannot reach 282](#4-capacity-of-the-c204-core-why-the-ladder-cannot-reach-282-2026-11-30)
- **Which search works, and why:** [§1 Local search does not find structured colourings](#1-local-search-does-not-find-structured-ramsey-colourings-near-the-bound) · [§9 Symmetry breaking was the missing factor](#9-symmetry-breaking-was-the-missing-factor-in-the-exact-family-screens-2026-12-06) · [§12 Cases beat longer runs](#12-cubes-beat-depth-if-the-split-is-deep-enough-and-fixed-2026-12-07) · [§14 Symmetry-aware case trees](#14-lex-cube-trees-close-what-whole-runs-cannot-2026-12-07) · [§16 Restriction: free closures](#16-restriction-and-base-families-closures-that-cost-nothing-and-a-way-to-close-many-at-once-2026-12-08) · [§27 One small proof, many families](#27-rule-out-a-smaller-family-and-every-larger-one-that-contains-it-falls-2026-12-23) · [§10 Many families are one family](#10-many-different-families-are-one-family-and-the-labelling-changes-the-solve-time-2026-12-07) · [§18 Symmetries we had missed](#18-the-lex-group-was-missing-the-relative-translations-and-the-hard-members-are-hard-2026-12-08) · [§23 Whole-family solves](#23-a-whole-family-sat-solve-refutes-families-that-the-cube-trees-park-seeds-break-sat-zero-finding-2026-12-20) · [§25 Extensions are as hard as their parents](#25-a-family-and-its-fixed-point-extensions-are-about-equally-hard-2026-12-21)
- **Finding a zero, and what a timeout means:** [§21 Two solver settings complement each other](#21-zero-finding-depends-on-the-solver-configuration-and-the-two-configurations-are-complementary-2026-12-10) · [§24 Where finding zeros fails](#24-zero-finding-fails-somewhere-between-70-and-120-parts-so-a-timeout-above-that-proves-little-2026-12-21) · [§26 Seconds, or hardly at all](#26-solves-settle-in-seconds-or-hardly-at-all-2026-12-22) · [§15 Ten test cases are too few](#15-a-10-case-triage-misses-hard-corners-2026-12-08)
- **Cost and speed:** [§17 The time limit per case sets the cost](#17-the-re-split-cap-not-the-depth-set-the-cost-of-the-wave-3-member-trees-2026-12-08) · [§19 Checking can cost as much as solving](#19-certification-can-cost-as-much-as-the-solve-2026-12-09) · [§20 Where the CPU time goes](#20-where-the-member-tree-cpu-goes-and-three-levers-not-worth-pulling-2026-12-10) · [§22 Renting machines](#22-renting-compute-for-the-solver-what-predicts-value-and-what-breaks-2026-12-11)
- **Trusting the results:** [§7 Verification culture](#7-verification-culture-what-kept-results-honest) · [§3 Dead basins](#3-dead-basins-one-rigid-conflict-can-trap-a-search-forever-2026-11-30) · [§6 What a rung costs](#6-rung-cost-and-seed-quality)

## 1. Local search does not find structured Ramsey colourings near the bound

**Claim.** At the edge of Ramsey territory, good colourings are rare and highly structured (Paley, Mathon doubles).
Local search, plain or restricted to a structured subspace, does not rediscover them from scratch.

**Evidence.**
- SA, VDS and tabu all gave 0 improvements at 282 ([`02-approaches.md`](02-approaches.md) A2–A4).
- A doubled local search at k = 6 on 76 vertices stalls near 1,700, although the Mathon double D(P37+∞) has 0 K6;
  plain search there reaches 386 ([`dead/README.md`](../experiments/ladder-k246/dead-basin.md)).
- The literature's diagonal records since 1989 came from **near-miss structured colourings plus deletion and
  repair**, never from search starting cold (lit scan, 2026-10-19).

**So:** use exact solvers on structured families for big steps, and local search only for the last few conflicts of
a near-miss.

## 2. Paley(281) is isolated

- **No one-vertex extension:** QR is the unique K8-free completion of Paley(281) − v ([`02-approaches.md`](02-approaches.md) B6). Paley+1
  floors at ~24.9–25.8K K8, and that floor is characteristic of the construction (6 seeds within 3.2%).
- **Local rigidity:** Paley(281) is locked to windowed moves of up to 128 edges, and every row is locked.
- **Its colour neighbourhoods are 140-vertex K7-free sets** (a K7 there plus v would be a K8). P(281) has 5,979,680
  mono K7: every one is a potential K8 through a new vertex.

## 3. Dead basins: one rigid conflict can trap a search forever (2026-11-30)

**Claim.** In a "core + extras" colouring, extras whose rows are heavy in one colour must be pairwise joined in the
*other* colour.
- Two red-heavy rows share a red neighbourhood full of red K6s, so a red edge between them would create thousands of
  K8s.
- So the red-heavy extras form a blue clique, which can hold at most 7 (K8-free). Likewise the blue-heavy extras form
  red cliques.
- Once such a K7 is full, any vertex joined to all of it in that colour closes a K8 that costs ≥ 4,000 to break.
- Descent loves this trap: one unbreakable conflict counts the same as one easy conflict, and accepting it sheds
  dozens of others.

**Evidence** (c204 ladder at K244/K245; [`dead/README.md`](../experiments/ladder-k246/dead-basin.md)):
- the red-heavy class CL = {15, 44, 79, 136, 223, 230, 242}, red to 154–170 of 202 core vertices;
- 85% of rung-245 tries ended dead, including **every** state below ~100 conflicts;
- break costs were measured exactly: 4,000–116,000 per edge.

**Remedy:**
- forbid completing rigid K7s (`repair --guard-file`);
- never start a try already complete (`repair_ladder.py --avoid`).

**General lesson:** score states by whether their conflicts are breakable (`rigid.py` gives each conflict's cheapest
net break cost), not by count alone. Both mutants in the December kernel work also reported *better-looking* counts.
Low counts lie.

## 4. Capacity of the c204 core: why the ladder cannot reach 282 (2026-11-30)

**Claim.** In a ladder state, every mono K8 contains **≥ 2 extras**. c204 has no mono K7: its 102-point two-graph has
no complete or empty 7-set.

**The kinds of extras, measured on K246:**

| kind | count | what it is | why it is capped |
|---|---|---|---|
| copies | ~20 | a core row within distance 0–6 of one core vertex | doubling constraints: every core edge except the anti-twins lies in ~1,656 mono K6s, so each colour's copied set is a clique of the other colour, about 6 at most |
| red-heavy | 7 | red to 154–170 core vertices | at most 7 (§3) |
| blue-heavy | ~14 | red to 47–98 | at most 7 per red K7 class |
| the ∞ pair | 2 | Mathon's | — |

- **Copies are free against the core** (a core vertex's neighbourhood holds no K6), but capped against each other as
  shown.
- **Generic new two-graph points are pairwise incompatible:** 0 of 12 random pairs could take either edge colour,
  sharing 70–1,369 red and 50–1,131 blue K6s.

**So:** this construction saturates near K246–250. Reaching 282 needs ~78 extras against caps of ~35–40. **A new rung
needs a new kind of vertex or a new core.** [[`dead/README.md`](../experiments/ladder-k246/dead-basin.md), "Why the core saturates"]

## 5. Mathon doubling: special to k = 7 at 204

- D(P(q)+∞) has 0 mono K_k:
  - k = 5 for q = 13, 17;
  - k = 6 for q = 29, 37 (not 41);
  - k = 7 for q = 73, 89, 101 (not 97).
- At k = 8: D(P137+∞) has 1.93M and D(P149+∞) 1.65M mono K8, ~7× better than random but useless.
- The largest Q_p with ω = 6 is p = 109, which gives only 221.

[`dead/mathon/dpaley.py`]

## 6. Rung cost and seed quality

- Ladder rung cost grew 5–6× per rung (241 → 244).
- **Seed quality dominates, by 5–10×.** Some K24x seeds extend far more easily than others.
- An extend-1000 proxy is a **null** seed screen: it ranks the 242 seeds opposite to their yield.
- One-row extensions near n ≈ 243 need hours of CDCL (one del64 instance: CaDiCaL 11,455 s). WalkSAT solves
  many-solution rows in seconds but stalls on isolated ones.

[raw `project_thirty_day_plan_nov2026.md`]

## 7. Verification culture (what kept results honest)

- **Every claimed zero is recounted by independent counters** ([`05-tools.md`](05-tools.md) §1).
- **Every kernel optimisation is checked against recorded output from the previous build:** end lines with memo
  counters, plus output md5s. Each check is mutation-tested.
  - December compress mutant: 394 → 3,102, 48 → **45**, 1,838 → **23**.
  - December guard-index mutant: 394 → 277.
  - Wrong kernels report *better* numbers.
- **Measure performance A/B alternating,** on the same input and seed, with a noise floor (skill
  `measuring-performance-changes`). Identical builds drift 1.5–5% between windows.

## 8. Mathon doubling in descendant form: one 140-vertex check per orbit (2026-12-05)

**Claim.** For a graph A on N points, the double D(A) = (A Ā; Ā A) on 2N vertices is (8,8)-good **if and only if
every descendant of A's two-graph is (7,7)-good.** The descendant at p is the graph Δ_p on the other N − 1 points
with Δ_p(x,y) = A(x,y) ⊕ A(p,x) ⊕ A(p,y).

**Proof.**
- The anti-twins (v,0) and (v,1) see every other vertex in opposite colours, so no mono clique holds both. A mono K8
  of D therefore picks 8 distinct points P, one copy of each.
- The colouring on those copies is A[P] switched by the points taken from copy 1. It is monochromatic exactly when
  all 56 triples of P have the same parity (P is *coherent*), and each coherent P gives exactly 2 mono K8. This
  matches the 11-28 count: D(222) had 10,450 = 2 × 5,225 mono K8.
- Every 4-set has an even number of odd triples. So when every triple through p is odd (or every one even), so is
  every triple of P. Hence a set P containing p is coherent exactly when P − p is a 7-clique or a 7-coclique of Δ_p.

**Known cases.**
- Paley(q) + ∞ has every descendant ≅ Paley(q). So the double is (k,k)-good when ω(Paley(q)) ≤ k − 2.
  - k = 7, q = 101: R(7,7) ≥ 205 (Mathon).
  - k = 9, q = 281: R(9,9) ≥ 565.
  - k = 8: needs ω ≤ 6, which stops at q = 109 and gives only R(8,8) > 220.
- So k = 8 is the open case. A two-graph on 141 points whose 141 descendants are all (7,7)-good would prove
  R(8,8) ≥ 283. Since R(7,7) ≥ 205, (7,7)-good graphs on 140 vertices are far from their limit; the hard part is
  making all 141 descendants good at once.

**So, computationally:**
- With a symmetry group, one check per orbit of points suffices: one descendant for Z141, two for a group of order
  140 plus ∞.
- Each check is K7/I7 on 140 vertices instead of K8 on 282, with lazy clauses of at most 28 literals.
- ~~The November D-level encoding re-found each coherent set about 2N times.~~ **Corrected 12-06** (§9): it did
  not. Translates of a clique fall in the same parts, so they give the same clause. D's red (or blue) neighbourhood
  of (0,0) *is* Δ_0, so D-level checks already work one descendant at a time. The gap was symmetry breaking.
- For odd-order groups every invariant two-graph contains an invariant graph (the cohomology with Z2 coefficients
  vanishes), so circulant A covers all of Z141. Even-order groups also allow twisted families, which nobody has
  screened.

## 9. Symmetry breaking was the missing factor in the exact family screens (2026-12-06)

**The observation.** perm_sat_up's family files can list symmetries (vertex permutations that map parts to parts).
Before 12-06 those were used only to copy clauses (`PERM_UP_IMAGES`, off by default). So no exact screen ever
searched just one member per symmetry orbit. In the doubled families the unused groups were:
- the multipliers or Aut(Γ);
- the swap of ∞'s copies;
- the colour swap (handled only by fixing part 0).

**The fix.** `PERM_UP_LEX=1` adds lex-leader clauses: at the first part where a colouring and its image differ, the
colouring is red. These are exact, valid with ties, and certifiable (`scripts/lexleader.py` rebuilds them in the
checker).

**What it bought on the first day:**
- Z101 + ∞ at k = 7 completes 26× faster: 7.1 s against 187 s.
- Two of the four open order-140 groups + ∞ closed in 62 s and 640 s, after 2-hour timeouts.

**Why so much.** A family whose group has G elements has up to 2G members per orbit, and CDCL without symmetry
breaking refutes each of them separately. Here 2G is 92–3,360.

**But not always (same day).** Lex also closed D10 × D14 + ∞ (4,520 s) and found Mathon's 220 at Z109 + ∞, which
the plain search had missed. Z140 + ∞, however, which the plain search closed in 4,182 s, ran past 4 h (~3 CPU-h) with
lex.
- **The small-group families look the most exposed.** Z140 + ∞ has the smallest group (48), and Z141 is close (46).
- **A plausible mechanism, not yet tested:** the lex clauses fix which member of each orbit counts. If CaDiCaL's
  heuristics would have refuted a different member quickly, they now have to work on that one.
- **Rule until the A/B (`results/repair/gspace/dcirc/lexab/`) says otherwise:** run important families both ways,
  with and without lex.

**Finding zeros is where lex matters most (12-06 15:03Z).** On the 70-part circulant family z281_h4_0, which hides
Paley(281), lex found the zero in 190 s, while plain had nothing after 3,600 s ([`results/circ-exact/README.md`](../experiments/symmetry-screens/circulants-near-282.md)).
- That is the same pattern as Mathon's zero at Z109 + ∞: plain missed it in 2 h and lex found it.
- The working explanation: lex removes all but one member of each symmetry orbit of non-solutions, so the search has
  far less ground to cover before it meets the solutions that remain.
- The slowdown on Z140 + ∞ is a closure on a small group (48 elements). There is less to prune, and the lex clauses
  still cost the solver time.
- **So the rule:** for any family large enough to hide a zero, run lex first. Keep plain runs only for small-group
  closures.
- **But not "minutes" everywhere (15:29Z).** Two 4 h lex runs on d109i (112 parts, with ties, 108 symmetries) did not
  reach Mathon's zero; they made 36.8M and 50.4M checks on the loaded M4. The earlier run found it within 63.9M
  checks. On the doubled families a zero can cost lex hours, so their timeouts say little.
- The same applies to earlier plain timeouts at 282+. The 14 open pass-4 families and the new 82–113-part pass 5
  run with lex (`results/recall-circulants/mult/lex4/`, `pass5/`).

**Which circulant families lex closes (12-06 18:10Z).** The multiplier group H decides it more than the part count.
- lex4 closed all seven |H| = 6 or 8 families that plain had left open at 600 s, from 47 to 77 parts (33 s to
  2,635 s). Pass 5's z297_h6_p82 (82 parts) closed in 15 s.
- All seven |H| = 4 families of 72–80 parts stayed open at 3,600 s, and pass 5's 83-part |H| = 4 families stayed
  open at 7,200 s.
- The part count alone does not explain it: z300_h8_1 closed at 77 parts while z289_h4_0 stayed open at 72. With
  |H| = 4 the lex group (the unit group modulo H) is also the largest. Why these families are harder is open.
- So the |H| = 4 band at 282–300 is the hard core of the circulant track (plan v4 C2). Closing it needs hours per
  family at least (`results/recall-circulants/mult/lex4b/`, 6 h each).

**Why it matters beyond the doubled families.** The coset families carry stabiliser symmetries too: the g288big
timeouts have 32 to over 4,096 each (4,096 is perm_sat_up's cap). Every earlier "timeout" in those screens is
therefore a candidate for a lex rerun.

**The descendant view (§8) is still the right way to think about these families.** But a descendant-level solver
would forbid exactly the same assignments as the D-level one (the same 28 difference variables per 8-set, 256
patterns). Its check would also use less of the symmetry than perm_sat_up's one edge per part. So it was not built
(plan v4 N1 ruling).


## 10. Many "different" families are one family, and the labelling changes the solve time (2026-12-07)

**The observation.** In long282, c282_1_135_m71 and g282_s6_21_1_m71 gave identical clause and check counts
(182,450 and 19,932,361). The solver is deterministic, so that is one problem under two labellings.

**How common.** `scripts/fam_iso.py` decides isomorphism: equal label-free invariants, then an explicit vertex map,
checked on every edge. The 56 families at 282–286 make only 22 classes:
- 18 long282 families are copies of a circulant family (pass 4/5);
- 16 are copies of another long282 family;
- the deduplication in `add.py` compared partitions only up to relabelling along an n-cycle, so it missed them.

Different presentations, for example a coset family on a non-cyclic group of order 2n and a circulant family with a
multiplier group, often give the same orbital partition up to relabelling.

**Labelling noise.** Copies of one family closed in 193, 206, 206 and 626 s (z285_h8_4's class), and in 1,700–3,244 s
(c282_1_135's class). So:
- **A solver comparison needs several relabelled copies per family.** One run per setting cannot resolve a change
  smaller than about 2×.
- **Restarting under a random relabelling is a free portfolio.** It is worth it only if the run time has a heavy tail.
  For the hard classes it does not seem to: every class that was run several times at 2 h was open every time.

**Not isomorphic despite equal invariants.** g285_s4_16_1_m59 is not z285_h8_4's class. So the 59-part family that is
open at 2 h is genuinely different from the easy 59-part one, not an unlucky labelling.

**Rules from now on:**
- **One run per class.** A copy's result is its representative's, through the map: φ maps cliques to cliques, so a
  K8-free colouring of one family transfers to the other.
- **The ledger lists classes.**
- **Every new queue is deduplicated by isomorphism first:** `add2.py` for long282, `dedupe_batches.py` for lex-rerun
  batches.

## 11. No regular two-graph can give a doubled colouring at 282–286 (2026-12-07)

A doubled colouring on 2N vertices comes from a two-graph on N points. For N = 141, 142 and 143 no nontrivial regular
two-graph exists:
- **141 and 143:** odd n allows neither the conference type (n ≡ 2 mod 4) nor the integral type (odd eigenvalues force n
  even);
- **142:** the conference type needs 141 to be a sum of two squares, which it is not. The integral pairs {3, −47} and
  {47, −3} give non-integer multiplicities (426/50 and 6674/50) from the trace condition.

So the regular two-graph route, Mathon-style, is empty at 282–286. Every two-graph Track N screens there is non-regular
by necessity. The first regular cases open at 288 ({11, −13}) and 292 (a conference matrix of order 146 is allowed).
A December deep-research report reached the same conclusion through R(4,8) ≤ 79; the multiplicity count needs no
Ramsey bound. Details: [`docs/2026-12-07-literature-update.md`](../docs/literature-update-2026-12-07.md) §3.

## 12. Cubes beat depth, if the split is deep enough and fixed (2026-12-07)

**The measurement** ([`results/cube-tree/README.md`](../experiments/wave-3/cube-trees.md)). c282_1_135_m71 (282 vertices, 71 parts) ran three ways at the same
time:

| arm | solving | with certificates |
|---|---|---|
| whole | 886 CPU-s | 2,073 CPU-s |
| 6-part split | 382–393 CPU-s | 769–779 CPU-s |

That is 2.3× less solving and 2.7× less in all. On k = 6 circulants (t103, t105) the split also helped: 0.56–0.65×.

**Why, as far as we can tell.** Each case fixes six parts, and the solver's search inside a case is much shallower.
The lazy K8 clauses a case needs are a small subset, and so are its proofs: 64 small LRAT proofs cost a third of one
large one.

**What does not work:**
- **Shallow splits:** a 2-part split on the largest parts put all the difficulty into one case ([`../../results/cubes-lex/`](../experiments/wave-3/lex-aware-splitting.md)).
- **Adaptive re-splitting from a short cap:** every case that hits the cap is wasted, and there are about as many
  of those as leaves, which made it 1.2–1.5× the whole run on small tests.

**So:** fix a split of 6–8 parts, chosen by clause frequency in an earlier certificate. Keep re-splitting only as a
fallback past a long cap.

**For doubled families, choose split parts by tie class.** Splitting on a part whose tie partner is already fixed
gives one empty child and one copy of the parent. A tree that did this descended to its depth limit.

## 13. Twisting needs a Sylow 2-subgroup that is neither cyclic nor elementary abelian (2026-12-07)

**The setting.** A G-invariant two-graph, with G semiregular and no fixed point, may hold no G-invariant graph in its
switching class.
- The obstruction lives in H¹(G, F₂^P/F₂) ≅ H²(G, F₂). The isomorphism holds because the action is free.
- It is realised by a central extension of G by the layer swap ι, acting on the double.
- An element squaring to ι contradicts the twin property, and one always exists if the class survives on a cyclic or
  elementary abelian Sylow 2-subgroup.

**At 282–286** every free G has Sylow order ≤ 2, so twisting is impossible there. Within 282–300 only 288 can twist.

**Brute force on every two-graph on ≤ 8 points:**
- C4 × C2 and Q8 have twisted classes;
- D8, C8, C2³ and every cyclic or multi-orbit case tried have none.

**The general lesson:** a cohomology class that dies on every cyclic subgroup is the only way to get a twisted
family. That test is cheap to run before building any new doubled family.

## 14. Lex cube trees close what whole runs cannot (2026-12-07)

**What happened.** Z141's doubled family at 282 resisted 38 h of whole runs (2 h, then 12 h lex, then 24 h plain).
A depth-14 lex cube tree closed it in 9.74 CPU-h, every leaf certified. Z142 and Z142 + ∞ closed in under 0.5
CPU-h each.

**The mechanism, from the samples.**
- **Splitting alone** cuts solving to about 0.4× (the 282 calibration).
- **Lex inside the cubes** then removes most cases outright. A cube whose fixed parts contradict the lex order dies
  before any K-clause: 10,922 of d141's 16,384. Lex leaves the live work in the corner where the leading parts are
  red.
- **Whole runs feel lex as a cost:** it made doubled cyclic families about 3× slower. The cost shows up in the
  search, and the pruning shows up only once the space is split.

**Where it stops.** Families with about 72 free bits are cheap. Those with 94–95 parts and few symmetries need
95–450 CPU-h (c282_1_5_m94, z282_h4_p95). Doubled families with 210–390 free bits have depth-14 cases past 30 min
each.

**The habit:** price a family by a two-phase random sample (under 1 CPU-h) before committing cores. Under lex the
live cases are rare, so the screen needs hundreds of cases and a short cap, followed by a long cap on the open ones.

## 15. A 10-case triage misses hard corners (2026-12-08)

y720_180-80-20_f2_a91 was priced at 0.6 CPU-h from 10 trivial sampled cubes. Its tree then met 12 depth-10 cases past
1 h each, which the re-split had to break down to depth 14.
- **The cause:** lex concentrates the real work in a small corner of the cube space (seen first in d141's sample, at
  98% in the 11xx prefixes). A small uniform sample usually misses it.
- **The rule:** triage ranks families but does not budget them. Keep the re-split safety net on every tree, and
  expect cheap estimates to be low.

## 16. Restriction and base families: closures that cost nothing, and a way to close many at once (2026-12-08)

- **Restriction.** Suppose every generator of a family fixes its last d vertices. Deleting them maps each colouring
  to one invariant under the restricted generators, and K8-freeness survives.
  - So if the restricted generators are exactly a certified family's, the bigger family is closed. Wave 3's `_f{f}`
    siblings are the standard case.
  - It closed **602 open families at 283–300, 87 of them at 283–284**, with no solver time
    (`scripts/implied_closures.py --all`).
  - **The lesson:** a closure at n also closes its fixed-point extensions at n+1, n+2, … The screens had counted each
    n separately and never used this.
- **Base families.** A wave-3 family is the multiplier-subgroup slice <t, μ_a> of the pure Z_N family <t> on the same
  copies. The generator never emitted that family, because it skips the trivial subgroup and most have more than
  160 parts.
  - The base contains every slice, and by restriction its fixed-point extensions too.
  - **The 1,906 open wave-3 families at 282–286 lie on 135 (N, sizes) groups**, and the 72 with a base at 282 cover
    1,473 of them.
  - A base has a few more parts than its largest member (often 207 against 197–199), so pricing it decides whether
    one run can replace dozens.
- **Containment between slices** (<b> ⊆ <a> means Fam(a) ⊆ Fam(b)) gave no free closures. The closed slices are the
  smaller families, and the containment runs the other way.

## 17. The re-split cap, not the depth, set the cost of the wave-3 member trees (2026-12-08)

- **What we saw.** Across the 8 depth-10 member trees run at cap 3,600 s, 73% of the solve CPU went to 15 cases that
  hit the wall cap, at about 1,500 CPU-s each under 2.5× oversubscription. Their 54 re-split children (2 more parts,
  chosen by the case's own clause counts) took 108 CPU-s in all.
- **The A/B, a91 at cap 120:** 0.292 against 5.693 CPU-h (19.5×), 1,066 leaves against 1,063, and FAMILY
  CERTIFIED BY TREE. Small leaves also certify fast (about 2 min against about 27 min for a49's heavy leaf).
- **Not universal.** z282_h4_p95's cubes each hold 50–500 CPU-s of genuine work. At cap 30, 10 known cubes
  fragmented to depth 20 and cost more than in the sample.
  - **The rule:** cap low where the case costs are heavy-tailed (most cases instant, a few enormous); cap high where
    every case is moderately hard. A short sample with re-splits tells which.
- **A latent limit:** `--max-nodes` defaulted to 4,096, below a depth-14 tree's 16,384 cases, so treef.sh trees
  could never re-split. A capped case would have ended OPEN. Pass `--max-nodes 65536`.
- **What it changes:** every triage price taken at a long cap or without re-splits (wave-3 members, base families)
  overstates heavy-tailed families. The 412 "lower-bound" wave-3 members are being rerun at cap 120 to find out by
  how much.

## 18. The lex group was missing the relative translations, and the hard members are hard (2026-12-08)

- **The missing symmetries.** For Z_N on several copies, shifting one copy against the others normalises the
  translation group. With a multiplier it still maps a member's parts to parts for many shifts.
  - Every part-preserving vertex permutation is a genuine symmetry of the K8 problem on the family.
  - The generator had offered lex only the uniform multipliers and the fixed-point swaps. For a85 the true group is
    1,344, not 48.
- **Measured:** on 32 hard cubes, cap 30 with lex 256 of the enlarged group cost 3.0× less than cap 120 with the old
  48. Lex over all 1,344 was worse, since more lex clauses slow every case.
- **Hardness is uniform for the lower-bound members.** a85 splits about 54% of its depth-10 roots in every id block,
  not just a red corner. Triage counted each hard depth-14 cube at 30 s, while its true cost with fragments is about
  270 CPU-s. So the "lower bounds" were roughly 10× too low.
- **Base families fragment** (children split again by half, to depth 20), unlike the members' capped cases in a91.
- **The general lesson:** before scaling a solver run over hundreds of families, A/B the knobs (cap, symmetries, lex
  limit) on the same hard cubes. Each of today's three A/Bs moved the cost by 2–20×.

## 19. Certification can cost as much as the solve (2026-12-09)

`check_perm_cert_cube.py` rebuilds each leaf's clause set and re-solves it with cadical to get an LRAT proof. For
cheap leaves that is seconds. For c282_1_5_m94's 16,384 leaves (142 CPU-h of solving) it is 10–90 CPU-s per leaf,
about 20 h on the M1's 5 lanes. **Budget expensive trees at about 2× their solve.** The fix is a proof emitted during
the solve itself.

## 20. Where the member-tree CPU goes, and three levers not worth pulling (2026-12-10)

These numbers come from the 53 wave-3 tree logs at cap 30 (203 CPU-h of solving) and the 20 closures timed end to
end. The scripts are in [`results/cube-tree/a3/analysis/`](../experiments/wave-3/cube-tree-cost.md).

- **53% of solve CPU (108 h) goes to capped attempts, which are then split.**
  - Most of it is at depths 12–14, where only 62–66% of cubes close within the cap, against 87% at the root depth 10.
  - These attempts are not wasted: the split parts come from the attempt's own K8-clauses (`--order clauses`).
- **Clause count looks like a predictor, but it is circular.**
  - It separates capped from closed cubes at AUC 0.96–0.99 (median per family and depth).
  - But `clauses` counts the K8-clauses the solver generates lazily, and those grow with run time, so the count is
    unknown before the attempt.
  - Check any predictor read from a solver log for this.
- **The cap is wall-clock.**
  - About 40 CPU-bound processes share 16 cores, so a capped attempt burns 11.5 CPU-s, not 30.
  - The effective cap rises when lanes free up (for example when z282_h4_p95 ends).
- **A lower cap is not a clear win.**
  - At depths 12–14, 12–19% of closures need between a 20 s and a 30 s cap, and 24–32% need more than 15 s.
  - The estimated net gain at cap 20 is at most 5%, inside the noise. That agrees with the 12-08 A/Bs: the cost curve
    is flat near 30.
- **Certification is 21% of runner wall time** (11–29% per family).
  - Per leaf it costs 1.1 CPU-s: cadical 56%, the Python clause rebuild 34% and lrat-check 10%.
  - **Proofs emitted during the solve** could recover at most 1.27×, and only if the CNF stays independent of the
    solver. Today the checker rebuilds every clause from its 8 vertices, so a solver bug cannot forge a certificate.
  - **A faster Python rebuild** would save 3–5%.
  - So §19's "proof during the solve" pays mainly on trees of expensive leaves like c282, where certification is
    about 0.85× the solve.
  - **Correction (12-10 04Z): a solver-emitted proof would not cost the checker its independence.**
    - The checker would still build the CNF from each certificate line's 8 vertices and verify the proof against it.
      The proof is untrusted data.
    - The obstacle is the format. The external propagator adds clauses mid-search, so plain LRAT clause IDs do not
      line up with the checker's CNF. FRAT, which declares each original clause, would.
- **Preload** (children start from the parent's clauses) measured 0.96× on 12-07; at most about 10% is savable.
- **Conclusion: the member-tree engine is near a local optimum.** The levers that moved cost by 2–20× were
  structural: symmetries, isomorphism dedupe and restriction. That is where to look next.

## 21. Zero-finding depends on the solver configuration, and the two configurations are complementary (2026-12-10)

- **The Paley(281) control** (z281_h4_0 in three labellings, lex 256): CaDiCaL's `sat` configuration found the zero
  in 0.2–0.6 CPU-s every time. The default took 1.3 s and 106 s, and missed it entirely within 900 s on r2.
- **Five circulant controls at 180–217** (results/recall-circulants/mult): both configurations found every zero.
  Default was the faster one here, 0.00–2.35 s against `sat`'s 0.01–24 s (z180_h4_2: 0.35 s against 24 s).
- **So neither configuration dominates at finding zeros.** The time depends on the instance and the labelling, and a
  family searched only with one configuration has a blind spot. Paley-r2 sat in default's.
- **Gate 2's solver A/B measured only refutation speed,** on families that are UNSAT. Its `unsat` arm lost the Paley
  control, and `sat` was never an arm.
- **Closing:** default is better on easy cubes (`sat` is 1.30× slower and lost 4 of 40). `sat` is slightly better on
  hard ones (12 against 9 closed, 0.86× the time). Certification is unaffected: every UNSAT leaf is re-proved
  independently.
- **The lesson:** test zero-finding with positive controls separately from closing speed, and search open families with
  a portfolio. Every family that only timed out was searched with the default, so it gets a short `sat` sweep
  ([`results/zerosweep/`](../experiments/wave-3/zero-sweep.md)).
- **A side effect:** two depth-40 cubes of y168_a83, open at 900 s three times under default, were refuted under `sat`
  in 12–13 s. Stubborn cubes deserve a `sat` attempt before a person is called.

## 22. Renting compute for the solver: what predicts value, and what breaks (2026-12-11)

- **Cinebench does not predict this solver; measure per thread.** M4 lanes per box lane, all lanes busy:
  - 9995WX: 1.04;
  - 9900X: 0.86, 0.71 or 0.68, depending on the host;
  - dual 9654: 0.49 pinned to full cores (0.82 unpinned on an idle slice);
  - dual 7B12: 0.16;
  - dual Xeon E5-2686 v4: 0.07.

  The two Zen 5 boxes differed 2x per Cinebench point.
- **Big hosts hit a cliff above ~100 concurrent solver processes.** A dual 9654 and a dual 7B12, Zen 4 + DDR5 and
  Zen 2 + DDR4, both peak near 96 lanes at ~50 M4-equivalents and halve at full load. The cause is unknown (open
  questions). Run such hosts at ~96 lanes.
  - **Likely cause: starved memory** (diagnosis 12-12, $0.037).
    - The dual 7B12 exposes 8 NUMA nodes but holds memory on only a few: node 0 0 MB, node 1 64 GB, nodes 2–3 0 MB.
      Most cores reach memory across the fabric through a fraction of the channels.
    - The kernel's share of solve CPU was only 3–7%, and certificates written to RAM changed nothing.
    - Low RAM per thread (126 GB for 256–384 threads) is the listing-level warning sign.
    - Vast containers cannot bind memory (`set_mempolicy` is not permitted), so a per-node fix would have to rely on CPU
      pinning and first-touch placement.
  - **Confirmed 12-12** ($0.462): the same dual 9654 CPU with 503 GB (2 nodes, ~257 GB each) did not collapse.
    - 74.5 / 111.7 / 109.7 M4-eq at 96 / 192 / 368 lanes, against 53 / 24 / 21 with 126 GB.
    - Scaling stops at one lane per physical core. SMT adds nothing at full load, so the solver is memory-bound.
    - **The cliff is memory population, not sockets.**
- **Parked trees close fast on rented lanes because the M4 over-splits.** Its 30-s cap is wall time, and its
  oversubscribed lanes give a timed-out cube only ~12 s of CPU. Closed run-2 trees needed 2.7–4.5 CPU-h on Vast after
  12 on the M4.
- **Read outcomes from primary evidence, never from a status line you did not verify.** Three bugs had the same root:
  - `drive.sh` logged `exit $?` after a `$(date)` substitution, so every tree "exited 0";
  - `finish_tree.sh` matched pulls by time of day, which breaks across midnight;
  - Vast reports `cur_state` = `intended_status` = "stopped" while an image is still loading. Our guard took it as
    outbid and killed healthy boxes, including one whose "unwinnable bid" was then wrongly reported.

  The fixes read each tree's own log, compare epochs and check `actual_status`.
- **Short gates on big hosts measure the startup crush.** Stagger starts and discard a warm-up. A 60-s gate on 368
  lanes read 0.04, partly from the crush, while the sweep's steady state at full load read 0.057.
- **The market moves by availability, not price.** Friday 12-11 morning had 2,615 rentable offers; Friday evening had
  1,429 (−45%). No host changed its price, but the cheap boxes were taken.
- **Memory population, not sockets, sets a big host's speed, and RAM is the only listed proxy (12-12).**
  - Four whole big hosts fit one rule: a host runs cleanly up to ~24 solver lanes per populated memory channel
    and collapses past it.
    - Starved: a dual 9654 and a dual 7B12, each with 126 GB (≈ 4 channels), peaked at 96 lanes.
    - Fed: a dual 9654 with 503 GB and a 9995WX with 251 GB ran 23 lanes per channel without collapse.
  - Throughput per channel is not a constant (7 to 24 M4-eq), so the rule caps lanes, not throughput.
  - Vast lists RAM but not channels. RAM / 32 GB estimates them; a 2-s sysfs read after boot gives the truth.
    Vast's `machine_id` is stable, so a machine measured once is known for good.
- **A pooled per-model factor hid the memory system.** The 7B12's only whole-host rows came from one starved
  machine. Pooled, they priced every 7B12 at 0.103 per thread. Leaving out rows measured past their own knee turns a
  confident wrong number into an honest "starved-only".
- **The RAM-based channel estimate is ambiguous by 2x, in both directions (12-12).** A dual 9K84 with 251 GB
  (estimated 8 channels by RAM / 32 GB) ran 288 lanes cleanly and 368 at 86% of its best: most likely 16 GB sticks
  and 16 channels. The two 126 GB hosts were the opposite case. So rank by the estimate, gate on the node check, and
  trust a lane sweep over both.
- **Second confirmation of section 21 (12-12):** y168_168-56-56_f2_a83 kept 52 cubes open through two default reopens at
  cap 900. reopener2's `sat` step (depth 46) closed them all in 5.5 h, and the tree is fully certified (6,235 leaves).
  The complementarity of the two configurations now rests on two trees, not one.
- **A cube tree's remaining cost is set by its frontier split rate, not by its pending share (12-13).**
  - With 4 children per split, a frontier that splits 25% of its pieces is critical: each pending piece then costs
    `cost / (1 − 4p)` in expectation.
  - Examples: the parked tree with 9% of its pieces pending was the least finishable (infinite estimate), and one
    with 18% pending was among the cheapest (2.4 CPU-h, split rate 9%).
  - Of 34 parked trees, 24 had infinite estimates.
- **A floor that ignores splits is safe for parking early (12-13).**
  - The rule: pending pieces × 0.8 × the mean CPU of closed pieces, compared with the budget left.
  - Replayed over all 182 lex trees, it never parks a tree that closed within the 12 CPU-h budget, and saves 3.7 CPU-h
    per parked tree.
  - Bolder rules buy little more and defer real closures:
    - counting one split generation: 4 deferred;
    - using the model estimate: 18 deferred.
  - Replay in node-id order is the approximation that makes this testable from saved state alone.
- **A finite estimate can be one depth too early (12-13).**
  - y210_210-70_f2_a41's frontier split rate rose from 20% at depth 16 to 37% at depth 18.
  - So a resume or extension is a bet that has to be re-checked as the frontier moves. That is rule R4.
- **The frontier estimate is well calibrated where it is used (12-14).** At the 12 CPU-h resume decision, replayed
  over 19 trees that closed later:
  - 13 of 17 finite estimates were within 2× (median error 1.22×);
  - "infinite" marked trees that needed 13–26 CPU-h more.
  - Extrapolating a fitted depth trend was far worse (median 1.88×, with 10^5× blow-ups).
  - Lesson: persistence beats extrapolation for this kind of branching cost.
- **A fixed throughput bar is biased when the queue is ordered by difficulty (12-18).**
  - The 282 queue serves the easiest families first, so work keeps getting harder: the M4 worker trial's families
    needed a median 30.8 CPU-h by triage estimate, the baseline's 26.2.
  - Completed subtrees per hour swung from 381 to 2,367 between single hours at the same CPU.
  - CPU per timeout (23.7 vs 18.5 s) measured the change itself and held every hour.
  - Lesson: compare within triage bands, or alternate settings on the same trees, and prefer the mechanism measure
    for the decision.
- **Under lex, relabelling a cube changes the question (12-18).**
  - Lex keeps one representative per symmetry orbit, and which one depends on the labelling. A relabelled family is
    still the same family. A relabelled cube (fixed parts) is not the same cube: it intersects a different set of
    representatives.
  - In the P3 smoke test a relabelled copy of a stalled piece closed in 0.2 s while the original timed out.
  - To restart a cube, keep the labelling and change the solver's random seed. CaDiCaL's randec and shuffle with a
    seed did this, and the seeded proofs passed `check_perm_cert_cube.py` ([`results/ptests-20261218/`](../experiments/wave-3/parked-tree-tests.md)).
- **A timed-out cube is usually unlucky, not hard: retry it once with a new seed before splitting (12-18/19).**
  - P3: of 19 stalled pieces the default search could not close at 30 CPU-s, 14 closed under at least one of 8
    seeds (85 of 152 seeded runs, median 13.2 CPU-s). The same deterministic search fails the same way again; a seed is
    a fresh draw from a heavy-tailed run-time distribution.
  - Tree test (one seeded retry at the same cap, then split), against a CPU-capped arm on the same two trees, both
    complete and 5%-sample checked: 3.01 vs 5.83 solve CPU-h (−48%, speed-adjusted) and 2.59 vs 3.39 (−24%). The timed-out
    first attempts of retried cases were about a third of the retry arm's CPU (`retry_cpu`, 1.94 of 6.12 h; the
    reruns' own CPU is in `cpu`, so any CPU total must add both). Splits fell from 414 to 62 (−85%), and whole subtrees went
    with them. Against the old production setting (wall-clock cap, run at another time, so raw only) the saving is −47% and −25%.
  - Production switched 12-19 03:10Z. Lesson: before splitting work that timed out, ask whether a restart is cheaper
    than the split; with heavy tails it usually is, and the saving compounds down the tree.
- **A CPU-time cap alone is a modest gain; most of the win was the retry (12-19).**
  - P2's CPU-capped arm against its wall-capped arm on y720: 5.83 vs 6.79 solve CPU-h (−14%); against production
    6.59 (−12%). On y840, cap 3.39 vs production 3.53 (−4%); the wall arm was still running at 03:20Z.
  - So at ~20 busy lanes the wall cap was costing ~4–14%, and the retry rule saves a further 24–48% (speed-adjusted)
    on top of the CPU cap.
- **Separate base mix from a machine change before crediting the change (12-19).** The M1's check rate rose 30%
  (8.88 → 11.58 solve-s per wall-s) after a reaper stopped a core-spinning macOS daemon, but cores busy checking rose
  only 2% (5.51 → 5.61). Later bases simply cost less to check per solve-s (0.62 → 0.48). Measure the resource
  (CPU delivered), not the output, when the queue's difficulty changes underneath.
- **Very cheap interruptible ARM boxes are worth running unattended when everything is resumable (12-19).** GB10s at
  $0.03/h all-in (Korea, bid ~$0.024) delivered ~23 M4-lane-equivalents. Two outbids in the first 2 h each cost
  ≤ 5 min of work because trees checkpoint at every case and the home copy is the truth. Four parked 282 trees closed
  in the first ~2 h for $0.089 (~2 cents per closure), all 5%-sample checked at home.
- **Match the full verdict string, never "CERTIFIED" (12-19, outside review).** A passing 5% sample check prints
  "SAMPLE CHECK: … CERTIFIED WITHIN UNITS"; only a full check prints "FAMILY CERTIFIED BY TREE". Two summarizers matched
  the bare word and reported sample-checked trees as certified, and the claim spread into the plan and the note before
  a reviewer read the logs. `ledger_cubes.py` was always right because it matches the full phrase.
- **A retried node's CPU is `cpu` + `retry_cpu` (12-19).** `retry_cpu` is the timed-out earlier attempts; any tool
  that sums `cpu` alone undercounts retry-rule trees by about a third.
- **A certificate's existence is not its completeness (12-19).** A solver killed mid-case leaves a truncated
  certificate at the final path. Any merge or skip logic that asks "is there a file?" must ask "does it end with
  `end complete`?" instead. gb10q asked the first question and lost 59 box certificates behind stale M4 ones; a 5%
  sample caught it only on 2 of the 13 trees it touched. Audit every leaf's end line after any merge from elsewhere;
  it costs seconds for 90k leaves.
- **A guard that stops a runner needs something watching for the stop (12-19).** The M1's free-disk guard did its
  job at 04:58Z and the M1 then idled 7 h. Size the check's disk need (decompressed copy + jobs × the largest leaf's
  temporary proof) before starting a base on a small disk, and alert on any runner exit.

### A background compressor protects only what is running at that moment (12-19)

`compress_sampled.py` skips a tree while some process names it. A job that walks several trees in turn (the repair)
leaves each one unnamed between its steps, so the 6-hourly pass gzipped a181 between its gunzip and its check, and
gzipped a127 before the final one-by-one pass. Nothing was lost; the checks just could not read the files. A step
that reads certificates later should check decompressed copies (as `repair_recheck.py` does) or hold the tree.

## 23. A whole-family `sat` solve refutes families that the cube trees park; seeds break `sat` zero finding (2026-12-20)

- **The hunt:** all 259 open wave-3 families at 282; solver 20261218S, `sat`, lex 256, 300 CPU-s cap, unseeded.
  - Result: 0 zeros and **13 refuted**, all CERTIFIED ([`results/zerohunt-20261220/`](../experiments/wave-3/whole-family-passes.md)).
  - Seven were parked cube trees with 7.0–24.5 CPU-h each (73.1 in all). `sat` refuted each in 190–300 CPU-s.
  - Per closure: 1.6 CPU-h of hunt (21.4 / 13), against ≥ 7 CPU-h already spent and lost by each parked tree.
  - This extends §21's side effect from cubes to whole families: the default configuration that runs every cube tree
    has families it cannot close in tens of CPU-hours, and `sat` closes some of them whole in minutes.
- **The cap set the count.** No completion came below 190 CPU-s; the 13 are spread over 190–300. More would very
  likely fall at a longer cap.
- **Practice.** Before a family takes more tree budget (a tier pass), give it a whole-family `sat` attempt. Mark a
  refutation in `ytrees.tsv` as soon as it lands (code `C`, pending), not only after certification.
- **Seeds hurt `sat` zero finding.** `PERM_UP_SEED` turns on CaDiCaL's random decisions and shuffles.
  - On the Paley(281) control: unseeded 0.1–0.4 s in all three labellings; seed 1 found r0 in 6.9 s and missed r1
    and r2 within 300 CPU-s.
  - For a different search path, relabel the family instead: relabellings stay fast unseeded.
  - Production's seeded retry (`--retry-seeds 1`) is fine for closing empty cubes. But a cube that only timed out
    under its seeded retry was searched weakly for zeros.
- **The cap curve so far (run2, same day): it keeps paying.** At 1,200 CPU-s, 18 of the 241 families still open
  were refuted (7.5%, against 5.0% at 300 s), at 4.3 CPU-h each. None came below 340 s or between 1,109 and 1,200 s.
  Of the 31 refutations in the first two passes, 18 were parked trees that had spent 191 CPU-h without closing.
  - The M1's last 8 fresh trees took ~115 CPU-h per (sampled) closure. So per closure the passes are about 30×
    cheaper than the trees at the current frontier, and the plan now runs them first (plan §5 A0).
  - The refuted families cluster by type, and no type recurs between run1 (140-105-35, 140-84-56, 140-80-60, 140-112-28, 140-60-40-40)
    and run2 (160-120, 168-112, 155-124, 155-93-31, 155-62-62). Within a type the clause count tracks the solve time.
  - Still to learn: the 3,600 s pass (run3-m1 and run4, 12-20/21), and whether the same ladder pays at 283–286.
  - Cost of a pass to the search: none for zeros. `sat` unseeded is the strongest zero finder we have measured (the
    Paley control in under 1 s), and 500 solves found none. **But see §24: that control has 70 parts, and the same settings
    miss known zeros at 120 parts and more.**
- **M4 lanes (lane sweep, same day):** throughput is flat across 14, 18 and 22 lanes (21.8, 22.2 and 21.8 delivered
  M4 lanes). The box saturates by 14, so lanes beyond that buy nothing; 18 stays.

## 24. Zero finding fails somewhere between 70 and 120 parts, so a timeout above that proves little (2026-12-21)

- **The test.** Families that contain a Paley colouring on 240–281 vertices, with the pass settings (`sat`, lex 256,
  unseeded, 300 CPU-s): circulants of Z241, Z257 and Z281 with multiplier groups of order 2–8, and two copies of
  Z120, Z128 and Z140 with and without the fixed point.
  - 30–70 parts: found in 5 of 6, each in 0.02–2.2 s. Missed: z241x1_m177 (60 parts).
  - 120–282 parts: found in 0 of 9.
  - Default configuration, and either configuration without lex: also missed, on three of them (60, 120, 128 parts).
- **What it changes.** The earlier control, z281_h4_0, has 70 parts, on the easy side of this line. The open 282 families
  have 102–200 parts, and 185 of the 217 have 120 or more. So "no zeros in N solves" there says little about a rare zero. Refutations and certificates stand.
- **What it does not show.** Paley is close to the only zero in its family. A family with many zeros could still give one
  up quickly: y148_148-37_a75 (111 parts, 185 vertices) did in 14 CPU-s, and y120_120-40-20_a61 (140 parts, 180 vertices) within 300. Whether a longer limit helps is untested.
- **The lesson:** a positive control must match the size of the search space it vouches for, not only the order.

## 25. A family and its fixed-point extensions are about equally hard (2026-12-21)

- run6 at 283–284 (1,200 CPU-s): 19 refuted among the 102 families whose 282 parent a cube tree had already refuted, 0 among
  the other 383 (127.7 CPU-h). run7 (3,600 CPU-s) by 12-22 00:45Z: 3 of 25 against 0 of 79.
- Restriction makes the 282 parent's refutation cover its extensions, so those 19 repeated work already done. Nine of
  the 19 were f4 families, and the f3 sibling of every one fell too.
- **Practice:** leave out any family whose parent is solved, sampled or not, and run f3 before f4.

## 26. Solves settle in seconds or hardly at all (2026-12-22)

- Below 282, of the first 119 families that got an answer (300 CPU-s limit), 118 did so within 60 s and 94 within 1 s.
  The share that timed out rises with the number of parts: 8% up to 100, 43% at 101–150, 71% at 151–224.
- At 282–286 each fourfold increase of the limit settled about 4% of what was left (run5 → run6 → run7).
- So a limit two or three times longer changes little. Only a much longer one, or another method, could.
- **Confirmed on the whole census (12-22):** 57,413 of 60,839 families of up to 100 parts were settled within 60 CPU-s, and about 96% of the answers took under a second. Of the 3,426 timeouts,
  given five times as long, 538 were settled (16%). 77 of those held a colouring, all below 200 vertices, so a timeout can hide one.

## 27. Rule out a smaller family, and every larger one that contains it falls (2026-12-23)

- **Claim.** Restriction works for any union of orbits, not only for fixed points. We had used the special case (§16) for two weeks before we saw the general one.
- **Evidence.** 17 open families fell at once to smaller ones that the test below 282 had already settled. `y200_200_a149` (1 CPU-hour) then ruled out 10, `y200_200_a151` (3.4) 12, `y420_140-60_a349` (4.8) 8 and `y280_140-56_a69` (44) 6.
  [`../../results/orbit-restriction-20261223/README.md`](../experiments/wave-3/orbit-restriction.md).
- **Fewer parts beat fewer points.** A single circle has 60–95 parts where the 282 family around it has 120–200.
- **Split deep at once.** At depth 14, 15–20 of 20 cases of the single circles close in 30 s, against 0–4 for open families at 282. At depth 10, none of the real cases closed in either. So a pilot
  at one depth can hide the difference. Sample several depths before judging a tree (compare §12).
- **Whole solves say nothing about trees.** The same families gave no answer in an hour each (0 of 34).
- **Look for structure in the results we already have.** The first 17 closures cost nothing: the proofs were a day old.

## 28. A new seed beats more time, and the first search should be random too (2026-12-29)

- **Claim.** On the cases of our trees, the solver's fixed search is a poor first choice. Two random searches of 30 CPU-seconds cost 0.36 of the CPU of a fixed one followed by a random one (95% 0.25–0.46; 0.30 with other seeds) in three families, and 0.83 in a fourth.
- **Evidence.** 56 untried cases of three families, whole subtrees. Of 28 cases that had failed twice, other seeds closed 23, and 17 of those had also failed a fixed search of 360 CPU-seconds. [`../../results/r7-20261226/D/README.md`](../experiments/unfiled/r7-20261226-D.md).
- **We had the evidence for eleven days.** Since the retry came in on December 18, the random search had closed 52–83% of what the fixed one missed, at every depth. That was in the trees' own files. We read it as "the retry helps" and never asked why the fixed search came first.
- **Run the baseline twice.** The gain showed up as "noise" between two runs of the same split rule with different seeds, 369 against 86 CPU-seconds.
- **Test the family you are about to change.** The first three families suggested a third of the cost everywhere. The M1's family, tested only after its switch, gave 0.83.
- **Not shown:** that this holds for whole families, or for families far from these four.
