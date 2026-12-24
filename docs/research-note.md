# Searching for R(8,8) ≥ 283: certified negative results for structured colourings, the rigidity of Paley(281), and a 246-vertex (8,8)-good colouring

[Home](../README.md) · [Results and evidence](../RESULTS.md) · [Status](../STATUS.md) · [References](references.md) · [Glossary](glossary.md)

**Living draft, updated 2026-12-22.** No new bound is claimed. [Results and evidence](../RESULTS.md) gives the exact scope and proof
level of every claim in one table. Wave 3 totals come from the [ledgers](../ledgers/README.md) and are dated on the
[status page](../STATUS.md).

## Abstract

The diagonal Ramsey number R(8,8) has been known to satisfy 282 ≤ R(8,8) since 1972, from the Paley colouring of
K281. We looked for a 2-colouring of K282 with no monochromatic K8, which would prove R(8,8) ≥ 283. We did not find one.

**What we report:**
- **Paley(281) has no one-vertex extension.** The quadratic-residue row is the only K8-free completion of Paley(281) minus a
  vertex. All 1,182 symmetry-reduced cases are refuted and their coverage is checked. The symmetric cases have checked DRAT
  proofs. The unrestricted case does not yet.
- **Structured families near 282 are empty wherever we could decide them.** About 4.47 million families of colourings on 282 or more
  vertices, invariant under a prescribed group, are refuted with independently checked LRAT proofs. They include Cayley,
  circulant, coset, primitive, cyclotomic and SL(2,q) families. About 110,000 ran out of time.
- **No two-graph on 141–143 points with a cyclic automorphism that is regular on all points, or on all but one, has a K8-free double**
  (282–286 vertices). No nontrivial regular two-graph exists on those numbers of points at all.
- **Wave 3 at 282–286** (Z_N on copies of unequal sizes, 2,674 families): **1,607 are closed**:
  - 797 certified directly;
  - 232 by lex cube trees;
  - 578 by restriction (deleting fixed points, or whole orbits, maps a family into a certified one).
  - 117 more are certified by lex cube trees on a 5% sample of their proofs, with coverage checked in full. They are
    listed apart from the closed families.
- **A K8-free colouring of K246** that is not an induced subgraph of Paley(281), grown from Mathon's (7,7) colouring.
  We do not know of a larger one.
- **K8-free circulants on 217 and 218 vertices,** orders where the published cyclic tables list none.
- **On method:** symmetry breaking decides whether such families can be settled, and a timeout says little. Our solver misses
  known zeros in every test family of 120 or more parts.

## 1. The question

