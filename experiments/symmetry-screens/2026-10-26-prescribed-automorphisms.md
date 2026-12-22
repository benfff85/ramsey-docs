# Prescribed-automorphism screen (2026-10-26)

> **Finished** · 2026-10-26 to 2026-11-18 · [Symmetry screens (October to December 2026)](README.md) · [Home](../../README.md)
>
> **In short:** Exact SAT and enumeration screen of symmetric colourings for a mono-K8-free graph on 282+ vertices. Thousands of families certified; no zero beyond Paley(281) at order 281. Last entry 2026-11-18.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

**Why.** The Cayley screen ([`2026-10-13-cayley-screen.md`](2026-10-13-cayley-screen.md)) is complete: every group of order 282–300, with orbit
partitions of up to 26 parts, has no Cayley colouring free of mono K8. Its colourings are all vertex-transitive. The
literature scan ([`2026-10-19-literature-scan.md`](../../docs/literature-scan-2026-10-19.md), lead 2) names the next family: colourings with a **prescribed
automorphism group A that is not transitive**, such as bicirculants on Z141 × 2, Z47 × 6, Z94 × 3 or Z71 × 4, each
with a multiplier subgroup. As far as the literature shows, these have not been tried for R(8,8). A zero on any
n ≥ 282 vertices gives R(8,8) ≥ 283, deleting vertices if n > 282.

The R(5,5) evidence argues against highly symmetric witnesses, so this is cheap coverage, not a likely hit.

## Final status (2026-11-18)

- **No zero other than Paley(281), at any stage.** The sub-family pass finished on 11-12: 1,717,584 sub-families, 1,701,659 complete and
  CERTIFIED, 15,925 timeouts at 60 s.
- **What came after** is on the [symmetry-screens page](README.md): coset families on 288 points, Cayley orders 301–400,
  and reruns of the timeouts with symmetry breaking. Wave 3 became the [main search](../wave-3/README.md).

## Status on 2026-11-11 19:25Z (as it was; details in the dated sections below)

- **No zero other than Paley(281) in any family screened, at any stage.** Every "complete" is CERTIFIED by
  `scripts/check_perm_cert.py`.
- **11-11: the sub-family run reported its first zeros, and both are Paley(281) at order 281** (M1 batch b0692,
  parent `c281_1_53_m70`). The parent had timed out four times, up to 300 s, without finding it. So the pass works,
  and a timeout can hide a zero at order 281. Section "The first ZEROS line" at the end.
- **11-11, sub-family run 1 at 19:23Z:** 14,083 parents covered, 7,016 partial, 7,903 pending, 1 with a zero (that
  order-281 parent). 1,177,965 sub-family records, 1,163,459 certified, 14,506 timeouts. Since 16:40Z the M4 runs
  the remaining batches with `perm_sat_up` (section "Sub-families on the new solver" at the end). The M1's b0627–b0713 are
  merged (section "M1 share 2" at the end). The M1 stopped at 07:53Z: a macOS update it is staging took its free
  disk from 20 GB to 7 GB, under the runner's 9 GB floor. b0714–b0725 are not started.
- **11-11, new classes screened** (sections at the end): primitive groups of degree 282–400, coset actions with a
  point stabiliser of order 2–7 on 282–300 points, and imprimitive actions of almost simple groups. No zeros.
- **11-11, new solver `perm-sat-up/`**: about 10× faster on families that complete, no gain on the 300 s timeouts.
- **11-11, automorphisms:** no K8-free colouring of K282 has an automorphism of prime order 97 or 149–241, by
  Ramsey upper bounds alone ([`results/automorphism-theorem/README.md`](automorphism-theorem.md)).
- **11-11, housekeeping (the owner's decisions):** campaign 17 is retired (stage 7047915 INACTIVE, its two Redis keys
  deleted; `m4-max` stays PAUSED). The two `*.chunks.interrupted-20261102` directories in `t300b/` (554 MB) are
  deleted; the two `.log.interrupted-20261102` files remain. No Vast.ai spend.
- Separately, the record count is **24,927** (Paley(281) + a symmetric row; the previous record was 25,439). It has
  been in the DB as graph 5578937 since 11-02. It is now well established as the best Paley(281) + 1 row: see
  [`docs/2026-10-30-symmetric-row-record.md`](../paley-281/2026-10-30-record-24927.md).
- **t300b is COMPLETE (11-05):** 22,452 families, 5,894 certified, 16,558 timeouts, 0 zeros.
- **t300c is COMPLETE (11-07):** 13,536 families, 2,044 certified, 11,492 timeouts, 0 zeros.
- **t300k4 is COMPLETE (11-07 14:40Z):** 1,809 families, 266 certified, 1,543 timeouts, 0 zeros.
- **The ~2-day fleet run from the record is DONE and NULL** (campaign 17, 11-07 15:03Z to 11-09 15:08Z): 1.48M
  stages, nothing below 24,927. Details are in [`docs/2026-10-30-symmetric-row-record.md`](../paley-281/2026-10-30-record-24927.md). `m4-max` is PAUSED.
- **Running: symmetric sub-families of the timeouts** (new 11-07; section at the end). Each timed-out family's
  colourings that have an extra symmetry form smaller families, which close in about a second. Run 1 covers the
  27,460 t300b/t300c timeouts plus the 1,543 t300k4 timeouts (726 batches).
  - The M1's first share, b0000–b0119, is DONE: 2,900 of 4,800 parents covered, 0 zeros.
  - Since 11-09 14:35Z the M1 runs b0627–b0725, and since 15:09Z the M4 runs b0120–b0626.
- **Tools added on 2026-10-30:**
  - `src/bin/perm_sat_multi.rs`;
  - `results/cayley-families/hand-over-claims.sh`;
  - `reap-timeout-certs.py`;
  - `run-batches-guarded.sh` and `chain-guarded.sh`;
  - `collect_timeouts.py --src DIR`;
  - A/B directories `multi-ab*/`, each with a README.
- **Tool added on 2026-11-02:** `chain-after-wtabu.sh`, used on the M1.

## Method

A is given by generator permutations of the n vertices. Every A-invariant colouring is a union of A's orbits on
edges, so with m edge orbits all 2^(m−1) unions (up to complement) are enumerated exactly, as in `cayley_orbits`.

**The clique check without transitivity.** Order A's vertex orbits O_0, O_1, …, with representatives r_j (the
least vertex of each). A mono K_k, C, has a least orbit index j among its vertices. An element of A maps a vertex of
C ∩ O_j to r_j, and the image is a mono K_k through r_j whose vertices all lie in orbits ≥ j. So it is enough to
search, for each j, the neighbourhood of r_j restricted to orbits ≥ j. Earlier orbits are excluded.

**Near misses.** The exact total of mono K_k is (1/k) Σ_j |O_j| c_j, where c_j counts the cliques through r_j
with no exclusion. Unions with a total of at most NEAR are kept, the best KEEP per family.

**Tool: `src/bin/perm_orbits.rs`**, `perm_orbits FAMILIES k [max_m] [near] [keep]`.
- FAMILIES has one family per line: `name n | gen ; gen ; …`, where each generator lists the n images.
- Vertex and edge orbits come from union-find. Parts are ordered by their least edge (u < v, lexicographic), and
  part 0 is fixed red.
- Each zero is confirmed by the counting path, which uses no exclusion. Output is one JSON line per family.

**Families: `scripts/perm_families.py`.** r copies of Z_q plus f fixed points. A is generated by translation on
every copy and a multiplier x → a^(e_i) x on copy i. The exponents e_i let the copies carry the multiplier
differently. Every candidate is written; the runner keeps those with m ≤ MAXM.

**The stall, and the budgeted search.** The first version searched each (representative, colour) pair to the end,
denser colour first, as `cayley_orbits` does. On the block families that cost 0.7–20 ms per union. Almost all of it
was a heavy tail: in z141x2_a2 (m = 12), 1,649 of 2,048 unions took under 1 µs and 15 took 1–2 s, 72% of the time.
In every slow union the denser colour, red with 210–235 neighbours, held **no** K7, and proving that took
0.15–1.3 s. Blue held one in under 1 µs. These are unions whose red cross edges form a nearly complete bipartite
graph.
- Now every (representative, colour) search runs under a node budget, starting at 64 nodes and growing 4× a
  round. An easy clique anywhere ends the check, and a search that exhausts is complete.
- Result: **0.7 µs per union** on the m = 18–20 samples, against 671–4,195 µs before.
- The confirmation count runs with cap 0, so it stops at its first clique. A wrong "zero" therefore fails fast.
  Before, a mutant that excluded r_j's own orbit hung while counting the K8s of the all-red union.

**Tests: `scripts/test_perm_orbits.py`, 10 tests.**
- Brute force over every union of small families must give the same zeros and the same exact totals.
- Positive controls:
  - Paley(17) at k = 4 under the multiplier ⟨2⟩ fixing 0, which has 3 vertex orbits.
  - Paley(281) at k = 8 in the transitive Z281 family.
- Negative control: no zero at n = 18 for k = 4.
- Rare cliques: Exoo's Cyclic(43) at k = 5 has one orbit of 43 red K5s, so a search must go deep to find one. It must
  not be reported as a zero, and its exact total must be 43.
- Stall guard: z141x2_a2 must finish in under 5 s. It took 25 s before the budget.
- **Mutation-tested**, all caught:
  - exclusion of r_j's own orbit;
  - totals that ignore orbit sizes;
  - a Gray code that flips part 0;
  - blue never checked;
  - an out-of-budget search read as "no clique";
  - an out-of-budget search read as "exhausted".

  The last two survived until the Cyclic(43) test was added. The small families never exceed the budget, and on
  z141x2_a2 blue finds its clique anyway.

## Families and the screen (2026-10-26)

`perm_families.py OUT 282 300` writes **5,014 candidate block families** with r ≥ 2 copies of Z_q, q ≥ 20, and
no fixed points:
- One cyclic multiplier subgroup each, from the Z_q^* subgroups with q·r²/(2·|M|) ≤ 120.
- For r = 2 and 3, every exponent vector (1, e_1, …).
- r = 1 is a circulant and is left out, because the Cayley screen covered it.

`perm_orbits` with max_m = 0 counts their edge orbits in 1.4 s: **4,018 have m ≤ 30, for 7.05·10^10 unions**.

| m | 3–9 | 10–15 | 16–20 | 21–25 | 26–30 |
|---|---|---|---|---|---|
| families | 1,519 | 1,590 | 301 | 329 | 279 |

The exponent variants include isomorphic duplicates. They are not removed, because the whole list costs only
about 14 M4 core-h.

**Runner `results/perm-screen/run-screen.sh CANDIDATES MAXM JOBS OUT`.**
- Families are packed into 4·JOBS chunks balanced by 2^(m−1), and run JOBS at a time.
- The run passes only if every family has a result line. A missing one prints `MISSING` and `INCOMPLETE`.
- An integration run caught two bugs, both now fixed. BSD `xargs -I` caps the command at 255 bytes, so nothing
  ran, and the first summary then printed "0 zeros … done" anyway.

## RESULT: first wave, m ≤ 30 — no zeros (2026-10-26 13:10Z)

The M1 ran it with 7 jobs from 09:00Z to 13:10Z (`results/perm-screen/screen-m30.{log,jsonl}`):
**4,018 of 4,018 families, 70,451,608,900 unions, 28.9 core-h, 0 zeros.** A separate pass over the JSONL checks
that every family appears exactly once, and that `checked = enumerated = 2^(m−1)` for each one.

| n | 282 | 284 | 285 | 286 | 290 | 291 | 292 | 294 | 295 | 296 | 297 | 298 | 300 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| families | 1,056 | 60 | 369 | 83 | 92 | 1,669 | 60 | 299 | 1 | 51 | 126 | 144 | 8 |

- No first-wave candidate exists for n = 283 or 293, which are prime, or for 289, where q = 17 < 20.
- n = 287, 288 and 299 have candidates, but their smallest m are 49, 50 and 169.
- The second wave's fixed points fill every one of these orders. With m ≤ 34 it has 6 families for 283, 13 for
  287, 10 for 288, 6 for 289, 16 for 293 and 5 for 299. An example is z141x2_f1_m2 (m = 14) on 283 vertices.
- Slowest family: z95x3_a21_e1-17-11 (m = 30), 856 s, which is 1.6 µs per union on an M1 core.

**m = 31–34, also no zeros (2026-10-26 14:45Z).** The M4 ran it with 14 jobs from 09:30Z
(`screen-m31-34.{log,jsonl}`): **107 of 107 families, 312,458,870,784 unions, 69.4 core-h, 0 zeros.** That is
0.8 µs per union, and each family again has `checked = enumerated = 2^(m−1)`. **The first wave is complete for
m ≤ 34:** 4,125 families, 3.83·10^11 unions.

## Second wave (2026-10-26)

`perm_families.py --extra OUT 282 300` writes 1,896 more families. The brute-force tests cover every kind
(z4x2_f1_a3, z5x2_f1_a4, z8x2_m3-5, z3x4_a2_s2).
- (A) **1–4 fixed points** beside r ≥ 2 copies, cyclic M.
- (B) **non-cyclic multiplier groups**, f = 0. These are all subgroups of Z_q^* with at most 2 generators, named
  `_m{gens}`.
- (C) **copy swaps**: r even and an involution (i, x) → (i xor 1, b x) with b ∈ {1, −1, a, a²}. A is then
  transitive on each pair of copies.

| kind | m ≤ 30 | unions | m ≤ 34 | unions |
|---|---|---|---|---|
| A fixed points | 118 | 8.17·10^9 | 156 | 1.69·10^11 |
| B non-cyclic | 13 | 3.69·10^7 | 18 | 3.44·10^10 |
| C swap | 246 | 3.72·10^9 | 269 | 1.23·10^11 |

There are 443 families with m ≤ 34, for 3.27·10^11 unions. They are split so both machines finish at about the
same time (`candidates2-m1.txt`, `candidates2-m4.txt`):
- the M1 runs every m ≤ 32 family plus 8 with m = 33: 407 families, 7.31·10^10 unions, 7 jobs, started 13:15Z;
- the M4 runs the other 13 with m = 33 and all 23 with m = 34: 36 families, 2.53·10^11 unions, 14 jobs. It
  starts automatically when its first-wave run ends.

The two machines run byte-identical binaries (same md5), built from the current source.

## Beyond enumeration: lazy clauses (`perm_sat`, 2026-10-26)

Enumeration costs 2^(m−1) per family, so m ≈ 34 is its practical limit. 2,342 of the 6,910 candidate families have
m > 34, up to m = 316. `src/bin/perm_sat.rs` replaces the walk with a CEGAR loop around incremental CaDiCaL
(crate `cadical` 0.1.16):
- One variable per edge orbit (x_p = part p red), with x_0 fixed.
- The solver proposes a union. The clique check of perm_orbits, with orbit exclusion and the budgeted interleaved
  search, looks for mono K8. All searches in the first budget round that finds anything report their cliques.
