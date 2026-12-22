# X2: twisted doubled families are empty at 282–286 (plan v5 X2, 2026-12-07)

> **Reference** · 2026-12-07 · [Doubled two-graph families](README.md) · [Home](../../README.md)
>
> **In short:** Sylow-2 theorem shows twisted doubled two-graph families are empty at 282-286, so untwisted families cover them; twisting first possible at 288. Brute force for n<=8 confirms.

**The question.** The doubled families of plan v4 N3 (`../repair/gspace/dcirc/dsemi.py`, `dbicay.py`) cover a
two-graph on P points with a group G acting semiregularly (R regular orbits), plus an optional fixed point ∞. They
build a G-invariant graph in the two-graph's switching class. Such a graph exists:
- when |G| is odd;
- with ∞ (the descendant at ∞ is G-invariant);
- or when the two-graph is untwisted.

Plan v5's X2 was to add the **twisted** ones: G-invariant two-graphs with even |G| and no ∞ whose switching class holds
no G-invariant graph.

**The answer: at 282–286 there are none.** Each of those families would need a two-graph on P = 141, 142 or 143
points. Every group acting freely there has a Sylow 2-subgroup of order at most 2, and the theorem below shows that a
cyclic or elementary abelian Sylow 2-subgroup rules out twisting. So **the untwisted doubled families already cover
every two-graph with a semiregular automorphism group at 282–286.** Within 282–300, twisting is possible only at 288
(P = 144); see "Where twisting can occur" below.

## The theorem

> Let G act semiregularly on a finite set P, and let T be a G-invariant two-graph on P. If a Sylow 2-subgroup of G is
> cyclic or elementary abelian, then T's switching class contains a G-invariant graph.

**Proof.**
1. **The cocycle.** Fix a graph Γ in T. For g ∈ G, g(Γ) lies in Γ's switching class, so g(Γ) = Γ^{S_g} for a set
   S_g ⊆ P, determined up to complement.
   - g ↦ S_g is a 1-cocycle with values in M = F₂^P / F₂·1 (the sets modulo complement).
   - Switching Γ by U changes it by the coboundary U + gU.
   - So T holds a G-invariant graph exactly when the class [S] in H¹(G, M) is 0.
2. **From H¹ to H².** G acts freely on P, so F₂^P is a free F₂[G]-module and H^i(G, F₂^P) = 0 for i ≥ 1. The long
   exact sequence of 0 → F₂ → F₂^P → M → 0 then gives H¹(G, M) ≅ H²(G, F₂). Let c ∈ H²(G, F₂) be the image of [S].
3. **The extension acts on the double.**
   - The double of Γ is a 2-colouring of the pairs of P × {0,1}: colour((p,e),(q,f)) = Γ(p,q) + e + f, for p ≠ q.
   - The lifts g̃(p,e) = (gp, e + 1_{S_g}(gp)) are colour-preserving.
   - Together with the layer swap ι they form a central extension G̃ of G by ⟨ι⟩, whose class is c.
   - G̃ acts freely on P × {0,1}.
4. **The obstruction.** Suppose some x ∈ G̃ has x² = ι. Take any point u. Then u, xu and ιu are pairwise distinct, and
   u and xu are not twins. So:
   - colour(u, xu) = colour(xu, x²u), because x preserves colours;
   - colour(xu, x²u) = colour(xu, ιu) = ¬colour(xu, u), by the twin property of the double.

   That is a contradiction, so no such Γ exists.
5. **Sylow.** Suppose c ≠ 0. Restriction to a Sylow 2-subgroup Q is injective on H²(·, F₂), because
   corestriction ∘ restriction is multiplication by the odd index [G:Q]. So c restricts to a nonzero class on Q.
   - **Q cyclic of order 2^a (a ≥ 1).** The restricted extension is cyclic of order 2^(a+1). The lift y of a generator
     has y^(2^a) = ι, so x = y^(2^(a−1)) satisfies x² = ι.
   - **Q elementary abelian.** H²(Q, F₂) is the space of quadratic forms q on Q, with x̃² = ι^(q(x)). A nonzero q
     takes the value 1 somewhere, which gives an x with x̃² = ι.

   Either way step 4 applies, so c = 0, hence [S] = 0 and T is untwisted. ∎

