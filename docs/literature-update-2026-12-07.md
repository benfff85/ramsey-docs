# Literature update, December 2026: a deep-research report checked against these docs (2026-12-07)

> **Finished** · 2026-12-01 to 2026-12-07 · [Reading guide](README.md) · [Home](../README.md)
>
> **In short:** Dated literature check (12-07) of a deep-research report: bounds still 282 ≤ R(8,8) ≤ 1518, no diagonal gain; Kejriwal's sweep and undecided graphs found no (8,8)-good graph at 282+.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

**Source.** On 12-07 the owner supplied a deep-research report on the R(8,8) lower bound, written against these public docs
("R8_8 lower bound: December 2026 status, missing literature and SAT search leads"). This page keeps what was new to
the docs and adds our own checks.

**Tags:**
- **[checked]:** verified here;
- **[confirmed]:** the source was found (for example an arXiv listing);
- **[reported]:** from the report only, not yet verified;
- **[in our notes]:** already in the private research notes (`results/research-2026-11-28/`), and public only from now.

## 1. Status

- **The bounds are unchanged: 282 ≤ R(8,8) ≤ 1518.** No claim of R(8,8) ≥ 283, or of R(6,6) ≥ 103, anywhere as of
  12-06. [reported; consistent with our scans of 06-25, 10-19 and 11-28]
- **The attribution of 1518 needs correcting.** [reported; re-check against the PDF]
  - In DS1 rev. 18, Table Ia's upper entry for R(8,8) is still **1870** (Mackey's 1994 thesis).
  - **1518** appears only in Table Ib, "better but unpublished upper bounds (2024)", credited to Angeltveit–McKay.
  - So cite it as "1518 (Angeltveit–McKay, unpublished; DS1 rev. 18 Table Ib)", not as a paper.
  - Our June notes had read Table Ib as 1532 (2019); the 2024 update is presumably what moved it to 1518.
- **Revision 18 has two printings.** [confirmed]
  - RIT's copy is dated 6 January 2026 (148 pp).
  - The EJC copy is dated 24 April 2026 (149 pp, 1,066 references). These docs cite the April printing.
- **Forums:** nothing on MathOverflow, Math StackExchange, Reddit or Hacker News. [reported]

## 2. New items from 2026