- Each clique C becomes a clause: the parts of C's edges are not all that colour. It removes every union that
  contains C.
- A union with no mono K8 is a zero. It is confirmed by counting with no exclusion, recorded and blocked.
- UNSAT means the recorded zeros are all of the family's zeros.

**Why a certificate is cheap.** Any k distinct vertices give a valid clause, whether or not they form a clique: a
union with all their parts red holds a red K_k. So `scripts/check_perm_cert.py` needs no trust in the search. It
recomputes the edge orbits in Python, rebuilds every clause from its listed vertices, and checks three things:
- each clause has k distinct vertices;
- each listed zero has no mono K_k;
- the clause set is UNSAT, with x_0 fixed and the zeros blocked. CaDiCaL writes a DRAT proof and
  `tools/drat-trim` checks it.

**Tests: `scripts/test_perm_sat.py`, 13 tests.**
- Zeros match brute force on the 13 small families (k = 3, 4).
- Exact agreement with perm_orbits on 8 medium families at k = 5 and 6. Four of them have 18, 2, 4 and 4 zeros.
- Paley(281) found; no zero on 18 vertices at k = 4; Cyclic(43) at k = 5 agrees.
- max_zeros and the time limit.
- An m = 47 family on 288 vertices (z144x2_m5-7) finishes.
- The checker accepts real certificates and zeros. It rejects a repeated vertex, deleted clauses and a false zero.
  For a timeout it makes no completeness claim.
- **Mutation-tested**, all 6 caught in under 2 s each:
  - blue clauses with the wrong polarity;
  - clauses from only the edges at the clique's first vertex;
  - exclusion of r_j's own orbit;
  - an out-of-budget search read as exhausted;
  - one part dropped from each clause;
  - an over-broad block on a found zero.

  The polarity mutant first survived to a 10-minute timeout: its clauses never cut off the union they came from,
  so the solver looped. A release-mode assertion now fails at once on any clause the current union satisfies.

**First numbers.**
- z144x2_m5-7 (m = 47): 78 iterations, 254 clauses, 0.01 s; enumeration would need 7·10^13 unions. Certified:
  drat-trim VERIFIED in 0.2 s.
- In a sample of the m > 34 candidates, m = 35–102 finished in 0.3 s or less.
- z98x3_f3_m19 (n = 297, m = 117) was still running after 10 minutes and 1.4M clauses. Its clauses are long
  (14–17 parts typical), so each removes little.
- Families now run under a time limit, and a timeout is reported as such, never as a pass.

**Three speedups, measured on 20 sampled candidates with m = 35–276 (60 s limit, k = 8).** Each one is sound by
the same argument: any k vertices give a valid clause.
1. **Minimised clauses.** A part is dropped while a K8 still fits in the rest of the clause's parts, searched
   with orbit exclusion under a node budget of 2^14. A part that cannot be dropped stays necessary for every subset,
   so each part is tried once. Tested: every certificate clause on two medium families is locally minimal.
2. **Both colours.** Every clique adds the clause for its own colour and for the other one.
3. **Symmetry images.** `perm_families.block_syms` proposes generators of the uniform multipliers Z_q^*, adjacent
   copy swaps and adjacent fixed-point swaps, and keeps those that map A's edge orbits to edge orbits.
   - perm_sat closes them into a group of at most 4,096 distinct actions on the parts.
   - Every clause is added with all its images. Duplicates are skipped.
   - The images go in the certificate as vertex sets, so the checker needs no symmetry argument. It rebuilds each
     clause from its vertices like any other.

| family | m | symmetries | none | 1 + 2 | 1 + 2 + 3 |
|---|---|---|---|---|---|
| z98x3_f3_m19 | 117 | 252 | > 600 s (1.4M clauses) | 74 s, 39,620 it | 12 s, 373 it |
| z56x5_f2_m3 | 186 | 960 | timeout, 148,546 it | timeout, 28,161 it | 14.5 s, 126 it |
| z49x6_f4_m8 | 261 | 4,096 | 31 s, 13,640 it | 35 s, 7,330 it | 1.6 s, 36 it |
| z72x4_f3_m13 | 255 | 576 | timeout | 46 s | timeout; 110 s with a 120 s limit |
| 4 others, m 147–230 | | 42–1,152 | timeout | timeout | timeout |

The sample had 8 timeouts with none of the speedups, 6 with 1 + 2, and 5 with all three. The other 11 families
finish in 0–1.2 s in every version. With symmetries, the capped groups of 4,096 cost about 1 s to build.

**The bottleneck is now CaDiCaL.** A profile of z72x4_f3_m13 puts about 90% of samples inside the solver:
propagation, plus inprocessing such as vivify and elimination. Under its `plain` configuration, which turns
inprocessing off, that family takes 23 s instead of 110 s. On this measurement `unsat` took 86 s, and `sat` timed
out at 120 s.
`plain` is now the default (`PERM_SAT_CONFIG` overrides it). The 16 other sample families took 47 s in total,
against 95 s under the default configuration, and none was slower. The 4 hardest (z147x2_m146_s146, z144x2_f2_m89,
z95x3_m39-56, z144x2_f4_m73; m = 147–230, groups of 42–1,152) still time out at 300 s, with 5–13M clauses.
Families with a small A behave more like the open-ended search, and they will need a longer pass.

**Running (2026-10-26 16:15Z).** `results/perm-screen/run-sat.sh CANDIDATES JOBS OUT MAXSEC` adds block_syms, deals
families round-robin into 4·JOBS chunks, and runs perm_sat with a certificate per family. Each certificate goes
through `check_perm_cert.py` (drat-trim) and is then deleted. A "complete" family counts only with a CERTIFIED
verdict; missing results, missing verdicts and rejections print INCOMPLETE; timeouts are listed as not screened.
An integration run on 12 families gave 10 certified and 2 timeouts at 5 s, and a deleted verdict was flagged.
- **Set A** (`sat-setA-m35plus.txt`): the 2,342 families with m > 34, never screened. Running on 2 M4 cores with
  a 60 s limit (`sat-setA.log`).
- **Set B** (`sat-setB-m34minus.txt`): the 4,568 families with m ≤ 34, which enumeration already covered. This is
  an independent re-check with certificates. It runs on the M1 (7 jobs) once the M1's wave-2 enumeration ends.
- Binary md5 ce1d356db114befee6dafd0d42e44a48 on both machines. The tests pass on both, and on the M1 its own
  perm_orbits is the reference.

## RESULT: every enumerated family certified, m ≤ 34 (2026-10-26 17:50Z)

- **Wave 2 enumeration, M1 share:** 407 of 407 families, 7.31·10^10 unions, 29.9 core-h, 0 zeros.
- **Set B, perm_sat over all 4,568 families with m ≤ 34** (waves 1 and 2): 4,568 complete and CERTIFIED by
  drat-trim, 0 zeros. It took **29.7 CPU-seconds in total**, at most 0.22 s per family, against roughly 400 core-h
  of enumeration. The two methods agree everywhere, and the m ≤ 34 result no longer rests on the enumeration alone.
- **Wave 2 enumeration, M4 share stopped** at 17:55Z with about an hour left. All 36 of its families were already in
  set B and certified, so the cores went to set A instead.

## Set A: the 2,342 families with m > 34 (in progress)

At 18:00Z, 568 families had finished: 443 complete, 125 timeouts at 60 s (22%), 0 zeros. The rest (1,756 families,
`sat-setA2-rest.txt`) run on 12 M4 cores. The M1 re-runs the first 125 timeouts at 600 s (`sat-retry1.txt`).

**Set A first pass done (18:59Z): 2,342 of 2,342 families, 1,847 complete, 495 timeouts at 60 s (21%), 0 zeros.**
- The 1,756 families of set A2 took 7.7 core-h. 1,389 completed, all CERTIFIED, and 367 timed out.
- Chunks c000 and c001 of the first run hold 586 families: 458 completed, all CERTIFIED with 0 rejected, and 128
  timed out. So **all 1,847 completed families of set A are certified.**
- Second pass at 600 s with the deadline build (md5 34851f…, now in `target/release` on the M4 too):
  - `sat-retry1` holds 125 timeouts on the M1, 7 jobs;
  - `sat-retry2` holds the other 370 on the M4, 14 jobs.

**Where the time goes in a timeout.** A 30 s profile of z57x5_a11 (m = 175, 720 symmetries) is 94% CaDiCaL
`propagate`. That run reached 1.58M clauses in 438 iterations. The clauses are long. In the certificate of
z99x3_f1_m34 (m = 249), most minimised clauses have 11–22 parts, so each one removes only 2^-10 to 2^-21 of the unions.
Not every hard family has a large clause database. z146x2_a27_e1-3 (m = 76) took 507 s with only 94k clauses, at
0.9 s a solver call: the individual solves are simply hard.

**Lex-leader symmetry breaking: 1.5–2.5x, uncertifiable, not adopted.** `PERM_SAT_LEX=N` added lex-leader constraints x ≥ g(x) for
the first N symmetries, part 0 most significant. The lex-largest union of each orbit under the symmetries and the
colour swap has part 0 red, so it satisfies every constraint and no orbit of zeros is lost. This is not
DRAT-checkable, so the variant was never allowed with a certificate.
- On the 8 medium test families it kept at least one zero from every orbit (z13x3_a5: 18 → 4 zeros).
- On 5 set-A timeouts with all symmetries used, all 5 still timed out at 60 s. For example, z143x2_a21 went from
  3,642 to 9,102 iterations, and z57x5_a11 went from 438 to 285.
- On three families that finish, run side by side with the baseline under the same load (900 s limit), the answer
  was the same (complete, 0 zeros) and the time fell:

  | family | m | symmetries | baseline | lex-leader |
  |---|---|---|---|---|
  | z143x2_f3_m100 | 118 | 480 | 140 s, 1,195 it | 83 s, 2,930 it |
  | z145x2_f4_m41 | 100 | 1,344 | 214 s, 1,521 it | 141 s, 3,171 it |
  | z71x4_m5_s5 | 60 | 28 | 98 s, 4,380 it | 39 s, 5,585 it |

- A factor of 2 does not justify losing the certificate: spending twice the CPU does the same. It could make an
  uncertified tier for families that still time out at long limits. A zero found there would check itself; only
  "no zeros" would rest on the lex-leader argument. A certified version is possible: solve one cube per orbit of
  cubes over a symmetry-invariant set of parts, and have the checker verify the cover.
- The code was removed after the run. The build is in the scratchpad (`target-lex`).

**Fixed: the time limit did not interrupt a solve.** perm_sat checked the clock only between solver calls.
z145x2_f4_m28 ran **582 s under a 60 s limit**. It did finish (complete, 1.34M clauses), but its last call alone ran
over 500 s.
- perm_sat now gives CaDiCaL a terminate callback (`Deadline`), so a call stops at the limit and the family reports
  `timeout`.
- Test `test_time_limit_interrupts_a_long_solve` (slow, `PERM_SAT_SLOW=1`) runs that family under 60 s. On the old binary
  it is RED: 662 s, and it reported complete. On the new binary it is GREEN at about 60 s.
- New binary md5 34851f732656ee8485046ca9de0fd100. It is on the M1 and in the scratchpad `target-dl` on the M4.
  `target/release` on the M4 stays on ce1d356… until set A2 ends.
- `run-sat.sh` takes `PERM_SAT_BIN` and prints the binary's md5 first.

**Checker: LRAT by default.** `check_perm_cert.py` now asks CaDiCaL for an LRAT proof and checks it with
`lrat-check` from the drat-trim repository. LRAT lists each lemma's antecedents, so the check runs forward in linear
time. `PERM_CERT_PROOF=drat` keeps the old path, and a test runs both.
- On three set A certificates (498 to 490,542 clauses) the whole check took 0.08 / 0.18 / 4.25 s with LRAT,
  against 0.09 / 0.20 / 6.33 s with drat-trim.
- For the largest certificate, re-solving dominates: the checker's single CaDiCaL run on z145x2_f4_m28 took about
  13 minutes, longer than perm_sat's own final call.
- **Near-null: kissat.** Kissat 4.0.4 proved that same CNF UNSAT in 521 s wall (464 s CPU) under the same load.
  That is about 1.5x faster than CaDiCaL's one-shot run, but no faster than perm_sat's incremental final call. A
  different solver would not change which families finish.
- A rejected certificate used to leave its CNF and proof in the temp directory (24 of them, 369 MB, from the
  rejection tests). They are now always removed.

**Second pass at 600 s: a longer limit buys little.** On the M1, 4 of 125 completed (all certified, 0 zeros), and
121 still timed out, using 20.6 core-h. On the M4, 30 of 370 completed (all certified, 0 zeros), using 59.2 core-h.
That is 34 of 495 (7%) for ten times the time. **Set A now stands at 1,881 of 2,342 certified, with 461 timeouts at
600 s and 0 zeros.** Hardness does not follow m: z145x2_a12_e1-3 (m = 73) times out after only 287 iterations, at 2 s a call,
while z57x5_f2_m7-11 (m = 186) completes in 391 s. Two probes on the M1:
- CaDiCaL's `default` configuration in place of `plain`, at 600 s, on 4 timeouts. Three of them make few, slow
  calls, where inprocessing might pay. **Null:** all 4 still timed out, with about the same iterations
  (257 / 1,306 / 307 / 5,139 against 287 / 1,263 / 289 / 4,789 under `plain`).
- A 3 h limit on 3 of the m = 73–75 timeouts, all transitive swap families. **All 3 timed out again** (9.0 core-h).
  For 18 times the time they made only about 1.5 times the iterations: z145x2_m12_s12 went from 4,916 iterations and
  512k clauses at 600 s to 7,376 iterations and 780k clauses at 10,800 s. Each call grows slower as clauses
  accumulate, so no affordable limit closes this tail.

## Wave 3: Z_N on copies of unequal sizes (2026-10-26)

Every family so far has r copies of one Z_q. `perm_families.mixed_family(sizes, f, mults)` lets Z_N act on one copy of
Z_q for each q in `sizes`, each q dividing N = lcm(sizes), plus f fixed points. Translation is x → x + 1 mod q on
every copy, and a multiplier b, a unit mod N, is x → b·x mod q. One example is Z_282 on orbits of 141 + 94 + 47.
- Under translation, a copy of Z_q has ⌊q/2⌋ edge orbits, and two copies are joined by gcd(q, q′) orbits. With a
  small gcd the colouring between two copies is nearly constant. So every two copies must have gcd ≥ QMIN. This is
  a heuristic cut to keep the list small, not a proof that the dropped families have no zeros.
  Equal sizes are block families and are left out.
- `mixed_syms` proposes generators of the uniform multipliers Z_N^*, swaps of adjacent equal copies, and
  fixed-point swaps. It keeps those that preserve the edge orbits. `with_syms` picks it for names `y{N}_…`.
