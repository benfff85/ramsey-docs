# Open questions and untried leads (ranked, 2026-12-04)

The ranking is by (chance of moving R(8,8)) × (cost to try), as judged on 2026-12-04. Re-rank when facts change.

## For R(8,8) ≥ 283 itself

1. **Near-miss mining** (the literature's actual path to diagonal records).
   - **Why:** every diagonal or near-diagonal improvement since 1989 started from a structured colouring with very
     few bad-clique *orbits*, then deleted vertices and repaired. Examples: Exoo R(5,5) from Cyclic(43) with one
     orbit of K5s; Exoo–Tatarevic R(5,10); Tatarevic R(12,12).
   - **The gap:** our exact screens (`02-approaches.md` C) keep only zeros. **They should also record near-misses**:
     families whose best colouring has 1–3 bad orbits at n ≥ 283, or more vertices than needed so that deletion can
     help.
   - **Hard part:** perm_sat_up is a SAT decision procedure; recording near-misses needs MaxSAT-style objectives or
     relaxed runs.
2. **Two open field families**, Cayley colourings with Frobenius: Z17² (n = 289, 80 parts) and Z19² (n = 361, 99
   parts).
   - The six October timeouts were three distinct partitions under two names each. Z7³ is certified empty
     (2026-12-05).
   - All the symmetric sub-families of the other two are certified empty (2026-12-05), so a zero would have no extra
     symmetry.
   - A cube split was tried and stopped (2026-12-05). The k = 6 cases run past 1,800 s, and most k = 10 cases
     past 600 s, so the estimate is thousands of core-hours per family. They are left OPEN, with strong evidence
     against a zero (above). To finish them: run-fams.sh at k >= 10 on many cores, or a stronger solver.
   - Near-miss search (2026-12-05): the best members are 927K (n = 289) and 11.2M (n = 361) mono K8, only 4-9x
     better than random, so a zero is implausible. The runs are for formal closure, not hope.
   - The field families at 513–1024 never ran.
3. **Remaining structured screens:** the g288 and wave-3 sub-family queues, the OPEN cube families, and the
   automorphism classes not excluded by the automorphism theorem.
4. **A K8-free ~281-vertex base with fewer mono K7s than Paley(281)** (5,979,680). Extensions of such a base could
   floor far below 25K. None is known.
5. **Block-circulant colourings** have never been used for R(8,8) (lit scan). There is also no published exhaustive
   non-cyclic Cayley screen beyond ours (orbit partitions ≤ 26 parts).

## For the c204 ladder (a record for that construction; cannot reach 282 by §4 of `03-insights.md`)

6. **K247 by lift:** the 9-state lifted to 44, polished to 22 and still falling. A zero means a K247. That is not a
   bound, but it would show the construction is not yet capped.
7. **Breakout weights on the viable plateaus** (A/B running on 2026-12-04). A clear win means deploying to the ladder
   slots.
8. **A new kind of extra:** both heavy classes are full and copies are capped. Is there a row type compatible with
   many extras? For example, rows that are complements of copies on part of the core, or ∞-like rows for other
   two-graph points.
9. **Back off to a lower rung and climb capacity-aware:** keep the heavy-class slots unused as long as possible. This
   is speculative, because rungs would then get expensive earlier.

## Questions of method

10. **Exact break-cost tooling as a search objective.** `rigid.py` showed counts lie. A search that minimises
    (count + λ·rigidity) or keeps a pool of states by (count, breaking cost) is untested (plan v3 B3).
11. **Certify the remaining uncertified claims:**
    - the h = 1 case of the completion-uniqueness theorem (not DRAT-certified);
    - tied perm_sat_up results (certificates don't record ties yet).
12. **A GPU** is idle on the M4. It suits batch scoring of every flip, not the ladder's sequential search.
    Massively parallel walkers would be a redesign with uncertain value.