- **The bounds:** 282 ≤ R(8,8) ≤ 1518. The lower bound is Paley(281) (Burling–Reyner, 1972, as recorded in Radziszowski's survey DS1).
  The upper bound is Angeltveit–McKay's unpublished one, listed in DS1 revision 18, Table Ib. Table Ia prints 1870 (Mackey, 1994).
- **A witness for R(8,8) ≥ 283** is a 2-colouring of the edges of K_n, for some n ≥ 282, with no monochromatic K8.
  Deleting vertices then gives K282.
- **Why structured families.** There are 2^39621 colourings of K282, which rules out an unstructured exhaustive search. The diagonal records since 1989 all
  came from near-misses: a structured colouring with very few orbits of bad cliques, then deletion and repair.
- **Local search does not close the gap.** Seven months of it on K282, and exact optimisation of single rows, stopped at 24,927 monochromatic
  K8 (§3.5).

## 2. Methods

**2.1 Families.** A family is the orbit partition of a permutation group G on n points: the edges fall into m parts, the G-orbits.
A colouring of the family gives each part one colour, so the family has 2^m colourings, all G-invariant. We covered:
- Cayley colourings (G regular), circulants (G cyclic), and circulants also fixed by a multiplier subgroup;
- coset actions with small point stabilisers, primitive groups of degree 282–400, and almost simple imprimitive actions;
- prescribed intransitive groups: equal copies of a cyclic group (Z141 × 2, Z94 × 3, Z47 × 6, Z71 × 4), and copies of unequal sizes
  (wave 3);
- doubled two-graph families (§2.6), and SL(2,q) homogeneous spaces.

**2.2 The solver** (`perm_sat_up`) is CaDiCaL with an IPASIR-UP propagator and one Boolean variable per part. It checks for
monochromatic K8 on partial assignments and adds the matching clause when one appears. A run finds a zero, refutes the family, or
reaches its limit without deciding.

**2.3 Symmetry breaking.** The symmetries of a family are the vertex permutations that map parts to parts. Lex-leader clauses keep one
colouring per orbit of these symmetries and of the colour swap, using at most 256 group elements. Cube splits keep the
lex clauses in every case, which is sound because each orbit's lex-least member lies in exactly one case.

**2.4 Certification.**
- The solver writes its lazy clauses to a certificate. An independent Python checker recomputes the parts from the generators,
  checks that every clause is a genuine K8 constraint, rebuilds the lex clauses, and checks that every symmetry it uses maps parts to
  parts. CaDiCaL then produces an LRAT proof that the clause set is unsatisfiable, and `lrat-check` verifies it.
- **Split families** are certified case by case, and the cases must partition the colourings of the parts they fix. That
  partition check was tested against brute force.
- **Since 2026-12-12 cube trees are checked on a random 5% of their leaves,** seeded by the family's name, together with the full partition check. We call these
  “certified (5% sample)” and always say so. All 91 trees that were sampled and later checked in full passed, about 263,000 proofs.
- Corrupted certificates and false symmetries are tested to be rejected.
- Some cases were solved on rented machines. Every certificate came home and was checked there.

**2.5 Recounting colourings.** The project uses four independent counters: the repair engine's own (Rust), a Bron–Kerbosch
census, a Python counter and a C counter. The records were recounted on two machines ([`results/verification-pack/README.md`](../ledgers/verification-pack.md)). A fifth, [public
program](../scripts/count_k8.py) reproduces every published count.

**2.6 Doubled families and the descendant criterion.** A two-graph on N points defines a colouring of K_{2N} by Mathon-style doubling.
The double has no monochromatic K8 exactly when every descendant of the two-graph is (7,7)-good. So two-graphs on 141–143 points with a
prescribed automorphism group are screened through one check per orbit ([`results/repair/gspace/dcirc/README.md`](../experiments/doubled-families/doubled-circulants.md)).

**2.7 Isomorphism.** Families built from different groups or presentations are often isomorphic: a vertex bijection maps the parts of
one onto the parts of the other. We decide this with a label-free invariant and an explicit vertex map, checked on every edge
([`results/long282/iso/README.md`](../experiments/wave-3/isomorphism-classes.md)).

## 3. Results

### 3.1 Paley(281) is rigid

| Statement | Evidence | Certified |
|---|---|---|
| The quadratic-residue row is the **unique** K8-free completion of Paley(281) minus a vertex. Hence **Paley(281) has no one-vertex extension** to a K8-free K282, and no K8-free K282 contains Paley(281) − v | All 1,182 symmetry-reduced cubes UNSAT (260 core-hours, CaDiCaL and Kissat), plus an exhaustiveness check of the cube set ([`2026-10-10-completion-uniqueness.md`](../experiments/paley-281/2026-10-10-completion-uniqueness.md)) | The symmetric cases (every residue subgroup of order h ≥ 2) by DRAT. The full h = 1 case not yet |
| Any other K8-free colouring of K281 differs from Paley(281) in **at least 19 edges** | A MIP lower bound by implicit hitting sets ([`2026-10-11-paley-neighbourhood.md`](../experiments/paley-281/2026-10-11-neighbourhood.md)) | No |
| Completion uniqueness of Paley(p) − 0 holds for p = 5, 13, 17, 29, 37, 53, 73, 89, 97, 101 and 109, and fails for 41, 61 and 113 | A SAT ladder | No |

A heuristic search by Kejriwal (arXiv 2612.04412 §6.2) also found no extension; its best left about 34,600 conflicts. Exact windowed
searches (about 1.1 million windows of up to 128 edges) found no improving move around Paley(281), or around a best K282
colouring of the time.

### 3.2 Structured families at 282 vertices and above

“No zeros” means none found in the stated search. Timeouts leave open cases.

| Family class | What was screened | Outcome |
|---|---|---|
| **Cayley colourings, orders 282–300** | The 1,170 groups of order 282–300, colourings invariant under an automorphism with at most 26 orbit-parts: 22.8 billion unions enumerated exhaustively, the enumerator cross-checked against brute force. An exact enumeration, not an LRAT proof ([`2026-10-13-cayley-screen.md`](../experiments/symmetry-screens/2026-10-13-cayley-screen.md)) | Empty. At order 281 the only zero is Paley(281) |
| **Cayley colourings, orders 301–400** (except 384; 20,169 groups) | Up to 40 parts: 50,529 families, all CERTIFIED. 41–60 parts: 180,471 of 180,668. 61–80: 363,491 of 364,011. 81–100: 121,635 of 133,843 ([`results/cayley-301-400/README.md`](../experiments/symmetry-screens/cayley-301-400.md)) | No zeros; 12,925 timeouts |
| **Prescribed automorphism groups and coset actions** | Bicirculants and their relatives with multipliers; symmetric sub-families of every timeout, 1,701,659 of 1,717,584 CERTIFIED; primitive groups of degree 282–400; coset actions with point stabiliser of order 2–7 on 282–300 points; almost simple imprimitive actions ([`2026-10-26-prescribed-automorphism-screen.md`](../experiments/symmetry-screens/2026-10-26-prescribed-automorphisms.md)) | No zero at 282 or above. The sub-family pass recovered Paley(281) as a positive control |
| **Coset families on 288 points** | 816,067 sub-families: 802,581 CERTIFIED at once, 9,352 more in a lex rerun and one in a [later sweep](../experiments/wave-3/zero-sweep.md) ([`results/coset-families/README.md`](../experiments/symmetry-screens/coset-families.md)) | No zeros; 4,133 timeouts |
| **Circulants with a multiplier group of order ≥ 4,** n = 282–300 | 187 families (6–113 parts), with H generated by −1 and up to two more units. **161 certified directly**, including two with 73 parts after 3.3 h and 4.9 h. Of the other 26 (all \|H\| = 4, 72–113 parts), z282_h4_p95 has since been certified on a 5% sample ([`results/recall-circulants/mult/README.md`](../experiments/symmetry-screens/multiplier-circulants.md)) | No zeros |
| **Long runs at 282–286** | The families of up to 100 parts left open by the lex reruns: 48 names, 14 new isomorphism classes. 8 classes are CERTIFIED closed: 6 after runs of up to 2 h, and g285_s4_16_1_m59 and g282_s6_18_1_m94 after 8 h. c282_1_5_m94, open after 24 h, was CERTIFIED BY CUBE TREE (16,384 leaves, 142 CPU-h), and g282_s2_6_1_m94 on a 5% sample ([`results/long282/README.md`](../experiments/wave-3/long-runs.md)) | No zeros |
| **Wave 3 at 282–286** (Z_N on copies of unequal sizes, 61–200 parts; [`results/perm-screen/wave3-lex-282/README.md`](../experiments/wave-3/first-pass-30s.md)) | 2,674 families, all distinct up to 20 copies at 286. Closed so far:<br>• 640 CERTIFIED by a 30 s lex first pass;<br>• 37 more at 282 by a 300 s pass, and 2 at 286 in the [zero sweep](../experiments/wave-3/zero-sweep.md);<br>• 34 more at 282 and 52 at 283–286 by [whole-family `sat` solves](../experiments/wave-3/whole-family-passes.md) on December 20 and 21, and the rest of the direct proofs by the 3,600 s pass now running;<br>• 232 more at 282 by lex cube trees ([full tree ledger](../ledgers/cube-tree-closures.tsv));<br>• 578 **by restriction**: deleting fixed points, or whole orbits, maps the family into a CERTIFIED family on fewer vertices, and a K8-free colouring would stay K8-free ([ledger](../ledgers/implied-fixedpoint-all.tsv)).<br>So 1,607 are closed, 117 are certified on a 5% sample, and 950 are open (194 at 282). Their base Z_N families, each of which contains every member on its copies, break into too many cases and were set aside | No zeros |
| **Fields** | Cyclotomic colourings of GF(q), q a prime power 283–512: 50 of 54 CERTIFIED empty. GF(17²) and GF(19²), two families each, are open ([`results/field-screen/open6/README.md`](../experiments/symmetry-screens/field-families.md)). A partial batch at 513–1024 gave six checked refutations in 218 inputs. Kejriwal's independent sweep (arXiv 2612.04412 §6.1, orders up to 1024) finds nothing past Paley(281) for (8,8), and we settled the 346 graphs it left undecided at 282+: each holds an explicit monochromatic K8 ([`results/kejriwal-undecided/README.md`](../experiments/symmetry-screens/kejriwal-undecided-graphs.md)) | No zeros |
| **Doubled two-graph families at 282–286** | CERTIFIED empty: **all 11 groups of order 140 plus a fixed point (282)**; Z70 on two orbits + ∞ (282); Z71 × 2 (284) and Z71 × 2 + ∞ (286); D142 (284) and D142 + ∞ (286); and, by lex cube trees of 16,384 leaves each, **Z141 (282), Z141 + ∞ (284), Z142 (284), Z142 + ∞ (286) and Z143 (286)**, in 0.35–9.7 CPU-h each after 28–38 h of whole runs had left all five open. Several multi-orbit families remain open ([`results/repair/gspace/dcirc/README.md`](../experiments/doubled-families/doubled-circulants.md)) | No zeros |
| **SL(2,q) homogeneous spaces**, (F_q² ∖ 0)/H with −1 ∉ H, at 288, 320, 336 and 360 | 8–18 parts each; brute-force positive control at small q ([`results/sl2/README.md`](../experiments/symmetry-screens/sl2-spaces.md)) | All four CERTIFIED empty |

Three theoretical results complement the screens:
- **Automorphisms** ([`results/automorphism-theorem/README.md`](../experiments/symmetry-screens/automorphism-theorem.md)). No K8-free colouring of K282 has an automorphism of
  prime order 97 or 149–241. The proof uses Ramsey upper bounds alone.
- **Regular two-graphs** ([`2026-12-07-literature-update.md`](literature-update-2026-12-07.md) §3). No nontrivial regular two-graph exists on 141, 142
  or 143 points, so doubling a regular two-graph gives nothing at 282–286. For odd n neither the conference type nor the integral type can
  occur. At 142 the conference type needs 141 to be a sum of two squares, which it is not, and both integral eigenvalue pairs, {3, −47} and
  {47, −3}, give non-integer multiplicities.
- **No twisted doubles at 282–286** ([`results/x2-twisted/README.md`](../experiments/doubled-families/twisted-doubles.md)). When G has even order and no fixed point, a switching class can be G-invariant
  without holding a G-invariant graph (it is “twisted”). If a Sylow 2-subgroup of G, acting semiregularly, is cyclic or elementary abelian, there is no
  twisted class. *Sketch:* a twisted class lifts to a central extension of G by the layer swap ι; an element squaring to ι
  contradicts the double's twin property, and such an element always exists when the class survives on a cyclic or
  elementary abelian Sylow 2-subgroup. Groups acting freely on 141–143 points have Sylow 2-subgroups of order at most 2. Brute force on
  every two-graph on up to 8 points confirms the statement and its converse. Within 282–300, only 288 can carry twisted families.

### 3.3 Below the frontier: K8-free circulants on 217 and 218 vertices

The multiplier screen found K8-free circulants on 217 vertices (five times, which turn out to be one colouring up to
isomorphism and colour swap) and on 218 vertices (one). The published cyclic tables (Kuznetsov, arXiv 1505.07186)
list none at 207–219. Both are fixed by a multiplier group: at 217 of order 18, at 218 of order 54.
Their distance sets are [here](../data/circulants-217-218.md). They do not raise any bound.

### 3.4 A K8-free colouring of K246

- **The core** is c204 = D(P(101) + ∞), the Mathon double of Paley(101) plus a point, on 204 vertices. It has no
  monochromatic K7.
- **The ladder:** adding one vertex at a time (a copy of an existing vertex, then exact local repair) reached K244.
  An exact ILP for the anti-twin pair ∞0/∞1 then gave **K246** on 2026-11-29. It has 0 monochromatic K8 on four counters on two machines
  ([file](../data/k246.txt)). The best K247 has 14.
- **Why it stalls.** Many low states hold a rigid monochromatic K7 that no cheap move breaks. And each kind of added vertex is capped, at about
  35–40 in all against the 78 needed to reach 282 ([`journal/03-insights.md`](../journal/03-insights.md) §3–4).
- **We know of no larger (8,8)-good colouring** other than Paley(281) and its induced subgraphs. The published
  record outside Paley is in the 220–221 range. No source tracks this category, so “that we know of” is the claim.

### 3.5 Near-misses at 282

The best colouring of K282 we found has **24,927 monochromatic K8**: Paley(281) plus one row invariant under a multiplier group of order 14
([file](../data/k282-best-24927.txt)). It is the best possible with that symmetry, by exhaustive enumeration ([`2026-10-30-symmetric-row-record.md`](../experiments/paley-281/2026-10-30-record-24927.md)). A two-day distributed local search from it, kicks, and windowed exact
MaxSAT never went below it. Structured near-misses elsewhere are far worse; the best Cayley colouring on GF(343) has 7.67 million.

## 4. Observations on method

The [lessons](../journal/03-insights.md) give each of these in full, with its data.

- **Symmetry breaking decides whether zeros are found at all.** In the 70-part circulant family z281_h4_0, lex found Paley(281) in 190 s, where the
  plain search found nothing in 3,600 s. It found Mathon's colouring at 220 where the plain search failed in 2 h.
- **A timeout is weak evidence of emptiness.** We gave the solver families known to contain a Paley colouring on 240–281 vertices. Within 300 CPU-s it
  found the colouring in 5 of 6 families of 30–70 parts, each in about 2 s or less, and in none of nine families of 120–282 parts
  ([controls](../experiments/below-282.md)). Of the 217 families open at 282 on December 22, 185 had 120 parts or more.
- **Cubes beat longer runs, if the split is deep enough and keeps the lex clauses.** At 282, a family split into 64 cases cost 0.37× a whole run,
  certification included. Families that had resisted 28–38 h of whole runs fell in 0.35–9.7 CPU-h.
- **Use every symmetry.** Adding the shifts of one copy against another cut the cost of hard cases 3×.
- **Many differently presented families are isomorphic, and the labelling alone changes solve times by up to 6.4×.** Of 48 families at 282–286 built from different groups, 34 were
  copies. Compare solvers over relabelled copies.
- **Restriction gives closures for free:** about 1,500 families at 283–300 follow from certified ones with fewer fixed points. Those extensions are also about as
  hard as their parents, so solving them separately mostly repeats known work.
- **Restriction works for whole orbits too.** Proving a family empty on some of the orbits rules out every family that contains it. One tree of 1 CPU-h on a single orbit of 200 points ruled out ten open
  families ([report](../experiments/wave-3/orbit-restriction.md)).
- **Restart a stalled case before splitting it.** One retry with a new seed cut the CPU of two whole trees by 48% and 24%. Random seeds have the opposite effect when looking for zeros.
- **Whole-family solves with CaDiCaL's `sat` configuration refute families that cube trees stall on,** but the return falls fast: 1.6, 4.3 and 73 CPU-h per
  refutation at limits of 300, 1,200 and 3,600 s at 282.
- **Certification can cost as much as the solve,** since each leaf is solved again to produce its LRAT proof.

## 5. What could be wrong

- **The solver and the checker have the same authors.** The checker trusts nothing the solver wrote, and the final steps use third-party programs
  (CaDiCaL, `lrat-check`), but both start from the same family definitions. An error there would give a correct proof of the wrong statement. The
  wave 3 definitions are [public with their generator](../data/families/README.md) for that reason.
- **Most proof files no longer exist, and the rest are not public.** The large screens (Cayley, coset, sub-families, and wave 3's first two passes) deleted each
  proof once the checker had passed it. The verdicts, inputs and solver binaries are kept, so the proofs can be made again: 100 of 100
  random families from the Cayley screen at orders 301–400 gave the same refutation and a proof that verified (2026-12-22). The proofs of the case trees and the
  later whole-family passes are kept. Until others have them, they can check the colourings and rebuild the wave 3 families, but not replay the refutations.
- **A 5% sample can miss a bad leaf.** A single wrong leaf in a tree would escape it 95% of the time. The case for these trees rests on the solver's record:
  no failure in about 263,000 proofs checked in full.
- **The unrestricted Paley case is computed, not certified.** Two well-known solvers refuted its cases, 840 and 344 of them, with only 2 solved by both.
- **The family lists are not complete.** Wave 3 keeps orbit sizes of at least 20 with pairwise greatest common divisors of at least 20, at most four fixed points, and an estimated
  160 parts or fewer. That is a cut made for cost, not a proof that the rest are empty.
- **Counts are by name.** Some families appear more than once under different names, and sub-families are counted alongside their parents.

## 6. What remains open

- **At 282–286:**
  - wave 3 at 282–286: 950 of 2,674 families are open (194 at exactly 282); 117 more are certified on a 5% sample.
  - the hardest circulants with \|H\| = 4 and 79–113 parts, and a few Cayley and coset families with 59–95 parts;
  - doubled families with several orbits (210–390 free bits), priced at 242 CPU-h or more each;
  - GF(17²) at 289 and GF(19²) at 361;
  - full circulant families, which are out of reach: lex did not even recover Paley(281) in the full Z281 family in 6 h.
- **Whether larger families like wave 3 have K8-free colourings between 188 and 281 vertices.** With at most 100 parts, 2,181 of 60,839 families on 140–281 vertices have one, the
  largest on 196; above 196, the solver refuted 47,158 (proofs checked for a random 5% of the families) and 2,048 had no answer. In a sample of 3,644 larger families, 7 have one (180–187 vertices) and 2,032
  timed out ([report](../experiments/below-282.md)).
- **Not screened at all:** distance (Toeplitz) colourings, where the colour depends only on \|i − j\|; and colourings with little or no
  symmetry, which are almost all of them.

## 7. Checking the claims

- **The colourings** are in [data/](../data/README.md), with checksums, and [a short program](../scripts/count_k8.py) recounts each in seconds.
- **The ledgers** list every wave 3 family and every cube tree with its evidence. `python3 scripts/status.py --check` verifies the
  totals against them.
- **Reproducing a closure:** the family files are fully specified by their generators, and the checker recomputes
  everything from them, so a certificate can be checked without trusting the solver that produced it. Certificates that were kept (§5) are available on request.

## Provenance

The work described here ran on an M4 Max and an M1 from June to December 2026, and from December 11 also on
[rented machines](../experiments/solver-and-machines/README.md), whose results were checked at home. The code, runs and
write-up were produced with AI coding agents working under the project owner's direction: Anthropic's Claude, and
OpenAI's Codex.