- `perm_families.py --mixed OUT 282 300 20 4` gives **83,051 candidates** in 6 s, with one cyclic multiplier subgroup
  each and an estimated m ≤ 160. Exact m comes from `perm_orbits … 8 0` (27 s):

  | m | ≤ 34 | 35–50 | 51–75 | 76–100 | 101–150 | 151–200 | > 200 |
  |---|---|---|---|---|---|---|---|
  | families | 3,508 | 4,608 | 9,966 | 10,139 | 20,440 | 15,616 | 18,774 |

**Tests: `scripts/test_perm_families.py`, 11 tests.**
- The action on each copy, and the orbit counts ⌊q/2⌋ and gcd.
- A fixed point sees each copy as a single orbit.
- The symmetries preserve the orbits.
- The `y` names parse.
- The generator never emits equal sizes, a wrong lcm or a pair with gcd < 20, and it emits y282_141-94-47.
- perm_sat agrees with brute force on 5 small mixed families at k = 3 and 4, and some of them have zeros.

The three older suites still pass (10, and 19 with 1 slow test skipped).

**Integration sample.** I drew 40 families with m ≤ 100 across the m range and ran them through `run-sat.sh` with a
30 s limit: all 40 completed and CERTIFIED, with 0 zeros. The slowest took 4.6 s, and the total was 17 s. Many close
almost at once: y660_110-66-66-44_f3 needs 8 clauses, because its fixed points are joined in one colour to whole
copies.

**Running: all 28,221 families with m ≤ 100**, at a 60 s limit. The M1 runs `sat-wave3-m1.txt` (9,407 families, 4
jobs) and the M4 runs `sat-wave3-m4.txt` (18,814, 14 jobs) after retry2. M1 `perm_families.py` md5 5cd06146…
matches the M4.

**First results (m ≤ 100).**
- M1: 9,407 of 9,407 families, 9,307 complete and CERTIFIED, 100 timeouts at 60 s, 0 zeros, 4.0 core-h.
- M4: 18,814 of 18,814 families, 18,672 complete, 142 timeouts, 0 zeros, 5.2 core-h. But **77 certificates were
  REJECTED** ("lrat-check did not verify the proof"), so that run is marked INCOMPLETE. The M4's share of
  101 ≤ m ≤ 150 was stopped before it started, because run-sat.sh deletes rejected certificates too.

### Fixed: lrat-check overflowed its clause table on tiny certificates (2026-10-27)

- **Symptom.** All 77 rejected families had 1 iteration and 4 clauses: y924_154-132 (29), y660_220-66 (28), y260_260-26 (16)
  and y660_165-132 (4). Re-running y924_154-132_a193 reproduced it: drat-trim CERTIFIED the certificate, and
  lrat-check rejected it. The CNF is `1`, `5`, `-5` and two 6-literal clauses. CaDiCaL's proof is the single
  correct line `6 0 2 3 0`, and lrat-check exits 139 (segfault) on it. Its output is buffered, so nothing is printed.
- **Root cause (AddressSanitizer).** A heap overflow in `addClause`. The clause table starts at 2·nCls ints and
  grows 1.5x once when a clause does not fit. A clause takes size + 1 entries, and with 5 clauses (10 ints) a 7-entry
  clause at offset 9 needed 17 ints, but the table grew to only 15. On the M1 the same binary also crashes on this
  input. Its 0 rejections were luck: elsewhere, small overruns can land in malloc padding.
- **Who it can affect.** A clause has at most 29 entries, so a CNF with 30 or more clauses starts at 60 ints or
  more and can never overflow. Only certificates with **≤ 28 clauses** were checked under undefined behaviour.
  drat-trim (set B and the early set A) is unaffected.
- **Fix.** `tools/drat-trim/lrat-check.c` grows the table to at least tableSize + size + 1 (a 2-line patch,
  marked in the source; the original is in the scratchpad `psat/lrat-check.c.orig`). The source md5 is
  3abd74d3…, rebuilt with `cc -O2` on both machines. Under ASan the fixed checker gives `c VERIFIED` with no error.
- **Test** `test_a_tiny_certificate_with_long_clauses_is_certified`: perm_sat on y924_154-132_a193, then the
  checker. It was RED ("REJECTED: lrat-check did not verify the proof") and is now GREEN. Suites: test_perm_sat 20
  (1 slow test skipped), test_perm_families 11, on both machines.
- **Re-check.** Every completed family with ≤ 28 clauses checked by lrat-check is re-run and re-checked with the
  fixed checker (`sat-recheck-tiny.txt`, **11,214 families**). They come from set A2 (293), set A c000–c001 (91),
  wave 3 on the M1 (3,614) and wave 3 on the M4 (7,216, including the 77). The retries had none. Until the re-check
  passes, those families do not count as certified.
  **Passed (01:02Z): 11,214 of 11,214 complete and CERTIFIED by the fixed lrat-check, 0 rejected, 0 zeros
  (0.1 core-h).**

**RESULT, wave 3 with m ≤ 100: 27,979 of 28,221 families certified (M1 9,307, M4 18,672), 242 timeouts at 60 s,
0 zeros.** Set A stays at 1,881 of 2,342.

### Wave 3, 101 ≤ m ≤ 150 (2026-10-27)

The band of 20,440 families is split two thirds to the M4 (`sat-wave3b-m4.txt`, 13,626 families, 14 jobs) and one
third to the M1 (`sat-wave3b-m1.txt`, 6,814 families, 4 jobs), at a 60 s limit.
- **M4 (01:58Z): 13,626 of 13,626 families, 10,917 complete and CERTIFIED (0 rejected), 2,709 timeouts, 0 zeros,
  54.9 core-h.** That run had the fixed lrat-check from the start.
- The timeout rate climbs with m:

  | m | 100–109 | 110–119 | 120–129 | 130–139 | 140–149 | 150 |
  |---|---|---|---|---|---|---|
  | families | 2,575 | 2,879 | 2,820 | 2,594 | 2,492 | 266 |
  | timeouts at 60 s | 9.7% | 15.8% | 18.8% | 25.5% | 29.6% | 28.6% |

- Timeouts are most of the cost: 2,709 × 60 s is 45 of the 54.9 core-h. Families that complete are mostly fast.
  For m ≥ 140, the median is 1.0 s, the 90th percentile 13 s, the 99th 49 s, and only 4% take 30–60 s.
  A timeout has a median of 5,913 iterations at 60 s, against 144 for a family that completes.
- **M1 (2026-10-27 09:45Z): 6,814 of 6,814 families, 5,402 complete and CERTIFIED, 1,412 timeouts, 0 zeros,
  29.2 core-h.** It started before the lrat-check fix, so its 678 completed families with ≤ 28 clauses were re-run
  and re-checked with the fixed checker (`sat-recheck-tiny-3b.txt`): **678 of 678 CERTIFIED**.
- **RESULT, 101 ≤ m ≤ 150: 16,319 of 20,440 families certified (M4 10,917, M1 5,402), 4,121 timeouts at 60 s,
  0 zeros.**

**Running: 151 ≤ m ≤ 200** (15,616 families). The M4 runs `sat-wave3c-m4.txt` (10,410, 14 jobs) and the M1 runs
`sat-wave3c-m1.txt` (5,206, 3 jobs), both on the fixed checker.
- M4 share done (2026-10-27 13:19Z): 5,903 of 10,410 certified, 4,507 timeouts, 0 zeros, 88.4 core-h.
- M1 share done (18:50Z): 2,964 of 5,206 certified, 2,225 timeouts, 0 zeros, 42.8 core-h. **17 families are
  missing:** the M1's disk filled (~4 GB of certificates per 60 s chunk, 3 chunks at once, plus a Cayley shard
  beside them). perm_sat died in chunks c010 and c011 with empty .err files, and the checker REJECTED the 2
  certificates that were cut short. The re-run (`sat-wave3c-redo.txt`, 60 s) certified 8 of the 17; 9 timed out.
- **RESULT, 151 ≤ m ≤ 200: 8,875 of 15,616 certified, 6,741 timeouts at 60 s, 0 zeros.**

## Hard-tail probes (2026-10-27)

**The profile.** A 15 s `sample` of y235_235-47_f1_a189 (m = 143, 92 symmetries, a 60 s timeout) is about 95%
CaDiCaL `propagate`. The clique search is under 1%. By 60 s that family holds 984k clauses.

