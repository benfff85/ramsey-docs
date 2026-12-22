# Symmetric one-vertex extensions of Paley(281)

> **Finished** · 2026-10-08 · [Paley(281) and its neighbourhood](README.md) · [Home](../../README.md)
>
> **In short:** Every residue-subgroup-invariant one-vertex extension of Paley(281) is UNSAT, orders 140 down to 2. All eleven UNSATs are DRAT-verified, so no symmetric witness exists.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

**Question.** Does Paley(281) have a one-vertex extension with no monochromatic K8? A yes gives a
282-vertex witness, i.e. **R(8,8) ≥ 283**.

The full question is the 281-variable, 5,979,680-clause extension SAT. The 2026-10-03 pilot showed
that brute-force cube-and-conquer cannot settle it: about 10⁷–10⁸ core-days
([`2026-10-03-paley-extension-sat-pilot.md`](2026-10-03-extension-pilot.md)). This experiment settles the **symmetric** part of the
question exactly.

## Method

`k7free ext p r` writes the extension CNF:
- x_v means "v is a red neighbour of the new vertex ∞";
- for every red K_r of Paley(p), the clause (¬x_a ∨ … ∨ ¬x_g);
- for every blue K_r, the clause (x_a ∨ … ∨ x_g).

**Restriction to H-invariant rows.** For a subgroup H of the quadratic residues QR ≤ GF(p)\*, each
z ↦ hz (h ∈ H) is an automorphism of Paley(p) fixing 0. Require x to be constant on {0} and on every
coset aH.
- **Exactness:** substituting x_v → y_orbit(v) into every clause gives a CNF over the orbits that is
  satisfied iff the H-invariant row satisfies the original.
- So each H either produces a witness, or **rules out every extension whose row is H-invariant**,
  i.e. every extension in which ∞ and 0 are fixed by H acting on the 282-vertex graph.

**Why only these subgroups.**
- A map with no fixed point (a translation) has one orbit, which forces a one-colour row.
- A colour-swapping map (a non-residue multiplier) would have to swap the row's two sides, but it
  fixes a point, which cannot be on both sides.
- Up to translation, which is an automorphism, every residue multiplier fixes 0.
- GF(p)\* is cyclic, so there is exactly one subgroup H_h for each order h | (p−1)/2.
- If h | h′ then H_h ⊆ H_h′, so H_h′-invariant rows are also H_h-invariant. **The prime orders
  decide every symmetric case; the composite orders are consistency checks.**

For p = 281: (p−1)/2 = 140 = 2²·5·7. The orders are 140, 70, 35, 28, 20, 14, 10, 7, 5, 4, 2. The
deciding ones are **7 (41 orbit variables), 5 (57) and 2 (141)**.

Any SAT model is expanded to the full 281-bit row and recounted by `k7free extverify`, which rebuilds
the 282-vertex graph and searches the red side for a red K7 and the blue side for a blue K7.
Runner: `scripts/symmetric_extension.py <p> [r] [cap] [orders…]`. Results go to
`results/symmetric-extension/results.jsonl`.

## Calibration (2026-10-08)

Each SAT model was verified by `extverify`.

| Instance | Known full answer | Symmetric results |
|---|---|---|
| P5 (r=2), P17 (r=3) | no extension (R(3,3)=6, R(4,4)=18) | all h UNSAT |
| P101 (r=5) | no extension | h = 50, 25, 10, 5, 2 all UNSAT |
| P113 (r=7) | extends | h = 56, 28, 14, 8, 7, 4, 2 and h = 1 (the full problem) all SAT, all verified |
| P137 (r=7) | no extension (C&C, 10.3 core-days) | h = 68, 34, 17, 4 UNSAT in ≤0.2 s; **h = 2 UNSAT in 136 s** |

- **P113:** the h=56 witness is the trivial "copy vertex 0" row. It works because P113's vertex
  neighbourhoods have no K6. For P281 the same copy fails by the 74,480 red K6 in N(0).
- **P137:** h = 2 (69 variables) is the hardest symmetric case. Expect P281's h = 2 (141 variables)
  to dominate the cost.

## Results: P281 (2026-10-08)

Orbit CNFs are collapsed from the 5,979,680-clause extension CNF (2,989,840 red + 2,989,840 blue K7).
CaDiCaL 1.x runs at background QoS beside the fleet.

| h | orbit vars | clauses | verdict | solve |
|---|---|---|---|---|
| 140 | 3 | 6 | UNSAT | 0.03 s |
| 70 | 5 | 30 | UNSAT | 0.03 s |
| 35 | 9 | 468 | UNSAT | 0.02 s |
| 28 | 11 | 1,784 | UNSAT | 0.02 s |
| 20 | 15 | 18,244 | UNSAT | 0.03 s |
| 14 | 21 | 122,314 | UNSAT | 0.12 s |
| 10 | 29 | 362,096 | UNSAT | 0.52 s |
| **7** | 41 | 670,890 | **UNSAT** | 1.17 s |
| **5** | 57 | 1,053,570 | **UNSAT** | 2.73 s |
| 4 | 71 | 1,379,154 | UNSAT | 6.99 s |
| **2** | 141 | 2,929,780 | **UNSAT** (CaDiCaL and Kissat independently) | 245 s (CaDiCaL) |

## Conclusion

**Paley(281) has no symmetric one-vertex mono-K8-free extension.** Every residue subgroup is UNSAT,
including h = 2 (rows with x_v = x_{−v}), which contains all the others.

Equivalently: if a 282-vertex extension G of Paley(281) with no monochromatic K8 exists, then no
nontrivial automorphism of G fixes both the new vertex and a vertex of the core. Any witness of this
kind must be asymmetric. That is exactly the case brute-force cube-and-conquer cannot reach
(~10⁷–10⁸ core-days).

What this does NOT rule out:
- asymmetric one-vertex extensions;
- 282-vertex graphs whose automorphisms move the new vertex (for example, an involution swapping it
  with a core vertex);
- 282-vertex graphs that do not contain Paley(281) at all.

**Checks on the method:**
- `scripts/test_symmetric_extension.py` brute-forces every H-invariant row for P13, P17, P29, P37
  and P41 (all h with ≤ 16 orbits). For each row it checks the original CNF and the collapsed CNF
  agree, and it checks the solver verdict matches the brute-force answer.
- It catches both mutations tried: a collapse that drops the clause sign, and one that misplaces an
  orbit.
- **Certification:** each UNSAT is re-solved with a DRAT proof and checked by `drat-trim` (built
  from source, commit 2e3b2dc, under `tools/drat-trim`). The checker was sanity-tested: it
  verifies a genuine proof and rejects a bogus one. Results are in
  `results/symmetric-extension/certify.jsonl`.

**Certified 2026-10-08:** all eleven UNSATs (h = 140 … 4, and **h = 2**) are **`s VERIFIED` by
drat-trim**. The h = 2 proof is 10.5 MB; CaDiCaL wrote it in 164 s and drat-trim checked it in 82 s.
The others are at most 4.6 MB. So the whole symmetric non-existence result is proof-checked, not
just two solvers' verdicts. They still rest on two other things:
- the CNF generator (`k7free ext`, validated on the pilot's anchors);
- the collapse (the brute-force test above).

Gotcha: drat-trim's output is not plain text to grep, so `grep "^s "` matches nothing. Use
`tr -d '\000' | tr '\r' '\n' | grep -a "^s "`.