**The converse, and why twisting is rare.** A class c is realised by a twisted two-graph exactly when no element of
G̃ squares to ι. Then the only constraints are the ties between a part and its ι-image, which are distinct parts, so
colourings exist. That needs a Sylow 2-subgroup with a nonzero class that dies on every cyclic subgroup.
- **The smallest example** is G = C4 × C2 with the commutator class: [ã, b̃] = ι, ã⁴ = b̃² = 1.
- Its squares are 1, ã² and ã²ι, never ι.
- The brute force below confirms that this group, acting regularly on 8 points, has twisted invariant two-graphs.

## Brute-force check (`x2_twist_check.py`)

**The method.**
- Every two-graph on n ≤ 8 points is enumerated as its descendant at point 0: 2^C(n−1,2) graphs, walked in Gray-code
  order.
- For each, the invariance under every generator is tested: the descendant of g(D) at 0 must equal D.
- For each invariant two-graph, all 2^(n−1) switchings are tried for a G-invariant graph. A two-graph with none is
  twisted.

**The prediction:** 0 twisted wherever the Sylow 2-subgroup is cyclic or elementary abelian, and some twisted for
C4 × C2.

| n | group | Sylow 2 | invariant two-graphs | twisted |
|---|---|---|---|---|
| 4 | C4 regular | C4 | 2 | 0 |
| 4 | C2 × C2 regular | C2² | 2 | 0 |
| 6 | C6 regular | C2 | 4 | 0 |
| 6 | C2, 3 orbits | C2 | 64 | 0 |
| 6 | S3 regular | C2 | 8 | 0 |
| 8 | C8 regular | C8 | 8 | 0 |
| 8 | C2³ regular | C2³ | 16 | 0 |
| 8 | C4, 2 orbits | C4 | 64 | 0 |
| 8 | C2 × C2, 2 orbits | C2² | 128 | 0 |
| 8 | C2, 4 orbits | C2 | 4,096 | 0 |
| 8 | **C4 × C2 regular** | C4 × C2 | 16 | **8** |
| 8 | **Q8 regular** | Q8 | 16 | **12** |
| 8 | D8 regular | D8 | 16 | 0 |

(`run8.log`, 12-07 13:34Z; about 2.1M two-graphs per 8-point group.)

**What it shows.**
- **The theorem holds** in every case it covers: cyclic or elementary abelian Sylow 2-subgroups give 0 twisted.
- **The converse is sharp.** Twisted two-graphs appear for C4 × C2, as predicted, and for Q8: in both, every element
  lifts with its own order.
- **Not every other 2-group twists.** D8 has none: each of its nonzero classes survives on some cyclic subgroup. The
  theorem's hypothesis is sufficient, not necessary. The exact test is whether some class dies on every cyclic
  subgroup.

The 64 for C2 on 3 orbits matches a hand count. There are 9 edge orbits, so 2⁹ invariant graphs, and each untwisted
class holds 8 of them: the 16 switching sets U with U + σU ∈ {∅, P}, taken up to complement.

## Where twisting can occur at 282–300

The double has 2P vertices, so 282–300 means P = 141–150.
- **Odd P:** 141, 143, 145, 147, 149.
- **Sylow 2-subgroup at most C2:** 142 = 2·71, 146 = 2·73, 150 = 2·75.
- **Sylow 2-subgroup C4 or C2²:** 148 = 4·37.
- **Only P = 144 = 2⁴·3², the double on 288,** admits a group with a Sylow 2-subgroup that is neither cyclic nor
  elementary abelian. Only there can X2 add anything, and only for groups whose Sylow 2-subgroup carries a class that
  dies on every cyclic subgroup (as C4 × C2 does). That is Track B (287–300) work.