**Clause lengths (L = parts a clause's K_8 spans).** These come from perm_sat certificates written to the scratchpad
(`lenprobe/cl_len.py`):

| family | m | status at 60 s | clauses | shortest | median | L ≤ 4 |
|---|---|---|---|---|---|---|
| y840_140-120-20_f2_a401 | 148 | complete, 2.2 s | 61,472 | 2 | 18 | 120 |
| y235_235-47_f1_a189 | 143 | timeout | 983,940 | 5 | 17 | 0 |

- The easy family has very short clauses, which cut the space quickly.
- The hard family's shortest clauses (46 of length 5, 1,288 of length 7, none of length 6) are not all found early.
  Length-7 clauses were still being found in the last tenth of the run (`lenprobe/cl_when.py`).
- A count-only bound does not explain the hardness. Summing 2^-L over the hard family's clauses gives 117, far above
  the 1 that a cover needs. The clauses overlap heavily, and the difficulty is in the resolution, not the count.

**Null: preloading every short clause (`perm_sat_pre`, `PERM_SAT_PRELOAD=L`).** This experimental copy of perm_sat
enumerates, before the first solve, every set of at most L parts whose union holds a K_8. Each set comes from the
representative of its least vertex orbit, with the other vertices in increasing order. The clauses go in for both
colours and with all their images.
- On the hard family, L ≤ 5 found 23 part sets (46 clauses, the same ones CEGAR finds) in 0.13 s. L ≤ 6 found 92 in
  0.9 s, and L ≤ 7 found 4,140 (8,280 clauses) in 4.4 s. All three still timed out at 60 s.
- On 10 families that complete in 25–60 s (m 130–148), run side by side at 120 s, the solve after a L ≤ 7 preload was
  about 1.6–2.4x faster. But the enumeration itself took 11–47 s (those families have up to 8 vertex orbits), so the
  whole run was **1.9x slower** (geometric mean). Even a free enumeration would only match doubling the time limit,
  and the 600 s retry already showed that a longer limit buys little.

**Symmetry images are essential.** The same 10 families with the symmetry section removed: 8 of 10 timed out at
120 s, against completion in 10–35 s with their symmetries (geometric mean at least 5.5x slower). Without images they made 9–31x more
iterations, each one cheaper, and still ran out of time. The images do far more than they cost in propagation. The next probe asks whether the families have
symmetries that `mixed_syms` does not propose.

**Null: cube-and-conquer (`PERM_SAT_CUBE`).** `perm_sat_pre` can solve only the cube where given part literals hold;
the 2^d sign patterns of d parts cover the family. On tiny families the cubes' zeros add up to the family's
(y6_6-3_a5 at k = 4: 12 = 12). The probe (`cube/cube_run.py`) scouts a family for 10 s and splits on the 3 parts that
occur in most clauses. Each full run and its cubes ran side by side:

| family | m | full run | 8 cubes, CPU incl. scout | longest cube |
|---|---|---|---|---|
| z142x2_a5 | 60 | 134 s, 2,289 it | 159 s | 44.6 s, 3,861 it |
| z148x2_a47 | 79 | 98 s, 3,551 it | 123 s | 18.8 s, 3,190 it |
| z145x2_m86-99_s144 | 61 | 101 s, 2,931 it | 92 s | 15.6 s, 3,208 it |

Each cube needed about as many iterations as the whole family, so splitting saves no work; it only spreads one family
over more cores. The screen already keeps every core busy with separate families, so this buys nothing there.

**Mixed, not adopted: symmetries that act on one copy only.** `mixed_syms` proposes uniform units, copy swaps and
fixed-point swaps. A mixed family has more:
- **local units:** x → u·x on copy i alone, where u is a unit mod q_i and u ≡ 1 mod gcd(q_i, q_j) for every other copy j;
- **local shifts:** x → x + s on copy i alone.

`lsym/local_syms.py` proposes both and keeps only those that preserve the edge orbits. Every one of the 10 near-limit
families gained 2–7 generators. The paired A/B ran the production binary at 120 s:

| family | symmetries | before | after |
|---|---|---|---|
| y160_160-80-40_f3_a33 | 96 → 4,096 (cap) | 11.6 s | 58.4 s, 1.9M clauses |
| y189_189-63-21-21_a109 | 72 → 4,096 (cap) | 17.3 s | timeout, 1.8M clauses |
| y148_148-74-74_f1_a31 | 18 → 72 | 12.1 s | 29.4 s |
| y1680_140-80-60_f4_a629 | 2,304 → 4,096 | 17.7 s | 19.7 s |
| y126_126-126-42_f1_a25 | 24 → 864 | 24.0 s | 18.9 s |
| y520_130-104-52_f1_a233 | 24 → 192 | 18.1 s | 10.1 s |
| y1440_120-96-72_a71 | 24 → 96 | 24.2 s | 8.9 s |

y246, y290 and y252 kept their group size; their times moved by up to 40% in both directions, because a different
generator order changes the CEGAR trajectory. That is the noise floor of this comparison. Over all 10 families the
geometric mean is **1.32x slower**.

More symmetry cuts iterations (y160: 5,621 → 1,695), but each mono K_8 then adds up to 2 × 4,096 clauses, and
propagation pays for all of them. Eager images have an optimum group size, and these families mostly sit near it
already. Using a big group well needs images added lazily inside the solver (symmetric propagation through a user
propagator), which the cadical 0.1.16 crate does not expose.

**Where this leaves the hard tail.** Eight levers have now come back null or a constant factor at best:
- a 10x and an 18x longer limit;
- CaDiCaL's default configuration;
- kissat;
- lex-leader symmetry breaking;
- preloading short clauses;
- dropping the symmetry images;
- cube-and-conquer;
- adding more symmetries.

Timeouts are reported as **not screened** and kept in their lists. The screen moves on to families where CEGAR
closes quickly: the rest of wave 3, then new group classes with small m.

## Prime-power fields (2026-10-27)

**Why.** The cyclotomic sweep covered prime orders up to 1,021, and the Cayley screen covered every group of order
282–300 up to m = 26. **F_q with q = p^k, k > 1 and q > 300 was never screened**: 343, 361, 512, 529, 625, 729,
841, 961 and 1,024. 289 = 17² was covered up to m = 26 by the Cayley screen and is redone here above that.

**Families** (`scripts/field_families.py`). Vertices are F_q, and A = {x → h·x + b : h ∈ H}, with H = ⟨g^e⟩ the
subgroup of index e in F_q^*. An edge uv lies in the orbit of the class of v − u, merged with the class of u − v, so
the colourings are exactly the unions of cyclotomic classes, and index 2 is the Paley graph. The `_F` variant adds the
Frobenius x → x^p to A, which merges classes i and p·i mod e: fewer parts, a subset of the colourings.
- Elements are ints whose base-p digits are coefficients over F_p, in the basis 1, x, …, x^(k−1). The polynomial is
  the first monic one under which x has order q − 1, which is only possible if it is primitive.
- Symmetries for perm_sat: multiplication by g, and the Frobenius when it is not in A. **When it is in A, multiplication
  by c normalises A only if c^(p−1) ∈ H** (c·x^p·c^(−1) = c^(1−p)·x^p), so the symmetry is g^t for the least t with
  e | t(p − 1).
- Every family with m ≤ 200 was generated: 107 for 289 ≤ q ≤ 512, and 218 for 513 ≤ q ≤ 1,024 (104 plain,
  114 Frobenius). n > 512 needs `perm_sat_wide`, a copy of perm_sat with WORDS = 16 (n ≤ 1,024). It gives output
  identical to perm_sat's on the small test families and on f289_e16.

**Bug caught by perm_sat's own guard.** The first run gave every Frobenius family multiplication by g, which splits
edge orbits unless e | p − 1. perm_sat refuses a symmetry that splits an orbit, so each chunk stopped at its first
bad family: 59 of 107 families ran and 48 Frobenius families were missing. Nothing wrong was certified. The test that
should have caught it only covered plain families; the new one (`test_the_symmetries_preserve_the_orbits_under_frobenius`)
failed on F_49, e = 16, before the fix.

**Tests** (`scripts/test_field_families.py`, 12):
- Field: the primitive element has order q − 1, distributivity holds, and the Frobenius is an automorphism.
- Families: the edge orbits are the cyclotomic classes (pairs i, i + e/2 merge when −1 ∉ H), and the symmetries preserve
  the orbits, with and without the Frobenius. Index 2 gives the Paley graph, the Frobenius merges classes, and
  `with_syms` passes a field family through unchanged.
- Search: perm_sat's zeros equal brute force at k = 3 and 4 on 7 small field families, with zeros present, and
  Paley(17) is the only zero at k = 4.

**Short-clause preload, null here too.** f289_e48 (m = 48) times out at 600 s with 312 iterations, and 88% of the time
is in CaDiCaL propagate, as for the Z_N hard tail. A random K_8 meets about 21 of its 48 classes, but a K_8 inside an
F_17-line meets at most 8. Preloading every part set of at most 8 parts that holds a K_8 (8,022 sets, 16,044 clauses,
37.6 s) still timed out at 600 s, after 261 iterations.

**RESULT, 289 ≤ q ≤ 512 (2026-10-27 09:20Z): 107 families, 87 complete and CERTIFIED, 0 zeros, 20 timeouts at 600 s**
(3.5 core-h). The 48 Frobenius families were rerun after the fix.

| q | A | families | certified | timeouts | largest m certified | smallest m timed out |
|---|---|---|---|---|---|---|
| 289 | plain | 17 | 12 | 5 | 36 | 48 |
| 289 | with Frobenius | 17 | 15 | 2 | 40 | 80 |
| 343 | plain | 11 | 7 | 4 | 19 | 57 |
| 343 | with Frobenius | 11 | 9 | 2 | 21 | 59 |
| 361 | plain | 23 | 18 | 5 | 45 | 60 |
| 361 | with Frobenius | 23 | 21 | 2 | 54 | 99 |
| 512 | plain | 2 | 2 | 0 | 73 | — |
| 512 | with Frobenius | 3 | 3 | 0 | 59 | — |

Field families go hard at a much lower m than Cayley or Z_N families: every plain family from m = 48 up timed out.
f512_e73 (m = 73) closes in one iteration: H = F_8^* there, so the subfield F_8 is a K_8 inside one class, and by multiplication by g every class holds one. Each certified Frobenius family
covers only the Frobenius-invariant colourings of the plain family with the same e, so the timed-out plain families
remain open. The 218 families for 513 ≤ q ≤ 1,024 are deferred behind the Cayley partitions below, which sit nearer
n = 282 and close far more often.

## Cayley partitions above m = 26 (2026-10-27)

**Why.** The Cayley screen ([`2026-10-13-cayley-screen.md`](2026-10-13-cayley-screen.md)) enumerated every ⟨φ, inversion⟩-orbit partition of every
group of order 281–300, but only up to m = 26: exhaustive enumeration costs 2^(m−1) unions. perm_sat does not
enumerate, and in a 60-family sample of these partitions it closed most of them up to m ≈ 65 in under 2 s.
These are Cayley colourings, the classical source of Ramsey lower bounds, at n = 282–300: the unscreened class
nearest the record.

**Families** (`scripts/gap_cayley_families.g`). For each group G and each Aut(G)-class representative φ, the
partition of G − {e} into ⟨φ, inversion⟩-orbits, kept if 27 ≤ m ≤ 100 and new for the group.
- **A:** left multiplication by a small generating set of G, plus φ. A acts on an edge {x, y} through x^(−1)y up to
  inversion, so its edge orbits are exactly the parts. Vertex v is `AsSSortedList(G)[v + 1]`, as in `gap_tables.g`.
- **Symmetries:** up to 8 generators of the centraliser of φ in Aut(G). GAP has it from the class computation, and it
  maps ⟨φ⟩-orbits to ⟨φ⟩-orbits while commuting with inversion.
- **Names:** `c{N}_{id}_{j}_m{m}`, where j is the class's position in `ConjugacyClasses(Aut(G))`.
- About 150 partitions per order-288 group, so roughly 200k families and 2 GB. `scripts/cayley_shards.py` streams them
  into shards of 2,000, lowest m first.
- `results/cayley-families/run-shards.sh JOBS MAXSEC` claims each shard with an atomic mkdir, which can be on another
  host via `CLAIM_SSH`. It runs the shard through run-sat.sh, so every complete family is certified, then deletes
  the copies and gzips the shard.
- Order 281 is Z_281: its 3 partitions in range (m = 28, 35, 70) each contain Paley(281) as a union. They are
  the end-to-end positive control.

**Tests** (`scripts/test_cayley_families.py`, 9; GAP runs inside the tests):
- Every group of order 16 gets families.
- For orders 16, 18 and 21, each edge orbit's set of x^(−1)y is exactly one ⟨φ, inversion⟩-orbit, and together they
  partition G − {e}.
- The other generators are left multiplications.
- The symmetries are automorphisms (checked on the whole multiplication table) that preserve the orbits.
- Partitions are distinct within a group and inside the m range, and the name's `_m` suffix equals the edge-orbit
  count.
- `with_syms` passes `c…` lines through unchanged.
- The shards hold every family exactly once, lowest m first.
- **Search:** perm_sat's zeros equal brute force for orders 5 and 13 (k = 3) and 16 and 17 (k = 4), with
  symmetries, and with zeros present.
- Mutation-tested: centraliser replaced by all of Aut(G) (caught by the symmetry test), and right instead of left
  multiplication (caught by two tests).

**Sample** (60 random families from orders 282, 289 and 288, ids 1–20 and 1,040–1,045; 60 s each): 51 complete, 9 timeouts,
0 zeros. The median time was 0.46 s, and every family with m ≤ 65 closed in under 2 s. All timeouts had m ≥ 68.
Certificate checks took 0.1–2.3 s each.

**Positive control passed (2026-10-27 09:24Z).** Shard s0000 (m 27–30), 2,000 families, ran in 3 min on 2 jobs:
2,000 complete and CERTIFIED. Its only zero is `c281_1_49_m28`, whose red graph checks independently as strongly
regular (281, 140, 69, 70), i.e. Paley(281). The pipeline finds the known needle through the GAP export, perm_sat and
the checker. The run continues at 10 s per family: runner A with 2 jobs, then runner B with 14 once wave3c-m4 ends.

**Progress at 13:20Z.** Shards s0000–s0029 (m 27–55) plus the M1's s0105 (m = 100): 60,872 families, 59,860 certified,
1,012 timeouts, 0 zeros beyond Paley. Below m = 48 a shard has at most 2 timeouts. At m = 100 the picture flips:
s0105 certified 25 of 872, and the 25 that closed all have large symmetry groups (144–1,728 elements). The timeouts
mostly have 128–384. The 60 s pass on the timeouts should start at low m and measure its conversion rate before
going further.

**Null: the full normaliser as symmetries (2026-10-27).** The export keeps only the first 8 of GAP's centraliser
generators, and 757 of s0105's 872 lines have exactly 8. So the symmetry group can be a proper subgroup, and the
normaliser of ⟨φ⟩, which also permutes the parts, can be larger still. The probe (`results/cayley-families/sym-probe/`):
- `probe.g` rebuilt φ from each family line and wrote a small generating set of N_Aut(G)(⟨φ⟩), for 50 random 10 s
  timeouts: 30 from s0105 (m = 100) and 20 from s0027 and s0029 (m 53–55).
- In 14 of the 50 the group acting on the parts got bigger. Truncation halved it (192 → 384) or more (864 and
  1,728 → the 4,096 cap); the normaliser doubled it where φ has order 3, 4 or 6.
- Paired run of those 14 at 30 s, both arms at once on the loaded M4: old 4 complete, new 4 complete, the same
  four. The times were 8.5 → 8.0, 5.7 → 8.0, 9.6 → 8.2 and 8.4 → 0.9 s. **0 of the 10 timeouts converted.**
- This repeats set A's "extra symmetries" null. The export is left as it is: fewer symmetries is still sound.

**60 s conversion probe (M1, 2026-10-27 19:05–20:42Z).** 274 of the 10 s timeouts, sampled up to 60 per m band
(`results/cayley-families/t60-probe/`): 138 complete and CERTIFIED, 0 zeros.

| m | 27–50 | 51–60 | 61–70 | 71–80 | 95–100 |
|---|---|---|---|---|---|
| certified at 60 s | 14 / 34 | 37 / 60 | 39 / 60 | 40 / 60 | 8 / 60 |
| median time of those | 18.6 s | 23.7 s | 17.4 s | 18.0 s | 39.6 s |

The 60 s pass therefore pays off at m ≤ 80, at about 40 s per family, and much less near m = 100. The disk-full
losses were also re-run there:
- wave3c: 17 families, 8 certified, 9 timeouts.
- Cayley s0102: 88 families, 2 certified, 86 timeouts.

**60 s pass 1: every remaining timeout with m ≤ 80** (8,622 families, m 51–80, in `results/cayley-families/t60/`
as 18 batches of 500; `run-batches.sh DIR JOBS MAXSEC` is run-shards.sh for batches).
- The M4 runs b0000–b0014 with two runners of 8 jobs, once its 10 s shards finish.
- The M1 runs b0015–b0017 with 3 jobs once its last 10 s shard, s0100, finishes; they are pre-claimed on the M4.
- s0098 and s0099 moved from the M1's share to the M4's, because at 10 s and m ≈ 95 the M1 needs ~2.5 h per shard
  to certify about 100 families.

**Progress at 23:10Z.** 97 of 106 shards done (s0000–s0083, s0085–s0090 on the M4; s0100–s0105 on the M1, with
s0102's 88 lost families re-run): 190,872 families, 154,906 certified, 35,965 timeouts at 10 s, 0 zeros beyond Paley.
The M1's six shards at m 95–100 certified 422 of 10,872 (3.9%). s0084 and s0091 are running and s0092–s0099 are
queued on the M4. The M1 started its 60 s batches at 23:04Z, with 14 GB free.

**RESULT, Cayley 10 s pass (done 2026-10-28 05:30Z): all 210,872 families run, 156,428 complete and CERTIFIED,
54,444 timeouts, 206 core-h. The only zero is the Paley control `c281_1_49_m28`.** Timeouts by m: 34 at 27–50, 8,802
at 51–80, 30,778 at 81–94 and 14,830 at 95–100.

**60 s pass 1, M1 share done (2026-10-28 04:21Z).** b0015–b0017 (m 75–80, 1,122 families, 3 jobs): 681 complete
and CERTIFIED (61%), 441 timeouts, 0 zeros, 10.9 core-h. Results are in `t60/m1/`. The M1's free disk went 13 → 10 GB
during the run, so ramsey-sat's peak was about 3 GB. A further 4 GB vanished at 03:31Z and stayed after the run
ended; that came from outside ramsey-sat.

Runner-tail lesson: the M4 chain started pass 1 only when *both* 10 s runners had exited. The 14-job runner ran out
of shards at ~02:00Z while the 2-job runner still had s0099 (about 2.7 h at 2 jobs), so 14 cores sat idle for 2.4 h.
Since 04:22Z each 10 s runner hands over to a 60 s runner with the same job count as it exits.

**RESULT, 60 s pass 1 (done 2026-10-28 11:07Z): 5,936 of 8,622 complete and CERTIFIED (69%), 2,686 timeouts,
0 zeros, 75.6 core-h** (M4 5,255 of 7,500; M1 681 of 1,122).

| m | 51–55 | 56–60 | 61–65 | 66–70 | 71–75 | 76–80 |
|---|---|---|---|---|---|---|
| certified at 60 s | 81 / 145 | 149 / 209 | 653 / 832 | 1,171 / 1,549 | 1,975 / 2,942 | 1,907 / 2,945 |

- Completion times: 1,877 under 10 s, then 1,276 at 10–15 s, 799 at 15–20, 892 at 20–30, 478 at 30–40, 355 at 40–50,
  132 at 50–55 and 127 at 55–60. The density falls only slowly near 60 s (about 25 per second), so a longer budget
  should still convert a good share of the 2,686.
- **The under-10 s completions were load timeouts.** Matched against their 10 s records, the 1,877 reached
  practically the same iteration count (median ratio 0.98; e.g. c288_176_40_m51 timed out at 10 s after 1,027
  iterations and finished in 9.2 s after 1,027). The 10 s pass ran at load 18–23 on 16 cores (12 P + 4 E), and the
  budget is wall-clock. That cost no soundness, only some reruns.

**60 s pass 2: the 30,778 timeouts with 81 ≤ m ≤ 94** (`results/cayley-families/t60b/`, sorted by m).
- The M4 takes b0000–b0052 (26,378 families, m 81–93, 500 per batch) behind pass 1.
- The M1 takes b0053–b0074 (4,400 families, m 93–94, pre-claimed on the M4), started 04:24Z with 3 jobs. Its
  batches hold 200 families, so each chunk holds about 17 families' certificates, given its 8 GB of free disk.
- First M1 results (m 93–94, 6 batches by 11:18Z): 268 of 1,200 certified (22%).

**Queued behind pass 2 on the M4** (`chain-seq.sh`, each runner moves on as it finishes, so neither idles behind
the other):
- `t300/`: the 2,770 families with m ≤ 80 still open after 60 s (2,686 from pass 1, 84 from the probe), at **300 s**,
  in 12 batches of 250.
- `t60c/`: the 14,770 10 s timeouts with m ≥ 95, minus the 60 probe families, at 60 s, in 30 batches of 500.
  The probe's 52 timeouts at 60 s in that band wait for a longer pass.

**Pass 2, M1 share done (2026-10-29 06:15Z).** b0053–b0074 (m 93–94, 4,400 families): 822 complete and CERTIFIED
(19%), 3,578 timeouts, 0 zeros, 63.9 core-h. Results are in `t60b/m1/`. The M4's share so far (36 of 53 batches,
06:20Z): 5,903 of 18,000 certified (33%), falling with m from 48% at m = 81 to 17% at m = 90.

The M1 then took the top of `t60c/`, b0021–b0029 (4,270 families, m ≈ 99–100, pre-claimed on the M4), started
06:23Z with 3 jobs. Its disk was back to 31 GB free after a cache cleanup the owner approved.

**RESULT, 60 s pass 2 (done 2026-10-29 14:27Z): 8,326 of 30,778 complete and CERTIFIED (27%), 22,452 timeouts,
0 zeros, 425.8 core-h** (M4 7,504 of 26,378; M1 822 of 4,400).

| m | 81 | 82 | 83 | 84 | 85 | 86 | 87 | 88 | 89 | 90 | 91 | 92 | 93 | 94 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| certified % | 48 | 54 | 49 | 35 | 37 | 28 | 29 | 24 | 21 | 20 | 22 | 17 | 18 | 17 |

The yield is about 20 certificates per core-hour, against 78 for pass 1. The M4 started `t300/` at 14:27Z.

The M4's free disk fell from 134 GB (10-28 04:20Z) to 52 GB (10-29 15:48Z). The screen is not the cause:
`results/` holds 8.7 GB, the 300 s chunks under 200 MB, and the OrbStack VM 21 GB. There are no APFS snapshots and only
1.3 GB of deleted-but-open files. Everything a non-privileged `du` can read adds up to about 345 of the 909 GB in use,
so the growth is somewhere that needs Full Disk Access to see. A monitor alerts below 20 GB.

**M1 share of `t60c/` done (2026-10-30 09:15Z).** b0021–b0029 (m 99–100, 4,270 families): 307 complete and
CERTIFIED (7.2%), 3,963 timeouts, 0 zeros, 67.9 core-h. Results are in `t60c/m1/`. It then took b0019–b0020
(`t60c2/` on the M1, pre-claimed here).

**300 s pass on m ≤ 80, so far (10 of 12 batches, 09:40Z): 1,412 of 2,520 certified (56%), 0 zeros.** Completion
times: 38 under 60 s, which are load timeouts again; 723 at 60–120 s, 335 at 120–180, 193 at 180–240 and 123 at
240–300. Unlike the set-A hard tail, where 10x and 18x limits bought little, Cayley families keep converting as the
limit grows.

**Yield per pass** (certificates per core-hour): 60 s on m ≤ 80, 78.5; 60 s on m 81–94, 19.6; 300 s on m ≤ 80, 9.8;
60 s on m ≥ 95, 6.7.

**Null: isomorphic duplicate families (2026-10-30).** The export keeps one family per Aut(G)-class of φ and drops
identical partitions. But when φ^k (k prime to the order) is not conjugate to φ, the class of φ^k yields a family
isomorphic to φ's that need not be identical, so an open family might have a certified twin.
- `iso-probe/iso.g` tests every pair with equal part-size profile and equal order. It merges a pair only if
  `RepresentativeAction` finds ψ with ψ⁻¹φ_i^kψ = φ_j and ψ maps φ_i's parts exactly onto φ_j's.
- On the three groups with the most open families (c288_669, c288_667 and c288_650; 954 families, |Aut| = 768 each):
  832 candidate pairs, **0 duplicates**.
- The ceiling is low anyway: 33,368 of the 37,822 open families (88%) have φ of order 2, which has no other generator.

**Queued: 300 s on the 22,452 pass-2 timeouts** (`t300b/`, 90 batches of 250, sorted by m). The M4 starts it as each
runner finishes `t60c/`. The M1 takes every 7th batch (b0006, b0013, …, b0083: 12 batches, 3,000 families,
pre-claimed here), so both machines move up in m together, starting when its `t60c2/` ends. At an estimated
5–7 certificates per core-hour this is the largest job so far, about 1,600 core-h.

**RESULT, 300 s on m ≤ 80 (done 2026-10-30 07:15Z): 1,551 of 2,770 complete and CERTIFIED (56%), 1,219 timeouts,
0 zeros, 159.3 core-h, 9.7 certificates per core-hour.**

| m | 46–50 | 51–55 | 56–60 | 61–65 | 66–70 | 71–75 | 76–80 |
|---|---|---|---|---|---|---|---|
| certified at 300 s | 3 / 20 | 55 / 75 | 34 / 72 | 114 / 189 | 267 / 389 | 505 / 980 | 573 / 1,045 |

- Completions by minute: 48 under 60 s (load timeouts), 780 in the second minute, then 369, 216 and 138.
- The survivors fall off as a power law, S(t) ∝ t^−0.5. Between successive minutes the log-log slope is −0.49,
  −0.52, −0.51 and −0.48.
- If that holds, 1,500 s would certify about 670 of the 1,219 for about 250 core-h (2.7 per core-hour), and
  3,000 s about 830 for 440 core-h.
- An exponent of 0.5 means the mean runtime is infinite, and longer limits alone never finish the tail. That is
  the classic heavy-tail signature where randomised restarts pay, but only if the spread is run to run rather than
  instance hardness. perm_sat is deterministic, so the data so far cannot tell the two apart.

**Timeout certificates reaped early (2026-10-30 13:18Z).** At 300 s a chunk's timeout certificates come to gigabytes
(60 s timeouts at m = 97 are already 5–53 MB each), and run-sat.sh keeps them until the chunk's perm_sat exits.
- A timeout is never counted as screened, and checking its certificate only re-checks its zeros. So a timeout with
  no zeros carries nothing in its certificate.
- `results/cayley-families/reap-timeout-certs.py DIR WAITLOG...` deletes those certificates every 30 s. It acts only
  while the chunk's perm_sat has families still unreported; after that, run-sat.sh's check loop owns the chunk.
- It runs on `t60c/` and `t300b/` on the M4, and on `t60c2/` and `t300b/` on the M1. Its first sweep freed 1.9 GB on
  the M4 and 1.2 GB on the M1.

**M1 disk (2026-10-30 15:30Z).** Free space fell from 10 to 3 GB in one step between 15:00Z and 15:05Z, while
ramsey-sat held about 100 MB there. macOS was staging a software update (`/Library/Updates`, since 12:28Z) and
purging assets for room. Without the reaper, t60c2 would have held 11.7 GB more. The M1's `t300b/` share now runs
through `run-batches-guarded.sh` (via `chain-guarded.sh`), 2 jobs, which claims a batch only with ≥ 8 GB free.

**Null: random restarts (relabel probe, 2026-10-30).** `results/cayley-families/relabel-probe/` (`make.py`, `run.sh`,
`analyse.py`). perm_sat is deterministic, so a random vertex relabelling π stands in for a seed. Every permutation in
the family line becomes πgπ⁻¹, which gives an isomorphic family whose parts are numbered and searched in a different
order. The sample was 10 families that completed in 120–300 s at 300 s and 10 that timed out, each with 4
relabellings, run at 300 s on the M1 with 2 jobs and no certificates.
- The 14 relabellings that completed needed **0.90×** the original's iterations (geometric mean, range 0.73–1.02).
  Wall time varied 2.6× at a similar iteration count (M1 P-cores against E-cores).
- **0 of 40** relabellings of the timed-out families completed. Their iteration counts at 300 s were close to the
  originals'.
- So the heavy tail is instance hardness, not run-to-run luck, and a restart portfolio buys nothing. Each family
  needs roughly a fixed number of CEGAR iterations, whatever the labelling.

**Testing: more cliques per union (`perm_sat_multi`, `PERM_SAT_MULTI=K`).** Every Cayley family is vertex-transitive,
so it has one representative, and perm_sat takes at most one clique per colour from each union. The multi-orbit
families it was tuned on get one per representative.
- `src/bin/perm_sat_multi.rs` takes up to K per colour. Each extra clique is searched in the union's colour class
  minus one part of a clause already taken, so its clause is new. It is shrunk and imaged like the first.
- K = 1 reproduces perm_sat exactly: identical output on 5 families. perm_sat's md5 is unchanged.
- `test_perm_sat.py` passes at K = 1. At K = 4 and 8 the one failure is the fixture that pins the tiny family's clause
  count at 4 (K = 4 gives 6). That certificate is still CERTIFIED.
- On 5 easy m = 60 families, K = 4 took **3.7–4.3× fewer iterations** with about the same clause count. All 5 K = 4
  certificates were CERTIFIED by lrat-check.
- The A/B ([`results/cayley-families/multi-ab/`](../solver-and-machines/clauses-per-conflict-1.md)) runs the 20 relabel-probe families at K = 1, 4 and 16, 300 s, on the
  M1 with 3 jobs. A family's configurations run side by side.

**RESULT, 60 s on m ≥ 95 (`t60c/`, done 2026-10-30 17:20Z): 1,234 of 14,770 complete and CERTIFIED (8.4%), 13,536
timeouts, 0 zeros, 235.7 core-h, 5.2 certificates per core-hour** (M4 b0000–b0018; M1 b0019–b0029, in `t60c/m1/`).

| m | 95 | 96 | 97 | 98 | 99 | 100 |
|---|---|---|---|---|---|---|
| certified at 60 s | 481 / 3,284 | 93 / 1,948 | 206 / 2,908 | 113 / 1,471 | 188 / 3,337 | 153 / 1,822 |

The reaper freed 52 GB of timeout certificates over this pass on the M4. The M4 started `t300b/` at 17:08Z.
About 37,260 Cayley families remain open:
- 1,219 at m ≤ 80 after 300 s;
- 22,452 at m 81–94 after 60 s (now in `t300b/`);
- 13,536 at m ≥ 95 after 60 s;
- the probe's 52.

**A/B 1 result (2026-10-30 18:40Z, `multi-ab/analyse.py`): modest, not a breakthrough.**
- Iterations fall about 4× at K = 4 and 7–8× at K = 16.
- The clause count at completion hardly moves. For example c288_212_73: 261k at K = 1, 270k at K = 4, 333k at K = 16.
  A family needs roughly a fixed clause set, and propagating it is the cost.
- Wall time on the 10 completing families: **K = 4 is 1.41× faster, K = 16 1.52×** (geometric means). Single
  families range from 0.78× to 2.8×.
- None of the 10 timeouts completed at any K. At 300 s they hold about as many clauses as at K = 1.
- Ten pairs are too few to justify switching the 300 s pass. A/B 2 (`multi-ab2/` on the M1) runs K = 1 against K = 4
  on 30 families from `t300b/b0006` (m = 83, the target population), 4 jobs, 300 s, no certificates.

**A/B 2 result (2026-10-30 19:20Z, `multi-ab2/analyse.py`): K = 4 roughly doubles what 300 s certifies on t300b.**

| 30 families, m = 83, 300 s | K = 1 (perm_sat) | K = 4 |
|---|---|---|
| complete | 6 | **11** |
| complete only at this K | 0 | 5 |
| time on the 6 both complete | 1× | 1.9–209× faster, median 7.7× |

- The geometric mean on the 6 is 8.1×, but one family (c288_659_271, 67 s → 0.7 s) inflates it. Without that family
  it is about 4.3×.
- K = 4 also holds fewer clauses at 300 s on most timeouts (c288_649_304: 1.43M → 1.04M).
- A/B 1 saw less because its families were the residue of a 300 s pass, the hardest left. These are fresh 60 s
  timeouts, which is what t300b holds.
- **Certificates:** 5 m = 83 families went through run-sat.sh at K = 4 (`multi-ab2/certtest/` on the M1). All 5 were
  CERTIFIED with 0 zeros, including c288_639_245, which K = 1 cannot finish in 300 s (K = 4: 86 s). Iterations and
  clause counts matched A/B 2 exactly.

**t300b switched to K = 4 (2026-10-30 19:35Z).** `results/cayley-families/hand-over-claims.sh DIR OLD NEW` claimed
the 75 unclaimed M4 batches in `t300b/claims` and listed them in `t300b/claims-k4.handed`. `t300b/claims-k4` holds a
claim for every other batch. So the K = 1 runners finish their current batches, find nothing left and print
"finished", and no running script was edited.
- Two `chain-seq.sh` chains, 14 and 2 jobs, wait for those runners. They run with `CLAIM_DIR=t300b/claims-k4`,
  `PERM_SAT_BIN=target/release/perm_sat_multi` and `PERM_SAT_MULTI=4`, logging to `run-t300b-m4a-k4.log` and
  `run-t300b-m4b-k4.log`.
- A second reaper watches those logs (`reap-t300b-m4-k4.log`).
- b0000 (K = 1: 52 of 250 certified, 18.7 core-h), b0001 and b0002 stay at K = 1. Their timeouts go to a later K = 4 pass.
- On the M1, the idle guarded runner was stopped before it claimed anything. A/B 3 (`multi-ab3/`) runs first: K = 4
  against K = 8 and K = 16 on 30 families from `t300b/b0013` (m = 85). Then the M1's 12 batches run at K = 4 through
  `chain-guarded.sh`, still needing ≥ 8 GB free.

**A/B 3 result (2026-10-30 21:10Z, `multi-ab3/analyse.py`): K = 4 beats K = 8 and K = 16.**

| 30 families, m = 85, 300 s | K = 4 | K = 8 | K = 16 |
|---|---|---|---|
| complete | 6 | 6 | 5 |
| time vs K = 4 when both complete (geometric mean) | 1× | 0.89× | 0.78× |

- K = 16 loses one family that K = 4 completes (c288_24_138: 113 s at K = 4).
- Neither K = 8 nor K = 16 completes a family that K = 4 times out on.
- Clause counts at 300 s grow with K (c288_246_55: 2.9M at K = 4, 3.6M at K = 8, 3.7M at K = 16). Past 4, the extra
  cliques mostly add propagation cost.
- Only 6 of 30 complete at m = 85, against 11 of 30 at m = 83.
- A/B 4 (`multi-ab4/`, M1, while its t300b share waits for disk) runs K = 2, 3, 4 and 6 on the 30 m = 83 families of
  A/B 2, to place the optimum.

**First K = 4 production batch (2026-10-30 21:55Z): the A/B holds in production.**

| batch | m | K | certified | core-h | certificates per core-hour |
|---|---|---|---|---|---|
| b0000 | 81 | 1 | 52 / 250 (20.8%) | 18.7 | 2.78 |
| b0002 | 81–82 | 1 | 45 / 250 (18.0%) | 19.0 | 2.37 |
| b0003 | 82 | **4** | **77 / 250 (30.8%)** | **16.6** | **4.63** |

All 77 were CERTIFIED by run-sat.sh's checker, with 0 zeros. Certificates per core-hour rose 1.7–2.0× over the K = 1
batches beside it. The remaining 74 M4 batches come to about 1,230 core-h, roughly 3.2 days on 16 jobs.

**Queued: K = 4 tail probe (`k4-tail-probe/`, M1 after A/B 4).** The next large pool is the 13,536 m ≥ 95 families
that timed out at 60 s (K = 1) in `t60c/`, gathered by `collect_timeouts.py --src t60c` (the new `--src` reads
family lines from any batch directory, not only `shards/`).
- 40 of them (`random.Random(5)`, m 95–100) run once at K = 4 for 900 s, without certificates.
- Their completion times give the fraction converted by 300, 600 and 900 s. That sets the time limit for the K = 4
  pass over all 13,536, about 1,100 core-h at 300 s.

**A/B 4 result (2026-10-30 23:10Z, `multi-ab4/analyse.py`): K = 4 is the optimum.** These are the 30 m = 83 families of A/B 2, run at 300 s.

| K | 2 | 3 | 4 | 6 |
|---|---|---|---|---|
| complete | 9 | 11 | **11** | 9 |
| certificates per core-hour (over the 30) | 4.51 | 5.66 | **5.81** | 4.48 |
| complete at K = 4 but not at this K | 2 | 1 | – | 3 |

K = 3 is within noise of K = 4, and both neighbours, K = 2 and K = 6, are worse. Single-family times scatter
0.2–2.9× around K = 4, so only the totals are meaningful. Production stays at K = 4. The K = 4 tail probe started on the M1 as soon as
A/B 4 finished, at about 23:10Z.

**K = 4 tail probe result (2026-10-31 01:37Z, `k4-tail-probe/`): 300 s is the limit.** 40 random families from the
13,536 m ≥ 95 timeouts of `t60c/` ran at K = 4 for 900 s on the M1.

| limit | 60 s | 120 s | 300 s | 600 s | 900 s |
|---|---|---|---|---|---|
| complete (of 40) | 3 | 3 | 8 | 8 | 8 |

- All 40 had timed out at 60 s with K = 1, on the M4's faster cores. K = 4 finished 3 inside 60 s even on the M1.
- 0 zeros.
- The 32 survivors got three times the time and none converted. The tail here is hard, not slow.
- At 300 s the probe used 266 core-seconds per family. Over 13,536 that is about 1,000 core-h for about 2,700
  certificates; the 95% interval on 8/40 is 9–36%.

**Queued: `t300c/`** (55 batches of 250, sorted by m). The family set equals a fresh `collect_timeouts.py` run over
`t60c/` and `t60c/m1/` (md5 of the sorted union). Two `chain-seq.sh` runners start it at K = 4, 300 s, as the t300b
K = 4 runners finish: 14 jobs after `run-t300b-m4a-k4.log`, 2 after `run-t300b-m4b-k4.log`. `reap-timeout-certs.py`
is already watching `t300c/`. There is no M1 share while the M1's disk is held.

**Interruptions and restart (11-02 01:53Z).** The M1 rebooted at 10-31 21:27Z (a macOS update), which killed its
t300b runner: it had started b0006 at 12:31Z and never reached its other 11 batches (b0013, b0020, … b0083, every
7th). The M4 rebooted at 11-02 ~00:50Z during a pause, mid-way through b0045 and b0049. Restart:
- b0045 and b0049's partial chunk directories and logs were renamed `*.interrupted-20261102` (143 MB and 411 MB) and
  their claims released, so both batches re-run from the start. Families that were in flight would otherwise have
  logged a wall-clock timeout.
- The M1's 12 batches were handed to the M4: released from `t300b/claims-k4`, and claimed in the M1's
  `t300b/claims` with a `HANDED-TO-M4.txt` note, so a restarted M1 runner skips them.
- New runner logs `run-t300b-m4a-k4r.log` (14 jobs) and `run-t300b-m4b-k4r.log` (2 jobs), same settings
  (`PERM_SAT_BIN=target/release/perm_sat_multi`, md5 e206c6eb…, `PERM_SAT_MULTI=4`, 300 s,
  `CLAIM_DIR=t300b/claims-k4`). The t300c `chain-seq.sh` runners now wait on those logs, and both reapers were
  restarted (`reap-t300b-m4-k4r.log`, `reap-t300c-m4.log`).

**Six orphaned t300b batches now run on the M1 (11-02 13:31Z).** Six batches had been released from
`t300b/claims-k4` for the M4 after the M1 reboot: b0006, b0013, b0020, b0027, b0034 and b0041. But the M4 runners
restarted at 01:53Z and go through the batches once, in name order. They had passed those six before they were
released, so nothing would ever have run them (b0048 and b0055 were picked up, being ahead of the runners).
- On the M4, the six are now claimed in `claims-k4`, with a note `claims-k4/HANDED-TO-M1-20261102.txt`.
- On the M1, the batch files match the M4's copies by md5. b0006's partial run from 10-31 was renamed
  `*.interrupted-20261031`, so it re-runs from the start.
- `t300b/claims-m1r` pre-claims the M1's other six batches (b0048 … b0083), which the M4 has run.
- Runners, both with the same binary (md5 e206c6eb…), `PERM_SAT_MULTI=4`, 300 s and an 8 GB free-disk guard:
  - `run-t300b-m1r-a.log`: 3 jobs;
  - `run-t300b-m1r-b.log`: 2 jobs, through `chain-after-wtabu.sh`, starting once the M1's h1 census lanes have
    exited (`lqueue3/STOP` was set).
- The reaper is `reap-t300b-m1r.log`.
- perm_sat_multi takes about 0.75–0.95 GB per job, so 5 jobs fit in the M1's 8 GB.
- When they finish, copy `t300b/b00{06,13,20,27,34,41}.{jsonl,jsonl.check,log}` and the gzipped batches back to the
  M4's `t300b/`.

**t300b, the M4's share, is DONE (11-04 14:20Z): 0 zeros.** The M4 ran 84 of the 90 batches, 20,952 families (m 81–94,
the 60 s pass-2 timeouts), all at K = 4 and 300 s:
- 5,407 complete (25.8%), all 5,407 `CERTIFIED` (UNSAT verified by lrat-check), 0 zeros;
- 15,545 timeouts, 0 zeros among their partial unions;
- 0 unparseable records.
- The remaining 1,500 families are the six M1 batches above. The M1 has been offline since about 11-03 04:00Z
  (Tailscale "last seen 1d ago" at 11-04 14:25Z), so their state is unknown until it returns.