| item | what | why it matters here | tag |
|---|---|---|---|
| Tatarevic, [arXiv 2608.06531](https://arxiv.org/abs/2608.06531) (Aug) | R(k+1,s+1) ≥ R(k,s) + 2k + 2s for 5 ≤ k ≤ s, Lean-checked and AI-assisted; R(12,12) ≥ 1641 | For (8,8) it gives only 205 + 28 = 233. Its clone-and-switch "connector" vertices resemble our ladder's one-vertex extensions | in our notes |
| Przybocki, Mackey, Heule and Subercaseaux, [arXiv 2604.21187](https://arxiv.org/abs/2604.21187) (Apr) | Doubly saturated Ramsey graphs: flipping any one edge creates a forbidden clique. About 75% of prime-order Paley graphs are doubly saturated; the smallest doubly saturated (8,8)-good Paley graph is p = 137 | The same rigidity we measured for Paley(281), in weaker form. Our results (completion uniqueness, windowed MaxSAT locks of up to 128 edges) are stronger statements | confirmed |
| Kejriwal, arXiv 2612.04412 (1 Dec), "Small Ramsey Numbers in Lean" | Lean 4 proofs of the small values, including R(3,6) = 18 with no computer search. Kernel-checked witnesses up to 58 vertices, compiled checks up to 173. §6 records experiments that improved no bound. Literature check repeated 30 Nov. **Read in full 12-07, §2.1 below** | An independent, differently built confirmation that cyclotomic and small-multiplier circulant graphs up to order 1024 give nothing past Paley(281) for (8,8). His heuristic one-vertex extension of Paley(281) is weaker than our exact result | **confirmed** (the owner supplied the PDF 12-07) |
| Leaps in Bounds, PR #35 (2 Nov) | A Paley(281) certificate for R(8,8) ≥ 282 (about 10 s in their checker) | An independent public check of the witness | reported |
| The AlphaEvolve repository | New off-diagonal claims: R(3,17) ≥ 93, R(4,15) ≥ 163, R(4,16) ≥ 174, R(4,18) ≥ 209, R(4,19) ≥ 219, R(4,20) ≥ 237, R(4,21) ≥ 244 | Still no diagonal result for k ≥ 5. Not peer reviewed | reported |
| Epoch AI, FrontierMath: Open Problems, "The Ramsey Number R(6,6)" (pilot, Jan) | An AI benchmark task: submit a K6-free colouring of K_n for some n ≥ 102. Unsolved | AI labs are being tested on our proxy problem: watch it for the first diagonal movement | reported |
| GitHub | chrispbsmolen/ramsey-witnesses rechecks Paley(101) and Paley(281). ste-al/ramsey-zero rediscovers R(6,6) ≥ 102. **ErvinXie/ramsey55** (Lean, R(5,5)): none of McKay's 656 (5,5)-graphs on 42 vertices extends by a vertex. Petebacher/ramsey-r9-17 claims R(9,17) ≥ 1413 from a Paley(281) double cover | ramsey55 is the R(5,5) analogue of our theorem that Paley(281) − v completes only to Paley(281) | reported |

Also reported, of low value here:
- 2026 diagonal work is asymptotic only;
- SqueezeBench (arXiv 2610.13461) lags the literature on Ramsey problems;
- Wouters et al. (J. Stat. Mech. 2022) is not competitive with our near-miss tooling;
- the connectivity and Hamiltonicity of critical graphs (DS1 2.3(m)–(n)) matter only if R(8,8) = 283.

### 2.1 Kejriwal's paper against our work (read 12-07)

**The paper.** M. Kejriwal, "Small Ramsey Numbers in Lean", arXiv 2612.04412, dated 1 December 2026. The code, data
and raw outputs are at github.com/mayankkejriwal/small-ramsey-lean (commit 8b95565). It states that "No result in this
paper is a new bound on any Ramsey number", and that its Lean work and drafting were done with Claude (Anthropic).

**What bears on R(8,8):**
- **§6.1, a sweep of algebraic graphs on orders 5–1024: 149,773 graphs.** For each, exact clique and independence
  numbers, compared with the survey's bounds.
  - **(i) Finite fields:** x ~ y when x − y lies in a union of cosets of the d-th powers, d ≤ 12 (Paley included). That
    is our cyclotomic field screen, at up to d = 12.
  - **(ii) Circulants on composite orders** whose connection set is invariant under a multiplier group with at most 10
    orbits. Our multiplier screen covers 6–140 parts, but only at 171–300; his covers only ≤ 10 orbits, but up to 1024.
  - **For (8,8) the only hit is a tie at 282, Paley(281).**
  - 324 graphs (all cells) were left undecided at his node limit of 3×10^7. A partial re-run at 10^9 resolved 9, all
    ties in other cells.
  - **So he independently confirms, with a different method, that these families give no (8,8)-good graph on 282 or
    more vertices.** The confirmation is modulo his undecided graphs.
- **§6.2, one-vertex extensions of record-tying graphs** (WalkSAT, 4 minutes per graph).
  - A new vertex with neighbourhood X extends the graph exactly when X contains no maximum clique and meets every
    maximum independent set. Each violated constraint is a monochromatic K8 through the new vertex, which is exactly
    what our record counts.
  - **His best extension of the 281-vertex record graph left about 34,600 violated constraints.** Our best, Paley(281)
    plus a symmetric row, has **24,927** ([`data/k282-best-24927.txt`](../data/k282-best-24927.txt)).
  - He notes that "a complete method (an exact solver, or a symmetric ansatz for X) was not tried". **Our
    completion-uniqueness result is that complete method:** Paley(281) has no one-vertex extension at all
    ([`2026-10-10-completion-uniqueness.md`](../experiments/paley-281/2026-10-10-completion-uniqueness.md); the h = 1 case is not yet DRAT-certified).
- **The limits of formal verification (§5, §7).**
  - The Lean kernel checks witnesses up to about 50 vertices; it is limited by memory, with more than 36 GB at 60
    vertices.
  - Compiled evaluation reaches about 170 vertices in hours. Graphs on 500 or more vertices are out of reach of his
    method.
  - So a Lean-checked K282 witness would need new pruning. Our standard of evidence is independent counters plus LRAT
    for closures ([`2026-12-07-note-r88-draft.md`](research-note.md) §2).
- **The literature check:** his searches of Lean, Isabelle, Coq and HOL were repeated on 30 November 2026, and the
  Leaps in Bounds entries on 1 December. It is the freshest independent confirmation that no formal or verified R(8,8)
  result has appeared.
- **Not relevant to (8,8):**
  - random sphere graphs and the R(3,10) annealing (orders ≤ 100);
  - Hermitian unital graphs for R(4,k);
  - the probabilistic edge-counting constraints;
  - the corollary R(7,16) ≥ 633.

**The follow-up, done 12-07 ([`results/kejriwal-undecided/README.md`](../experiments/symmetry-screens/kejriwal-undecided-graphs.md)): none of his undecided graphs is (8,8)-good.**
- His two runs list 347 distinct undecided graphs, 346 of them of order ≥ 282.
- We rebuilt each from its tag with our own code, which matches his exact clique numbers on 12 of 12 sampled tags.
- In every one of the 346 we found an explicit monochromatic K8, verified pair by pair (55 CPU-seconds).
- So his sweep contains no (8,8)-good graph on 282+ vertices, with no exception left.
- Our multiplier screen covers the 6–10-part circulants at 282–300 (pass 4: all closed); his sweep covers the 1–5-part
  ones and orders up to 1024.

## 3. No nontrivial regular two-graph exists on 141, 142 or 143 points [checked]

This matters because a K8-free colouring of K_{2N} built by doubling (Mathon's construction, our D(A) criterion) comes
from a two-graph on N points. N = 141, 142 and 143 give 282, 284 and 286.

**The proof.** Take a nontrivial regular two-graph on n points. Its Seidel matrix S has two eigenvalues ρ1 > ρ2, with
ρ1ρ2 = 1 − n (from the diagonal of S²).
- **Conference type** (ρ1 = −ρ2 = √(n−1)): this needs n ≡ 2 (mod 4) and n − 1 a sum of two squares.
  - 141 and 143 are odd, so they fail the first condition.
  - At 142, n − 1 = 141 = 3 · 47 is not a sum of two squares (3 and 47 are ≡ 3 mod 4, each to an odd power).
- **Integral type:** ρ1 and ρ2 are odd integers, so 1 − n is odd and n is even. That excludes 141 and 143.
  - At 142, the odd pairs with product −141 are {3, −47} and {47, −3}; the pairs with ±1 are the trivial two-graphs.
  - The trace of S is 0, so the multiplicities satisfy m1ρ1 + m2ρ2 = 0 with m1 + m2 = 142.
  - For {47, −3} that gives m1 = 426/50, and for {3, −47} m1 = 6674/50. Neither is an integer.

So no such two-graph exists.

**How we checked it:** a short enumeration over n = 138–149 of both types with the multiplicity condition. It also
shows:
- n = 144 (doubles at 288) admits {11, −13} with multiplicities 78 and 66;
- n = 148 (296) admits {7, −21};
- n = 146 (292) allows a conference matrix, since 145 = 12² + 1².

**What it closes.** The regular-two-graph branch is empty at 282–286. Only non-regular two-graphs remain there, which
is what Track N screens (G-invariant two-graphs on 141–143 points). No compute had gone to regular two-graphs; this
records why that branch needs none.

**The report's argument.** It reached the same conclusion through the descendant SRG(141, 48, 1, 24): λ = 1 makes it
K4-free, so by R(4,8) ≤ 79 it has an independent 8-set. That also holds, and even the Erdős–Szekeres bound
R(4,8) ≤ C(10,3) = 120 suffices. The multiplicity count above shows that this SRG's two-graph cannot exist at all.

## 4. A new family lead (X3): distance (Toeplitz) colourings

- **What they are** (Harborth and Krause, "Distance Ramsey numbers", Util. Math. 70, 2006): the colour of edge ij depends
  only on |i − j|, with no wrap-around. DS1 calls this slightly more general than circulants: every circulant is a
  distance colouring with c(d) = c(N − d). Kuznetsov used them for prefix-growing enumeration. [reported; the
  definition is standard]
- **Not covered by any of our screens at 282+.** A distance family is not, in general, the orbit partition of a group,
  so neither the Cayley, coset nor permutation-family screens contain it. [checked against our screen definitions]
- **Size at 282.**
  - It has 281 free bits.
  - Its only symmetry, the reflection i → N − 1 − i, fixes every distance, so lex gains nothing.
  - It is larger than the full circulant family (141 bits at 282), which is out of reach: lex did not even recover
    Paley(281) from the full Z281 family in 6 h ([`results/circ-exact/`](../experiments/symmetry-screens/circulants-near-282.md)).
  - So no exhaustive closure. At most a time-boxed zero hunt. [checked]
- **Prefix growth is cheap per step.**
  - Extending a distance colouring by one vertex adds exactly one new bit, the colour of the new largest distance.
    The new vertex's other edges reuse distances already coloured.
  - So Kuznetsov's method is a depth-first search over binary sequences, with a K8 check at each step.
  - Extending Paley(281) itself is ruled out: by the 10-10 completion-uniqueness result
    ([`2026-10-10-completion-uniqueness.md`](../experiments/paley-281/2026-10-10-completion-uniqueness.md)), Paley(281) has no one-vertex extension of any kind. Its h = 1 case is not
    yet DRAT-certified. [checked against our docs]
- **Encoding.** perm_sat_up's parts are group orbits, and distance classes are not. It would need explicit part lists
  (a small code change) or ties over single edges (39,621 variables tied into 281 classes).
- **Priority:** an optional exploration item (X3) for weeks 3–4, as a zero hunt only. Ask Kuznetsov first whether his
  data cover it (`2026-12-07-outreach-options.md`).

## 5. Methods

- **Dynamic symmetry handling.**
  - The candidates:
    - SAT Modulo Symmetries (Kirchweger and Szeider, CP 2021; ACM TOCL 2024) checks lex-minimality of partial
      assignments during search, adding clauses only when needed;
    - symmetric explanation learning (Devriendt, Bogaerts and Bruynooghe, SAT 2017);
    - static breaking with generator-level clauses: satsuma (Anders, Brenner and Rattan, SAT 2024; JAIR 2026; about
      13% below Kissat alone in PAR2, as reported) and BreakID.
  - Our 11-28 notes judged these "not worth it for finding the witness". That was before lex became part of every run
    (12-06). Now a lazy lex-min propagator inside perm_sat_up's IPASIR-UP propagator is a real candidate: it would
    check the orbit-symmetry group lazily instead of adding every lex clause up front. [in our notes, now
    re-ranked]
  - **A correction to the report's premise.** Our lex clauses do not outnumber the lazy K8 clauses 100:1. Measured:
    - a 71-part long282 closure: about 4,600 lex clauses against 182,000 lazy;
    - bi-D142: about 212,000 lex and tie clauses against 285,000 lazy;
    - semi47x3 at 12 h: 465,000 lex against 1.07M lazy.

    So the lever is real but smaller than claimed. Track S's LEX_MAX and LEX_LEN arms measure part of it: LEX_LEN = 16
    ran at 0.85× the base's CPU on the first pairs. [checked]
- **A cube-and-conquer protocol to copy.** Li, Duggan, Bright and Ganesh (IJCAI 2025; arXiv 2502.06055, in our notes)
  did R(3,9) by cube-and-conquer:
  - CaDiCaL simplified each cube;
  - a cube whose proof grew too large was re-split;
  - every DRAT proof was certified, and so was the completeness of the partition.

  This matches our A3 calibration ([`results/cubes-lex/`](../experiments/wave-3/lex-aware-splitting.md)): fixed splits are unbalanced, so re-split the hard cases.
  [in our notes]
- **Cubing strategies:** AlphaMapleSAT (arXiv 2401.13770, Monte Carlo tree search cubing) and "Smart Cubing for Graph
  Search" (arXiv 2501.17201). [reported]
- **Cremer's operators** (section crossover, max-clique edge loss) are already in our notes. They are for near-misses
  under about 1,000 mono K8, far below our structured near-misses (24,927 and up).

## 6. What to watch

- Epoch's R(6,6) open problem;
- the AlphaEvolve repository;
- Leaps in Bounds.

## 7. What changed in these docs

- **The bound's attribution** is corrected in the journal README and the literature scan.
- **Regular two-graphs on 141–143 points** are closed on paper (§3).
- **Distance colourings** are an optional exploration lead, X3 (§4).
- **Track S and A3 follow-ups:**
  - a satsuma or BreakID generator-only test, then possibly a lazy lex-min propagator;
  - adaptive re-splitting in the style of Li et al. for the cube runs.
- **Outreach** (`2026-12-07-outreach-options.md`): Kuznetsov would also be asked about distance colourings.
