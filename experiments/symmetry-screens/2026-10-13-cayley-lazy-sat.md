# Exact lazy SAT for Cayley colourings: calibration failed at k = 8

> **Finished** · 2026-10-13 · [Symmetry screens (October to December 2026)](README.md) · [Home](../../README.md)
>
> **In short:** Lazy SAT for Cayley colourings failed calibration: Z281 at k=8 did not converge in 10 minutes, though a solution exists. Naive lazy SAT does not scale to k=8.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

**Goal.** Settle exactly whether any Cayley colouring of the four groups of order 282 = 2·3·47
avoids a monochromatic K8. The Sylow-47 subgroup is normal, so the groups are Z282, D141, Z3×D47
and Z47×S3. Earlier work had only local-search floors (D141's best was 877,866).

**Tool: `scripts/cayley_sat.py GROUP K [--sb]`.**
- One variable per inverse-pair class of G − {e}.
- Lazy SAT, i.e. CEGAR. The colouring is vertex-transitive, so the clique oracle only searches mono
  K_k through e. Each clique found becomes a clause over at most 28 class variables.
- Any SAT answer is re-checked by a full independent clique search.
- `--sb`: lex-leader symmetry breaking under genuine automorphisms (power maps for abelian G,
  conjugations for any G), each also composed with the colour complement.

**Tests** (`scripts/test_cayley_sat.py`, 7 tests):
- Brute force over every connection set for 8 small groups, with and without `--sb`.
- R(3,3)/R(4,4) ground truth: every group of order 6 (k = 3) and order 18 (k = 4) is UNSAT; Z5 and
  Z17 are SAT, with Paley(17) found and verified.
- The order-282 tables are genuine groups: associativity on 200k random triples, identities and
  inverses. They are pairwise non-isomorphic by involution count and centre size: (1, 282),
  (141, 1), (47, 3), (3, 47).
- **Every `symmetries()` permutation is a genuine symmetry**: it maps the complete clause set onto
  itself, plainly and with the complement.

**Mutation-tested.** Caught: inverted clause polarity, a dihedral product with no inversion, red
cliques only, and a fake symmetry (shifted class order). The fake symmetry was first missed by the
SAT/UNSAT tests and caught only once the genuine-symmetry test was added. The inverted lex comparison
(x ≥ σ(x)) is an equivalent mutant: the lex-greatest representative is equally sound.

**A bug the safety net caught.** Deduplicating clauses by Python `hash()` of small-int frozensets
skipped genuinely new clauses: in CPython `hash(-1) == hash(-2)`, giving 253 collisions among the
3-subsets of −12…12. The independent full check refused the resulting false "SAT". Clauses are now
keyed by a 128-bit blake2b digest, with a regression test.

**Calibration.**
- **Order 42 (k = 5, the R(5,5) analogue):** Z42, D21, Z3×D7 and Z7×S3 are all **UNSAT** in under
  1 s each. Two of the six groups of order 42 are not built by the library.
- **Z281, k = 8: FAILED.** Paley(281) is a Cayley graph of Z281, so a solution exists, and the
  method must find it.
  - Without symmetry breaking: 1,093 rounds and 8.96M clauses in 10 min, with memory reaching 22.6 GB
    (frozensets). Stopped.
  - With `--sb` (279 symmetries): 336 rounds and 2.96M clauses in 10 min, still about 8k new clauses
    per round, and the rounds getting slower. **No convergence. Stopped.**

**Conclusion.** Naive lazy SAT does not scale to k = 8 at ~140 variables. Every proposal has thousands
of mono K8s, and the space of relevant K8 clauses is ~10¹² orbits. A result on the order-282 groups
would need a fundamentally stronger method: orderly generation or backtracking with incremental
clique pruning (how the community swept circulants), or much stronger symmetric learning. Combined
with the local-search floors (~877k), the expected payoff is low.