- t300c started on the M4 as each t300b runner finished: 14 jobs from about 10:10Z and 2 more from 14:06Z, with b0000
  and b0001 of its 55 batches done by 14:25Z.

**The M1 was asleep, not rebooted (11-05 01:06Z).** It answered again with 4 days' uptime, its battery at 23% and
charging: it had been unplugged and slept on battery from about 11-03 04:00Z. Both runners and the reaper survived and
resumed. On AC its `pmset` has system sleep off. (Rust's `Instant` on macOS does not advance during sleep, so a sleep
does not cause spurious 300 s timeouts.)
- b0006, b0013 and b0020 had finished before it slept. Their `.jsonl`, `.jsonl.check` and `.log` were copied to the
  M4's `t300b/` (md5s match, and the M1's gzipped batch inputs match the M4's `.txt` files):

  | batch | complete (all CERTIFIED) | timeout | zeros |
  |---|---|---|---|
  | b0006 | 79 | 171 | 0 |
  | b0013 | 42 | 208 | 0 |
  | b0020 | 98 | 152 | 0 |

- So 87 of the 90 t300b batches are in: 21,702 families, 5,626 certified, 0 zeros. b0027 and b0034 are running on the
  M1, and b0041 is still queued there.

**t300b COMPLETE (11-05 16:02Z): 22,452 of 22,452 families, 5,894 certified, 0 zeros.** The last three M1 batches came
back md5-verified:

