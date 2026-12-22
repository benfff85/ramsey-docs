# R(8,8) literature scan and frontier bounds

> **Finished** · 2026-06-23 to 2026-12-07 · [Working notes, 2026](README.md) · [Home](../../README.md)
>
> **In short:** Literature record: 282 <= R(8,8) <= 1518, with 282 from Paley(281), unbeaten for decades. Circulants 282-286 swept empty, and the generalized-Paley, cyclotomic and order-282 Cayley leads all closed.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

Authoritative R(8,8) literature, scanned 2026-06-23/25 (Radziszowski *Small Ramsey Numbers* DS1.16 2021 = `combinatorics.org/files/Surveys/ds1/ds1v16-2021.pdf` + Wikipedia cross-check). **Why:** to confirm whether Paley(281)+1 is the best-known base before spending more compute on campaign 10.

- **Bounds: 282 ≤ R(8,8) ≤ 1518** (Wikipedia 2025; survey Table Ia upper 1870 [2017], Table Ib 1532 [Angeltveit–McKay 2019]). The lower bound **282 is the world record and has NOT been improved in decades** (verified through 2025).
- **The 282 lower bound IS Paley(281).** Survey item 2.3.j: *"if the quadratic-residues Paley graph Q_p of prime order p=4t+1 contains no K_k, then R(k,k) ≥ p+1."* p=281 (prime, ≡1 mod 4), Paley(281) is K8-free → R(8,8) ≥ 282. Credited to Shearer [She2/She4 clique-number data] / Mathon [Mat]. **Campaign 10's base graph IS the record construction**, not an approximation.
- **Why 282 is a structural ceiling for the Paley route:** an R(8,8)≥283 proof needs a 282-vertex K8-free 2-coloring; the Paley route needs prime p=282 (not prime), and the next prime ≡1 mod 4 is 293 whose Paley graph almost certainly contains a K8 (that's exactly why 281 is the max). So the known construction cannot reach a 282-vertex witness.
- **Circulants already exhausted by the community:** computer searches for circulant colorings in the 282–286 range found no improvement (Exoo–Tatarevic line) — independently matches our own `construction_search.rs` (direct 282-circulant floors ~1M).
- **Recent (2022–2025) work doesn't touch it:** Campos–Griffiths–Morris–Sahasrabudhe 2023 / Ma–Shen 2025 exponential improvements are asymptotic / upper-bound; 2024 Mathon-type & k-th-power Paley-**digraph** papers (arXiv 2408.04067, 2311.02135) improve **multicolor/directed** Ramsey numbers, not 2-color diagonal R(8,8).
- **Frontier of construction research** (only credible novelty path; all long shots): generalized / k-th-power-residue Paley graphs ([LocMc], [WSLX2] "generalized generalized Paley"), Cayley graphs on non-cyclic groups (Exoo [Ex16], explicitly non-cyclic), Mathon-type constructions.

**Attribution (reconciled):** the NUMBER 282 is credited to **Burling & Reyner 1972** ("Some Lower Bounds of the Ramsey Numbers n(k,k)"; survey Table Ia code [BurR]; cross-checked at leapsinbounds.org/constants/ramsey-8-8), realized by the order-281 quadratic-residue (Paley) cyclic graph; Shearer [She2/She4] / Mathon [Mat] later systematized the Paley clique-number computations. Unbeaten ~50 years.

**Scan coverage (2026-06-25):** Wolfram/MathWorld gives NO R(8,8) bounds — it defers to Radziszowski DS1 (no independent info; no built-in `RamseyNumber` in Wolfram Language). Reddit is **crawler-blocked** to our WebSearch/WebFetch (NOT scoured — would need the Reddit API or a playwright/chrome browser session; expected pop-science only). Upper bound now ~**1518** (Angeltveit–McKay).

**Actionable research lead (the one genuinely-new item the scan surfaced):** the vertex-extension floor (~25,840) is bounded by Paley(281)'s **5,979,680 mono-7-cliques** — each is a potential mono-8 through the added vertex. If a DIFFERENT K8-free ~281-vertex base exists with FEWER mono-7s, extending IT could floor below 25,840. Candidate families were: **undirected** generalized / k-th-power-residue Paley graphs ([LocMc], [WSLX2]) and non-cyclic Cayley graphs ([Ex16]).

**GENERALIZED-PALEY LEAD CLOSED 2026-06-25** (pulled [LocMc] Dawsey–McCarthy, arXiv:2006.14716, *Res. Math. Sci.* 8:18 2021): G_k(q) = graph on F_q with edge a~b iff a−b is a k-th power residue; well-defined undirected iff q≡1 mod k (q even) or **q≡1 mod 2k (q odd)** — for q=281 that needs k|140 (k=2,4,5,7,10,…). But it generalizes Paley in the **MULTICOLOR** direction: zero K₄(G_k(q)) ⇒ lower bounds for **multicolor** R_k(4)=R(4,…,4), zero K₃ ⇒ R_k(3); the paper counts ONLY K3/K4 and has NOTHING on K7/K8, clique number, or 2-color R(8,8). For 2-color R(8,8) the relevant case is k=2 = the ordinary Paley graph = **Paley(281), back to the frontier**; higher-k graphs are sparse k-colorings, not balanced 2-colorings, so not K8-free bases. **Generalized Paley does NOT yield a better 2-color base — lead closed.** COMPUTATIONALLY CONFIRMED 2026-06-27 (`construction_search cyclotomic 281`): enumerated ALL cyclotomic 2-colorings on Z₂₈₁ for indices e=2,4,8,10,14 (~3,700) — the ONLY mono-8-free ones are Paley + its complement, all tying at mono-7=5,979,680; a global circulant hill-climb floors ~1.3M. Writeup: `ramsey-mw/docs/investigations/structurally-new-base-investigation.md`. **EXTENDED LONG SHOTS ALSO CLOSED 2026-06-28:** Seidel switching of Paley(281) = 0/8,000,000 cut-flips stay mono-8-free; fast |F|=128 windowed-MaxSAT = 0/88,496 (top of window ladder; ~1.1M exact windows total across all rungs); cyclotomic sweep at orders > 281 (293/313/317) = none mono-8-free (reused worker bitset caps counter at ~320v, so 337-461 untested — not pursued, odds fall with order); e=20 cyclotomic on Z_281 = only Paley. New tool modes: `construction_search cyclotomic` + `switch`. Every structurally-new lead in reach of current tooling is now empty; path to R(8,8)≥283 needs new math or vastly more compute on the full 282-space. Remaining thin threads: non-cyclic Cayley ([Ex16], Exoo — used for off-diagonal R(8,l), doesn't beat 282 for R(8,8)) and **windowed complete MaxSAT** (validated feasible at small-window scale by the CTDS paper — the one rigor-lever left).

**PAPER-PULL 2026-06-25 (results):** (a) The 2024 Mathon-type / k-th-power Paley **DIGRAPH** papers (arXiv 2408.04067, 2311.02135) are **DIRECTED / multicolor-tournament** results (improve directed R(m) and multicolor R_t(3/4)) — **NOT applicable** to 2-color undirected R(8,8). Dead end; do not re-chase. (b) Analog/continuous-time MaxSAT (arXiv 1801.06620, CTDS) cleanly solved the **R(5,5) region** (K42 mono-5-clique-free; K43 → just 2 mono-5-cliques) but maxes at **~43 vertices / 5-cliques (~1.7M clauses)** and does NOT scale to K8/282v — so full-graph complete solving is hopeless, but it **validates complete solvers at small-WINDOW scale** (supports windowed-MaxSAT, [[project_sat_investigation]] Tier 2). (c) Burling–Reyner 1972 (J. Combin. Theory B 13, 168–169) is the 2-page origin of R(8,8)≥282 (paywalled; cyclic graph on 281 vertices). **Reddit scour 2026-06-25: bot-walled** — reddit search, DuckDuckGo, and Bing all challenge the headless browser; needs the user's logged-in Chrome (claude-in-chrome) or the Reddit API. The ONLY live novelty lead remains an undirected generalized-Paley / Cayley base with fewer mono-7s than Paley(281).

**2026-07-02 UPDATES (three new closures/corrections + two runs launched):** (a) **288-bit corruption found & corrected:** `construction_search`'s reused worker BitMatrix is 288-bit; `invert_all()` masks bits 288+ so complement-color counts were CORRUPTED at orders >288 — old Paley 293/313 numbers were undercounts (old 313 was ODD, impossible for self-complementary); corrected via new 512-bit `cyclotomic_wide`: 293=2,310,012/18,822,320, 313=4,687,488/27,115,816, 317=8,414,448/32,455,728 (269/277/281 were below cap, correct). Verdicts unaffected (corruption only creates FALSE hits; none were reported). (b) **p ≡ 3 (mod 4) closed by parity THEOREM:** index of −1 is odd → negation orbits on cosets have even length with odd count → no balanced symmetric cyclotomic coloring exists at ANY p≡3 mod 4 (283/307/311 were never "missed" — they're empty by theory; confirmed empirically at 283). (c) **Wide sweep 331–461 DONE — CLOSED, zero hits:** all 23 primes, **7,144,904 balanced symmetric cyclotomic colorings tested, 0 mono-8-free** (13 primes ≡1 mod 4 carried the volume: 337→2.71M, 433→2.75M, 397→754K, 353→718K…; all 10 primes ≡3 mod 4 = exactly 0 colorings, confirming the parity theorem range-wide). **No cyclotomic 2-coloring of ANY prime order in (281, 461] is mono-8-free — record hunt closed through order 461.** (d) **Order-282 non-cyclic Cayley families (the one family NOBODY ever searched) DONE — CLOSED:** 282=2·3·47 → 4 groups; validated `cayley282.rs` hill-climbed all four (30 restarts × 4K evals): **no mono-8-free coloring; floors D141=877,866 (lowest — ~20% below cyclic, best-ever vertex-transitive 282 result, still ~34× above 25,840), Z3×D47=999,549, S3×Z47=1,055,244, Z282 control=1,082,316** (control consistent with the known ~1M cyclic floor). Vertex-transitivity is structurally expensive at 282 in every group. Full writeup: `structurally-new-base-investigation.md` (Experiments 4b/6/7), pushed in ramsey-mw commit `0cf22e3`.

**Strategic upshot:** reaching R(8,8) ≥ 283 (zero mono-8 on 282 vertices) is a genuine ~50-year-open problem, NOT reachable by local search nor by the known Paley/circulant constructions. Lowering campaign 10's ~25,840 mono-8 count is artifact-polishing, not a path to 0. See [[paley-extension-beats-campaign]] and [[multiseed-basin-program]].

**2026-10-19 lit scan ([`single-flip-check/docs/2026-10-19-literature-scan.md`](../../docs/literature-scan-2026-10-19.md)):**
- DS1 rev 18 (Apr 24, 2026) still lists 282 ≤ R(8,8) ≤ 1518. Survey item 2.1(q) calls R(6,8) and R(8,8) weak but hard.
- 2026 AI search improved only off-diagonal numbers:
  - AlphaEvolve (arXiv 2603.09172): 9 off-diagonal R(3,·)/R(4,·); the only diagonal case was R(4,4), recovered.
  - arXiv 2610.12122 (Oct 2026): R(6,8) ≥ 135 and R(8,10) ≥ 345, by vertex addition plus exact conflict repair
    (Codex-written).
- No one has published an exhaustive non-cyclic Cayley screen.
  - Exoo–Tatarevic: circulants beat other Cayley colourings in every case.
  - Kuznetsov: (8,8) cyclic colourings die out by 206–220, and Paley(281) is "deeply isolated".
- Mathon doubling is closed for R(8,8): the largest Q_p with ω = 6 is p = 109, which gives only 221.
  Mathon(149) has 1.65M mono K8, so it is no seed either.
- R(5,5): none of the 656 known 42-vertex graphs contains Paley(41) or Paley(41) − v, and their |Aut| is 1 or 2.
  The only diagonal improvement over Paley came from asymmetric, non-Paley graphs.
- No published counterpart to our Paley(281) no-extension theorem was found.
- DEEPER REVIEW (same day): every diagonal or near-diagonal record since 1989 started from a NEAR-MISS with very few
  bad-clique orbits, then deleted vertices and repaired.
  - Exoo R(5,5): Cyclic(43) has exactly one orbit of 43 red K5s; delete v0 and flip 16 edges.
  - Exoo–Tatarevic R(5,10): circulant K149 with 149 K5s.
  - Tatarevic R(12,12) ≥ 1640: one K_k, then repair.
  - Our orbit screen keeps only zeros, so it discards exactly these seeds. Lead: near-miss recording in cayley_orbits.
- Kuznetsov's "degenerate colorings" = our cyclic orbit method, run for N < 250 only.
- Block-circulant colourings have never been used for R(8,8).


## Former MEMORY.md index entry (moved here 2026-11-27, verbatim)

- [R(8,8) Literature / Frontier](r88-literature.md) — Lit scan 2026-06-23/25: bounds 282≤R(8,8)≤1518, lower=Paley(281) K8-free (unbeaten decades, survey item 2.3.j); circulants 282-286 swept empty by community; 282 not prime so Paley can't reach a 282-vertex witness; reaching 0 not achievable by known methods. Frontier=generalized/k-th-power Paley, non-cyclic Cayley. Generalized-Paley lead CLOSED 2026-06-25 (Dawsey–McCarthy = multicolor R_k(4), not 2-color R(8,8)). ALL structurally-new long shots CLOSED 2026-06-28: cyclotomic Z_281 e≤20 (only Paley), cyclotomic order>281 (293/313/317 empty), Seidel switching 0/8M, |F|=128 windows 0/88,496 (~1.1M exact windows total); EXTENDED 2026-07-02: cyclotomic ALL primes ≤1021 empty (22.1M colorings; p≡3 mod 4 empty by parity theorem; extended 461→1021 on 2026-07-18), all 4 order-282 Cayley groups empty (D141 floor 877,866 lowest), >288v complement-count corruption found+fixed (293/313 table corrected); writeup in structurally-new-base-investigation.md. FLOOR CERTS (wmaxsat |F|=48, ~1 core, don't repeat): graph 8644 (25,840) locked to |F|=128 (~1.1M windows); graph 15491 (25,881) locked 2026-07-16 (0/5,920) ⇒ TWO-GRAPH proven-optimum characteristic floor