| batch | complete (all CERTIFIED) | timeout | zeros |
|---|---|---|---|
| b0027 | 136 | 114 | 0 |
| b0034 | 78 | 172 | 0 |
| b0041 | 54 | 196 | 0 |

- All 90 batches are in the M4's `t300b/`. Every family of every batch file has exactly one record, with no extras.
- Totals: 5,894 complete (26.3%), all `CERTIFIED`; 16,558 timeouts; 0 zeros.
- This was the 300 s pass over the 60 s pass-2 timeouts (m 81–94).

**t300c: the M1 takes the last six batches (11-05 16:04Z).**
- On the M4, b0049–b0054 are claimed in `t300c/claims` with the note `HANDED-TO-M1-20261105.txt`, so the M4 runners
  skip them. That is 1,286 families: five batches of 250 plus b0054's 36. The M4 runners had claimed up to b0022.
- On the M1, the batch files are copied into `~/ramsey-sat/results/cayley-families/t300c/` (md5s match).
- Two runners run them, with the same binary (md5 e206c6eb…), `PERM_SAT_MULTI=4`, 300 s and an 8 GB free-disk guard:
  `run-t300c-m1-a.log` (3 jobs) and `run-t300c-m1-b.log` (2 jobs). The reaper logs to `reap-t300c-m1.log`.
- The share is sized to the M1's speed: about 5 × 0.7 of an M4 job against 16, so about 18% of the remaining 32.
- t300c on the M4 at 16:05Z: 21 of 55 batches, 5,250 families, 935 complete (17.8%), 0 zeros.

**The M1's first t300c share is DONE (11-06 14:50Z): 0 zeros.** It came back md5-verified, every family with exactly one
record:

| batch | complete (all CERTIFIED) | timeout |
|---|---|---|
| b0049 | 43 | 207 |
| b0050 | 29 | 221 |
| b0051 | 20 | 230 |
| b0052 | 19 | 231 |
| b0053 | 18 | 232 |
| b0054 (36 families) | 1 | 35 |

- That is 130 of 1,286 (10%) for 118 core-h. The M1 ran about 0.26 batches an hour against the M4's 0.73.
- **Second M1 share (11-06 14:50Z): b0046–b0048**, the last three of the M4's ten unclaimed batches.
  - They are pre-claimed in `t300c/claims` (noted in `HANDED-TO-M1-20261105.txt`) and copied with matching md5s.
  - Runners `run-t300c-m1-c.log` (3 jobs) and `run-t300c-m1-d.log` (2 jobs) use the same settings. The reaper logs to
    `reap-t300c-m1b.log`.
  - At those rates both machines should finish t300c in about 12 h.

**The M4's t300c share is DONE (11-07 03:34Z): 0 zeros.** b0000–b0045 finished on the M4. With the M1's first share,
52 of 55 batches are in: 12,786 families, 1,982 certified, 10,804 timeouts, 0 zeros. b0046–b0048 are on the M1.

**`t300k4/` started (11-07 03:37Z): K = 4 re-runs of the K = 1 300 s timeouts.** These are the two steps listed under
"Next, after t300c" in the status:
- 590 timeouts from t300b b0000–b0002 (run at K = 1);
- the 1,219-family t300 residue (m ≤ 80).

Together that is 1,809 families in 8 batches; details are in `results/cayley-families/t300k4/README.md`. The M4 runs
b0000–b0005 with 12 + 2 jobs. The M1 takes b0006–b0007 after its last t300c batch.

**The M4's data volume is 99% full: 13 GB free of 926 GB (11-07 03:40Z).** This screen is not the cause:
`results/cayley-families` is 1.4 GB and the reapers delete timeout certificates as they appear. What this shell can
measure is about 176 GB:

| location | size |
|---|---|
| `~/Library` | 52 GB (43 GB of it Application Support) |
| `/Applications` | 48 GB |
| MySQL data (`~/Ramsey/Database`) | 28 GB |
| `~/IdeaProjects` | 21 GB (single-flip-check 14 GB, of which results 10 GB) |
| `/Library` | 9.6 GB |
| `/opt` | 9.1 GB |
| `/private/var` | 5.4 GB |

Docker reports 13 GB of images and 1.5 GB of volumes. No local Time Machine snapshots are listed. The other roughly
700 GB is in places this shell may not read, such as OrbStack's group container ("Operation not permitted"). The
t300k4 runners therefore use a 9 GB claim guard, and the watcher stops them below 5 GB free.

**Correction (11-07, after the owner checked System Settings): the volume is not full.** About 488 GB of it is *purgeable*,
which macOS frees when space is needed; `df` and `diskutil` count it as used. macOS's own capacity keys, read with
`URL.resourceValues`:
- `volumeAvailableCapacity` (what `df` shows): 14.4 GB;
- `volumeAvailableCapacityForImportantUsage` (what Settings shows): 502.2 GB;
- `volumeAvailableCapacityForOpportunisticUsage`: 122.4 GB.

So MySQL is not at risk, and the "unaccounted 700 GB" is mostly purgeable data plus what this shell cannot read. The
9 GB guard and 5 GB stop are conservative but harmless: macOS appears to hold plain free space near 14 GB.

**t300c COMPLETE (11-07 04:51Z): 13,536 of 13,536 families, 2,044 certified (15.1%), 11,492 timeouts, 0 zeros.** The
M1's second share came back md5-verified: b0046 15, b0047 16 and b0048 31 certified. Every family has exactly one record,
and all 2,044 completes are `CERTIFIED`. That is below the probe's 20% (8 of 40), because the conversion rate falls
with m: the highest-m batches certified 6–17%. The M1 went straight on to t300k4 b0006 through `chain-guarded.sh`.

**Next on the M4 (the owner approved 11-07):** when its t300k4 runners finish, a bounded ~2-day fleet run seeded from the
record graph 5578937. The script is `.tmp/fleet-record-run/start.sh`.

**The M1's t300k4 share is DONE (11-07 10:37Z).** It ran b0006 from 04:50Z to 09:25Z and then b0007, both through
`chain-guarded.sh`. The results came back through `.m1-copy-t300k4-20261107/`, and the md5s of the input batches and
of all six result files match. Every family has exactly one record.

| batch | families | certified | timeouts | zeros |
|---|---|---|---|---|
| b0006 | 250 | 34 | 216 | 0 |
| b0007 | 59 | 5 | 54 | 0 |

**t300k4 COMPLETE (11-07 14:40Z): 266 of 1,809 certified, 0 zeros.** The M4's last batches ended at 14:33Z (b0005)
and 14:40Z (b0001). Every one of the 1,809 families in `all.txt` has exactly one record, and every complete is
`CERTIFIED`.

| batch | machine | families | certified | timeouts | zeros |
|---|---|---|---|---|---|
| b0000 | M4 | 250 | 24 | 226 | 0 |
| b0001 | M4 (2 jobs) | 250 | 45 | 205 | 0 |
| b0002 | M4 | 250 | 23 | 227 | 0 |
| b0003 | M4 | 250 | 53 | 197 | 0 |
| b0004 | M4 | 250 | 52 | 198 | 0 |
| b0005 | M4 | 250 | 30 | 220 | 0 |
| b0006 | M1 | 250 | 34 | 216 | 0 |
| b0007 | M1 | 59 | 5 | 54 | 0 |
| **all** | | **1,809** | **266** | **1,543** | **0** |

By part, K = 4 converted 71 of the 590 fresh t300b K = 1 timeouts (12.0%) and 195 of the 1,219 t300 residue
timeouts (16.0%). That beats both A/B predictions, especially the residue's (0 of 10 in A/B 1). The certified
families had m from 52 to 82. The 1,543 timeouts went into the symmetric sub-family screen as run 1's p0687–p0725.

**Fleet run from the record started (11-07 15:03:35Z).** `.tmp/fleet-record-run/start.sh` checked graph 5578937
(clique count 24,927, sha256 equal to its graph hash) and that both fleets were PAUSED. It then created campaign 17
(COMPREHENSIVE_EDGE_PAIR_MUTATION, 392,455,910 pairs) and an ACTIVE stage 5564058 on graph 5578937
(SEQUENTIAL_WITH_SINGLES). Once the QM had seeded `stage_config:5564058`, it pointed `m4-max` at campaign 17, RUNNING.
`/fleets/m4-max/active-stage` answered 200, and 216 stages ran in the first 40 s. The record is pair-locked, so the
novelty rule moves the descent uphill first (25,068–25,089 in the first stages); the question is whether it finds
a different, deeper funnel. The M1 fleet stays PAUSED. The watcher `.tmp/watchers/wait-fleet-c17.sh` polls every
15 minutes and logs to `.tmp/fleet-record-run/progress.log`. It exits on a stage base below 24,927, on a stall
(`processed_total:17` unchanged for 30 minutes), or at the 48 h leash (11-09 15:03:35Z).

## Near misses from the solver's own unions (2026-11-03): none

**Question.** Each perm_sat run proposes thousands of unions, and every non-zero one is thrown away once a mono K8
in it is found. If some of those unions had few mono K8s, they would be seeds for deleting vertices down to 282 and
repairing (the Exoo route), and might beat the record 24,927 (now graph 5578937 in the DB). How many mono K8s do
the solver's unions have?

**The bar.** A Cayley family of order N is vertex-transitive, so its total is N·c/8, where c is the count of mono K8
through one vertex. Order 288 needs c ≲ 820: the total is then ≲ 29.5k, and deleting 6 vertices keeps about
(282/288)^8 = 84.5% of it. Exhaustive enumeration of unions with m ≤ 20 earlier gave a best c of 8,272
("Near-miss calibration").

**Tool.** `src/bin/perm_sat_near.rs` is a copy of perm_sat_multi with `NEAR_CAP=C`.
- It counts the mono K_k of every proposed union through each vertex-orbit representative, each count capped at C.
- It prints the lowest total it saw as `"near": [total, iteration, bits]`, or null if no union came in under the cap.
- With `NEAR_CAP` unset its output is perm_sat_multi's byte for byte (`scripts/test_perm_sat_near.py`, 4/4). The
  existing `scripts/test_perm_sat.py` also passes on it (20/20, run with `PERM_SAT_BIN`).
- The running binaries were not rebuilt: md5s e206c6eb… and 34851f73… are unchanged.

**Run** (`results/cayley-families/near-probe/`, M4, 3 nice jobs beside the screen, 11-02 22:35Z → 11-03 04:08Z):
- 25 t300b families: every family of order 285–290 other than 288 (15), plus 10 of order 288 spread over the
  batches. Each ran 300 s with `NEAR_CAP=20000` and `PERM_SAT_MULTI=4`.
- **All 25 reported null.** None of 54–4,168 unions per family came under c = 20,000.
- Control: the Paley(281) family (`z281_m140`) reports `near [0, 1]`. The counter works at n = 281, k = 8.
- Calibration with the cap at 5,000,000 for 240 s: c286_3_13_m82's best union has 2,244,957 mono K8 (c = 62,796);
  c288_712_193_m87's has 1,768,896 (c = 49,136).

**Conclusion.** The solver's unions are 60–75× above the bar, and 6× worse than the best exhaustively enumerated
union. A clause forbids only the cliques already seen, so a union that satisfies them is still dense in mono K8s.
CEGAR models are not near misses; logging their counts in the screen would buy nothing.

**Next: minimise the count directly.** `src/bin/orbit_count_tabu.rs` runs tabu search over a family's unions with
the mono K_k total as the objective.
- It uses the same counting, with pruning: a move's count stops once it cannot beat the step's best.
- Tests `scripts/test_orbit_count_tabu.py`, 4/4: the reported total is the brute-force count of its union; the search
  finds the exhaustive minimum on all 13 small families at k = 3 and 4; it finds Paley(17); and it is deterministic
  for a seed.
- About 1.1 s per step at n = 288, m = 87. In 15 steps from a random union it reached c = 53,590.
- Probe `results/cayley-families/count-tabu/`: 6 families of orders 285–290, 2 restarts × 400 steps, 3 nice lanes
  on the M4.

**Count-tabu probe result (11-03 04:39Z): far above the bar.** Best of 2 restarts × 400 steps (about 270–300 s each):

| family | m | best total | c per vertex | other restart |
|---|---|---|---|---|
| c285_1_20_m86 | 86 | 917,130 | 25,744 | 26,720 |
| c286_3_13_m82 | 82 | 952,237 | 26,636 | 31,028 |
| c287_1_16_m83 | 83 | 869,036 | **24,224** | 26,416 |
| c288_712_193_m87 | 87 | 875,124 | 24,309 | 31,439 |
| c288_304_124_m91 | 91 | 979,632 | 27,212 | 28,632 |
| c290_2_33_m89 | 89 | 977,880 | 26,976 | 30,112 |

- The best is c = 24,224, about 30× the bar of ≈ 820. It is also 3× worse than the exhaustive m ≤ 20 best (8,272),
  so tabu at 400 steps does not reach these families' best unions.
- Several restarts were still improving near step 400, but the restarts disagree by up to 25%: the landscape is
  rugged.
- **Calibration running** (`count-tabu/run-cal.sh`): can the same tabu find Paley(281) from random unions of Z281
  multiplier families? `calA` is m = 28 (multiplier order 10), 4 restarts; `calB` is m = 70 (order 4), 2 restarts.
  If it cannot find Paley at m = 70, a null from this tabu says little about whether a family has good unions.

**Calibration result (11-03 04:46Z): count tabu cannot find Paley(281).** Z281 multiplier families, which contain
Paley(281) with c = 0:

| family | m | restarts × steps | best c per vertex (each restart) |
|---|---|---|---|
| z281_a10_m28 | 28 | 4 × 400 | 23,160 / **20,600** / 24,200 / 22,640 |
| z281_a4_m70 | 70 | 2 × 400 | 23,616 / 24,480 |

- At m = 28 there are only 2^27 unions, and Paley is one of them. Tabu still stalls at c ≈ 20–24k, the same level
  it reaches in every family above.
- **So the count landscape has no funnel to a needle.** Paley is isolated: its nearest union at m = 14 has c = 15,600
  ("Near-miss calibration"). The count does not guide toward a zero, and it would not guide toward an isolated near
  miss either.
- The c ≈ 24k nulls above therefore say nothing about whether those families hold good unions. Only exact methods
  find needles: enumeration (`cayley_orbits` with NEAR, m ≤ ~26) and SAT (perm_sat finds Paley at m = 140 in 2
  iterations).
- The exact near-miss data are all null. m ≤ 20 (nearcal, NEAR_T = 14,000) has nothing at c ≤ 2,000 apart from
  zeros, and m = 26 (NEAR_T = 56) has nothing at c ≤ 8.
- A SAT near-miss search ("at most B mono orbits", MaxSAT with lazy clauses) is the remaining exact tool. It would
  need an appendable cardinality encoding over up to 10^5–10^6 orbit clauses, which is not cheap to build.
- **Decision:** stop count-guided search in symmetric families. Compute stays on the zero screen (t300b, then
  t300c), the only line that can move R(8,8).

## Symmetric sub-families of the timeouts (2026-11-07)

**Why.** After t300b, t300c and t300k4, about 29,000 Cayley families (orders 281–300, 27 ≤ m ≤ 100, mostly
m = 80–100) remain timeouts. 300 s did not settle them, and longer passes convert poorly (survivors ∝ t^−0.5), so a
full screen is out of reach. Their most symmetric colourings are not. The colourings of a family F that a symmetry σ
of F also fixes are the unions of σ's cycles on the parts: a family with m′ < m.

**What a sub-family run covers.**
- S is the group generated by F's exported symmetries (generators of the centraliser of φ in Aut(G), at most 8),
  acting on the parts.
- A colouring of F fixed by a non-identity element of S is fixed by a power of it of prime order. S maps zeros to
  zeros. So one sub-family per S-conjugacy class of subgroups of prime order is enough.
- If all of F's sub-families are complete with no zeros, **no colouring of F with a non-trivial symmetry in S avoids
  mono K8.**
- In group terms, these are the Cayley colourings invariant under the abelian group ⟨φ, σ⟩ ≤ Aut(G), with σ outside
  ⟨φ⟩. That is the abelian 2-generated part of a non-cyclic extension above m = 26, restricted to the families
  that the cyclic screen could not settle.

**Tools.**
- `scripts/sym_subfamilies.py IN OUT [CAP]`.
  - One line per class: the parent's generators plus σ, and as symmetries up to 8 elements of S that preserve σ's
    merged parts.
  - Names are `{parent}_s{j}_m{m′}`.
  - Parents whose S has more than CAP elements (50,000) are listed in `OUT.skipped`.
  - The output is deterministic: the M4 and the M1 give the same md5 on run1's p0000.
- `scripts/test_sym_subfamilies.py`, 6 tests:
  - the sub-family's parts are the parent's parts merged along σ's cycles;
  - exactly one sub-family per conjugacy class of prime-order subgroups, checked against a brute-force closure of S;
  - the symmetries preserve the merged parts;
  - **end to end:** perm_sat on the sub-families gives exactly the parents' symmetric zeros up to S. This is checked
    by brute force over orders 10, 12, 13, 16 and 17 at k = 4: 31 symmetric zeros found, and 17 asymmetric ones
    correctly left out;
  - a group above the cap is reported, not dropped;
  - the CLI.
  - Mutation-tested, 6 of 6 caught: any order instead of prime, order 2 only, no conjugacy dedup, composition
    reversed, symmetries outside the stabiliser, and the cap ignored.
- `scripts/sym_tally.py DIR` gives each parent a verdict: covered, partial, ZERO, skipped, no-symmetry or pending.
  - "Covered" needs every sub-family complete, with no zeros and a `CERTIFIED` line.
  - It exits 1 on a zero, a duplicate record, or a record for an unlisted sub-family.
  - `scripts/test_sym_tally.py` has 5 tests, mutation-tested 4 of 4.
- `results/cayley-families/run-sym-batches.sh DIR JOBS MAXSEC MINGB`.
  - Each claimed parent batch `pNNNN.txt` is expanded into its sub-families, which run through run-sat.sh, so every
    complete is certified.
  - The sub-family lines are then deleted. They regenerate exactly, and their md5 is in `bNNNN.gen`.

**Probe (M1, K = 4, 60 s).** 30 random t300b/t300c timeouts gave 1,624 sub-families: 3–127 per parent (median 32),
with m′ mostly 50–79. Of 100 sampled, 99 completed and were CERTIFIED and 1 timed out (m′ = 75). There were 0 zeros.
The median completion took 0.48 s, the 90th percentile 3.8 s and the slowest 11.7 s.

**Run 1 (`results/cayley-families/sym-sub/run1/`).**
- Scope: 27,460 timeouts, lowest m first (82–100), in 687 batches of 40 parents.
  - t300b b0003–b0089, the K = 4 batches. The three K = 1 batches went to t300k4.
  - All of t300c.
- Estimated about 1.5M sub-families, at roughly 2–3 s each including certification.
- **The M1 runs b0000–b0119**, pre-claimed on the M4 (`claims/HANDED-TO-M1-20261107.txt`). The copied batches
  match by md5. It started 11-07 11:02Z with 5 jobs at 60 s (`run-symsub-m1.log`, reaper `reap-symsub-m1.log`).
- The M4 joins after the fleet run.
- **Added 11-07 15:08Z: the 1,543 t300k4 timeouts, as p0687–p0725** (m 47–82, lowest first, 40 per batch; the last
  has 23). Collected with `collect_timeouts.py --src results/cayley-families/t300k4 sym-sub/t300k4-timeouts.txt
  t300k4/b000[0-7].jsonl`, then sorted by m. They overlap no earlier run 1 parent. The md5 of the concatenated batches
  is 4e88a7636107597196ae4224b78172b6, equal to the sorted source's. All 1,543 lines carry symmetries.
- **M1 progress at 11-07 15:10Z** (`sym_tally.py` run on the M1): b0000–b0009 done and b0010 running. 259 parents covered,
  181 partial (including the running batch), 0 zeros. Of 15,769 sub-families, 14,806 have records, 14,589 are
  certified and 217 timed out. A batch takes about 22–36 minutes, so the 120-batch share takes about 2–2.5 days.
  The 26–28 h estimate was wrong: it came from the first minute's rate (about 7,800 sub-families/h), and the
  sustained rate is about 3,700/h. Parents here average 36 sub-families, against 54 in the 30-parent probe, so run 1
  is more likely about 1.0M sub-families than 1.5M.

**The M1's first share is DONE (11-07 11:02Z to 11-09 14:33Z, 51.5 h): 2,900 of 4,800 parents covered, 0 zeros.**
- **Sub-families:** 227,816, all with exactly one record. 224,470 are complete and CERTIFIED, 3,346 timed out at 60 s,
  and none has a zero.
- **Parents:** 1,900 are partial, each with at least one timed-out sub-family. None was skipped or had no symmetry.
- **Rate:** the M1 averaged 4,420 sub-families/h, 2.3 batches/h. Parents average 47.5 sub-families, so run 1 is
  about 1.4M sub-families after all; the 11-07 estimate of 36 per parent came from the first, lowest-m batches.
- **Verification on the M4:**
  - The results came back through `sym-sub/.m1-copy-symsub-20261109/`, where `remote.md5` and `local.md5` list 7,921
    files and match.
  - The M1's p0000–p0119 match the M4's by md5.
  - Every b0000–b0119 sub-family list regenerates on the M4 to the md5 recorded in its `bNNNN.gen`, and its
    `.skipped` file matches too (120 of 120: `sym-sub/regen-check-m1-share1.sh`, output in `.out`).
  - The files were then moved into `run1/` with `mv -n`. `sym_tally.py run1` exits 0: 2,900 covered, 1,900 partial,
    24,203 pending.