**2026-11-28 web scan (4 agents, reports in `single-flip-check/results/research-2026-11-28/`, start with 00-synthesis.md):**
- Still no change to R(k,k) lower bounds for k=5..10 (DS1.18, Apr 2026), and no AI system has moved a diagonal bound.
- AlphaEvolve (arXiv 2603.09172): 9 off-diagonal cells, the evolved code is search programs, no transfer between cells.
- Cremer (arXiv 2610.12122) end-game at R(6,8): risk chains 6→4, block exchange →2, risk chain →1, global prep →0.
- Most top suggestions were already done here: Cayley/cyclotomic/coset/intransitive screens, IPASIR-UP lazy SAT (perm-sat-up), the R(6,6) proxy, overshoot+delete near-misses.
- Built since in `repair`: risk chains, deep descent and `--risk-hops` (won K244). Block moves were measured as perturbation-only (+1,004 to +14,665).
- Still unbuilt: breakout per-conflict weights (plan v3 B2) and the max-clique loss.
- Report 07's doubling lead became the Mathon ∞ lift (K245).

**Update 2026-12-07 (a deep-research report the owner supplied, checked; [`single-flip-check/docs/2026-12-07-literature-update.md`](../../docs/literature-update-2026-12-07.md)):**
- **Upper bound attribution:** 1518 is Angeltveit–McKay's UNPUBLISHED bound (DS1 rev. 18 Table Ib); Table Ia still
  prints Mackey's 1870. Cite it as unpublished.
- **New 2026 items:**
  - Przybocki–Mackey–Heule–Subercaseaux, arXiv 2604.21187 (doubly saturated Paley graphs; confirmed);
  - Kejriwal, arXiv 2612.04412 (CONFIRMED: the owner supplied the PDF 12-07; Lean small Ramsey numbers; §6.1 sweep to order 1024 finds nothing past Paley(281) for (8,8); §6.2 WalkSAT extension of Paley(281) best 34,600 conflicts vs our 24,927 + exact non-extension; repo github.com/mayankkejriwal/small-ramsey-lean; ALL 346 of his undecided graphs at n >= 282 checked 12-07: each has an explicit verified mono K8 — results/kejriwal-undecided/, don't redo);
  - Epoch's FrontierMath open problem on R(6,6) (watch it);
  - ErvinXie/ramsey55 (R(5,5) analogue of our completion-uniqueness theorem).
- **No nontrivial regular two-graph exists on 141–143 points** (multiplicity argument).
- **Distance (Toeplitz) colourings** are an unscreened family (plan v5 X3).