**Hand-overs on 11-09.**
- **M1, b0627–b0725** (99 batches): the 60 highest-m t300b/t300c batches, plus all 39 t300k4 batches. They are
  pre-claimed on the M4 (`claims/HANDED-TO-M1-20261109.txt`), and the 99 inputs match by md5. The tool md5s on the M1
  are run-sym-batches.sh 6e205c39…, sym_subfamilies.py 0e2e320a… and perm_sat_multi e206c6eb…. It started 14:35Z
  with 5 jobs at 60 s (`run-symsub-m1b.log`, reaper `reap-symsub-m1b.log`, watcher
  `.tmp/watchers/wait-m1-symsub2.sh`). That is about 43 h at the M1's rate.
- **M4, b0120–b0626** (507 batches, every batch not handed to the M1). It started 15:09Z, once `m4-max` was paused,
  as two runners of 7 jobs at 60 s (`run-symsub-m4a.log`, `run-symsub-m4b.log`), with reaper `reap-symsub-m4.log`.
  The pre-flight was `.tmp/fleet-record-run/start-symsub-m4.sh`. The watcher `.tmp/watchers/wait-m4-symsub.sh` stops
  the runners below 5 GB free; `df` showed 11 GB free.

## The first ZEROS line: Paley(281) inside a timed-out parent (2026-11-11)

**Not a K282 colouring.** It is the run's first positive control.

**What fired (05:53Z).** M1 batch b0692 (40 parents, 374 sub-families, all complete and CERTIFIED) reported zeros in
`c281_1_53_m70_s0_m10` (`1101101000`) and `c281_1_53_m70_s1_m14` (`11011011000100`). The parent is Z_281 with the
multiplier 53 (53² = −1, order 4), 70 parts. It is the only order-281 parent of run 1: the 29,003 parents are 28,421
of order 288, 298 of order 300, 147 of order 294 and 137 others.

**Verified on the M4** ([`results/cayley-families/sym-sub/paley281-control-20261111/`](paley-control.md), with a README):
- `p0692.txt` has the same md5 on both machines, and its sub-family list regenerates to the md5 in the M1's
  `b0692.gen`.
- Each zero expands to a circulant on 281 vertices whose colour-1 distances are exactly the quadratic residues.
  The two edge strings are identical.
- `clique_census` counts 0 monochromatic K8 in it.

**The parent had hidden it.** Paley(281) is a colouring of the parent, since ⟨53⟩ lies inside the residues. The
parent's four passes all ended as timeouts with `zeros: []`:

| pass | budget | solver | iterations | clauses |
|---|---|---|---|---|
| shards s0064 | 10 s | `perm_sat` | 511 | 132,860 |
| t60 b0005 | 60 s | `perm_sat` | 1,496 | 395,780 |
| t300 b0002 | 300 s | `perm_sat` | 1,917 | 511,070 |
| t300k4 b0003 | 300 s | `perm_sat_multi` K = 4 | 610 | 645,190 |

The sub-families took 0.04 s (3 iterations, 120 clauses) and 0.05 s (6 iterations, 560 clauses).

**What it shows.**
- The sub-family pass does what it was built for: it recovers a zero that the parent's passes miss, provided the
  zero has a symmetry beyond the parent's group. Paley has plenty.
- A timeout is not weak evidence of emptiness, even at order 281 and 70 variables. This agrees with the recall
  table of 11-11 (the screen stops at order 170–186 on plain circulants, where solutions exist up to 206).
- `c281_1_53_m70` is now the first benchmark instance for any solver change: satisfiable, at the target order,
  unsolved at 300 s. The order-281 ladder is m = 28 (`c281_1_49_m28`, 1.2 s), m = 70 and m = 140 (plain
  circulants, never run); no multiplier subgroup lies between.

**Watcher.** `.tmp/watchers/wait-m1-symsub3.sh` replaces `wait-m1-symsub2.sh`. It ignores this one verified line
(`known-zeros-m1b.txt`) and still exits on any other ZEROS line. The M1's runner was never stopped.

## M1 share 2: b0627–b0713 merged (2026-11-11)

- The M1 ran 87 of its 99 batches (11-09 14:35Z to 11-11 07:53Z), then waited for disk and never resumed. Its free
  space fell from 20 GB to 7 GB while macOS staged an update (snapshot `com.apple.os.update-MSUPrepareUpdate`). Our
  files there total 3 GB. Nothing on the M1 was changed; its runner is still in its wait loop.
- **168,954 sub-families: 165,913 complete and CERTIFIED, 3,041 timeouts, and the two Paley(281) zeros of b0692.**
- Copied through `sym-sub/.m1-copy-symsub-20261111/`: 5,742 files and 87 parent files match by md5
  (`remote.md5` = `local.md5`, `remote-p.md5` = `local-p.md5`). Each batch has one record per listed sub-family and
  as many CERTIFIED lines as completes. No name clashed in `run1/`; moved with `mv -n`.
- `sym_tally.py run1` now exits 1, because of the order-281 parent's zero: `tally-after.txt` in that folder.

## Transitive groups that are not regular (2026-11-11)

The Cayley screen takes a regular group and one automorphism. These three passes take transitive groups with a
non-trivial point stabiliser. Family lines start with `g`; `perm_families.with_syms` passes them through.

**Primitive groups, degree 282–400** (`scripts/gap_primitive_families.g`, [`results/primitive-families/README.md`](primitive-groups.md)).
448 families: 445 complete and CERTIFIED, 0 zeros. The 3 timeouts are affine families the Cayley screen already
has as timeouts. All 142 non-affine groups are closed. The same pipeline at degree 281 finds Paley in exactly the
9 of 12 families whose group preserves it.

**Coset actions, degree 282–300 except 288** (`scripts/gap_coset_families.g`, [`results/coset-families/`](coset-families.md)). For each
group G of order n·s, s = 2…7, n·s ≤ 2000, and each class of core-free subgroups H of order s: G on the cosets of H,
with symmetries from the stabiliser of H in Aut(G).
- 4,984 families in all; 4,304 have at most 100 parts. At degree 282 every one has at least 71 parts, and with
  s = 2 at least 79 at every degree.
- **The 1,962 with at most 60 parts: 1,920 complete and CERTIFIED, 42 timeouts, 0 zeros.** `perm_sat_multi` K = 4
  at 60 s certified 1,688 (6.6 core-hours); `perm_sat_up` at 300 s then certified 232 of the 274 timeouts
  (6.5 core-hours). The 42 left have 47–60 parts.
- The 2,342 with 61–100 parts are running with `perm_sat_up` at 60 s: 184 of the first 480 complete, 0 zeros.
- Order 288 is not exported: 225,178 groups of order 576–1,728.

**Imprimitive actions of almost simple groups, degree 282–400** (`scripts/gap_almost_simple_families.g`,
[`results/almost-simple-families/`](almost-simple-groups.md)). For each almost simple group in GAP's primitive library (degree ≤ 1000, order
≤ 10^7), every class of subgroups of index 282–400, found by descending through maximal subgroups. Examples:
PSL(2,19) on the 285 cosets of A4, PGL(2,17) and PSU(3,3) on 288 points.
- **All 213 groups: 382 families, 379 complete and CERTIFIED, 0 zeros**, 3 timeouts at 60 s (`g330_as12_1_m59`,
  `g330_as12_3_m58`, `g364_as15_1_m48`). Run with `perm_sat_up`.
- Groups with socle PSL(2,q), q ≥ 200, are skipped: their only subgroups of index
  at most 400 are point stabilisers of the projective line (the script's header has the argument).

## A second solver: `perm-sat-up/` (2026-11-11)

Clique checks on partial assignments through CaDiCaL 3's external propagator, and no stored symmetry images. Same
arguments and certificate format as `perm_sat`; `check_perm_cert.py` certifies its results. Details, tests and the
benchmark are in `perm-sat-up/README.md`.
- On 12 order-288 families that complete: 2–32 times faster than `perm_sat_multi` K = 4, geometric mean about 10.
- On 8 families that time out at 300 s: none completes in 300 s.
- On the order-281 ladder the clauses needed grow by about 1.3 per part, so `c281_1_53_m70` stays out of reach.

## Sub-families on the new solver (2026-11-11)

**A/B on a whole batch (b0370, 669 sub-families, 60 s, same machine load).**

| | core-seconds | timeouts | certified |
|---|---|---|---|
| `perm_sat_multi` K = 4 (the batch's own run) | 6,879 | 65 | 604 |
| `perm_sat_up` | 2,481 | 19 | 650 |

- The 604 sub-families complete under both took 2,979 s and 710 s. 46 of the 65 timeouts completed; none went the
  other way. No zeros in either.

**Switch.** The 252 batches left (b0387–b0626 and the M1's unstarted b0714–b0725) were claimed away from the
`perm_sat_multi` runners (`run1/claims/HANDED-TO-UP-20261111.txt`), which finished b0385 and b0386 and stopped at
12:06Z. Two runners of 7 jobs now take them from `run1/claims-up/` with
`PERM_SAT_BIN=perm-sat-up/bin/perm_sat_up-20261111b` (md5 ece1a1e0…, a pinned copy), logs `run-symsub-m4c.log` and
`run-symsub-m4d.log`, reaper `reap-symsub-m4-up.log`, watcher `.tmp/watchers/wait-m4-symsub-up2.sh`.
- **The M4 was idle from 12:06Z to 16:40Z.** `chain-symsub-up.sh` refused to start because an old runner had not
  quite exited when it looked. `chain-symsub-up2.sh` waits for it.
- First 2 h 45 min: 54 batches started, about 20 an hour against 6 before, with 3–6 timeouts a batch.

**Run 1 complete (2026-11-12 09:23Z).** Every one of the 726 batches has run; `scripts/sym_tally.py` over `run1/`:
- **Parents (29,003): 21,148 covered, 7,848 partial, 6 skipped, 1 ZERO.** The zero is the order-281 control parent
  `c281_1_53_m70` (Paley(281), see above). No zero at order 282 or above.
- **Sub-families: 1,717,584 listed, 1,717,584 records, 1,701,659 complete and CERTIFIED, 15,925 timeouts at 60 s.**
- The M4 rebooted for a macOS update at about 22:33Z on 11-11. The two batches it cut (b0495, b0496) were moved to
  `run1/interrupted-20261112/`, their claims released, and both reran. Runners after the reboot:
  `run-symsub-m4e.log`, `run-symsub-m4f.log`; no alert line in either.
- The M1 came back and ran b0714–b0725 itself with `perm_sat_up` (`run-symsub-m1c.log`). Copied back on 11-12 with
  matching md5s (`sym-sub/.m1-copy-symsub-20261112/`, 72 files); all 12 sub-family lists regenerate on the M4 to
  the md5 in their `.gen`.

**Second pass over the timeouts (complete 2026-11-12 17:25Z).** 14,264 of the 15,925 timeouts come from batches the old solver ran.
`sym-sub/timeouts-rerun/` holds them in 58 batches of 250 (`collect.py`), run with `perm_sat_up` at 120 s through
`run-batches.sh`.
- The M1 started at 21:04Z on 11-11 (5 jobs, `run-timeouts-rerun-m1.log`) and has b0000–b0027.
- The M4 took b0028–b0057 at 09:25Z, in reverse order with 14 jobs (`run-timeouts-rerun-m4.log`). Each machine
  holds claim directories for the other's share, with a note file beside them.
- **Result: 12,244 of the 14,264 complete and CERTIFIED (86%), 2,020 time out again, 0 zeros.** The M1's files are
  copied back (md5 match, staging `sym-sub/.m1-copy-rerun-20261112/`).
- That leaves 3,681 sub-family timeouts: these 2,020 and the new solver's own 1,661 at 60 s, not yet retried.
- `sym_tally.py` does not read these results yet, so its covered and partial parent counts are still run 1's.

**Third pass (started 2026-11-13 01:06Z).** The 2,020 that timed out twice, in 21 batches of 100
(`sym-sub/timeouts-rerun3/`), `perm_sat_up` at 900 s through `run-batches.sh`. The M1 has b0000–b0004 (5 jobs,
`run-timeouts-rerun3-m1.log`); the M4 has b0005–b0020 in reverse order (14 jobs, `run-timeouts-rerun3-m4.log`).
Reason for the longer limit: on circulants with a prescribed multiplier group, where zeros are known to exist, one
family of 58 parts gave its zero only after 1,629 s ([`results/recall-circulants/mult/README.md`](multiplier-circulants.md)).
- **Result (complete 2026-11-14 01:50Z): 1,281 of the 2,020 complete and CERTIFIED (63%), 739 time out a third
  time, 0 zeros.** M4 984 of 1,520, M1 297 of 500. The M1's files are copied back (md5 match, staging
  `sym-sub/.m1-copy-rerun3-20261114/`).

**Fourth pass (2026-11-14 01:25Z to 17:30Z).** The 1,661 sub-families that timed out at 60 s under `perm_sat_up` in
run 1 and were never retried: `sym-sub/timeouts-rerun4/` (`collect4.py`, 17 batches of 100), 900 s. The M1 has
b0000–b0003, chained after its third pass (`chain-rerun4-m1.sh`, `run-timeouts-rerun4-m1.log`); the M4 has
b0004–b0016 in reverse order with 14 jobs (`run-timeouts-rerun4-m4.log`).
- **Result: 1,267 of the 1,661 complete and CERTIFIED (76%), 394 time out, 0 zeros.** M4 987 of 1,261, M1 280 of
  400 (copied back, md5 match, staging `sym-sub/.m1-copy-rerun4-20261114/`). No alert line in any of the four logs.

**Fifth pass (started 2026-11-14 17:31Z).** The 1,133 left (739 + 394), in 23 batches of 50
(`sym-sub/timeouts-rerun5/`), at 3,600 s. The M1 has b0000–b0004 (`run-timeouts-rerun5-m1.log`), the M4 b0005–b0022
in reverse order (`run-timeouts-rerun5-m4.log`). `sym_tally.py` still reads run 1 only.
- **Result (finished 2026-11-18; M4 00:24Z, M1 04:27Z): 603 of the 1,133 complete and CERTIFIED (53%), 530 time
  out, 0 zeros.** M4 475 of 883, M1 128 of 250 (copied back, md5 match, staging `sym-sub/.m1-copy-rerun5-20261118/`).
  Counted from the result and check files, not the logs.
- So of run 1's 15,925 sub-family timeouts, 15,395 are certified whole and 530 remain after five passes.

**Splitting the fifth pass's timeouts into cases (from 2026-11-15).** Each remaining family is split on its 6
largest parts into 64 cases, each solved with those colours fixed, and each case's certificate is checked with the
fixed colours as unit clauses; a family counts when the checked cases cover every colouring of the split parts.
Open cases are split again (k 6 → 10). Method, controls and pilots: [`results/cube-pilot/README.md`](cube-pilot.md); the bulk run and
its progress: [`results/cube-bulk/README.md`](cube-bulk.md). By 2026-11-18 09:30Z, 74 of the 530 settled this way (69 in the bulk
run, 5 in the pilot), 1 open and being split again, 0 zeros. The rest are queued: the M4 has 14 jobs on them and the M1 takes 97.
