# X1: SL(2,q) homogeneous spaces (plan v5, 2026-12-07)

> **Finished** · 2026-12-06 to 2026-12-07 · [Symmetry screens (October to December 2026)](README.md) · [Home](../../README.md)
>
> **In short:** SL(2,q) homogeneous-space families at k=8 (q=17, 19, 31, 41; 288-360 vertices): all four closed with zero colourings and all certified. Brute-force controls pass.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

**The families.** V = (F_q² ∖ 0)/H, where H is the subgroup of index e in F_q^* (q prime) and −1 ∉ H, so
|V| = (q+1)e. SL(2,q) acts on V.
- **Non-collinear pairs:** the class of a pair is {dH, −dH} for d = det(u,v). That gives e/2 classes.
- **Collinear pairs (v = λu):** the class is {λH, λ⁻¹H}. That gives e/2 classes.

Each class is one SL(2,q)-orbit, so the family has exactly e parts. Its colourings f(class) include the Mathon-type
f(det) colourings, with f not necessarily a character (`../research-2026-11-28/07-construction-structure.md`,
"Untried construction ideas", item 4).

**The builder** is `scripts/sl2_family.py Q E OUT`. It uses:
- gens [[1,1],[0,1]] and [[1,0],[1,1]];
- syms diag(g,1) and the scalar g, for g a primitive root, for lex.

It **asserts that perm_families.edge_orbits(gens) is exactly the det/collinear class partition**, and that V is
transitive. It refuses (q,e) with −1 ∈ H (tested: (13,2) and (17,8)).

**Controls.**
- **Small families, against brute force** (`brute.py FAM K`): an independent bitset clique search over all 2^e
  colourings.
  - (5,4) n = 24 at k = 4, 5, 6 and (13,4) n = 56 at k = 5–8: both give 0 zeros.
  - **(5,4) at k = 7: brute force finds 10 of 16 colourings with no mono K7, and plain perm_sat_up finds 5 zeros.**
    perm_sat_up fixes the colour of part 0, so it counts each colour-swap pair once: 10 = 2 × 5. This is the positive
    control.

**Result (k = 8, `perm_sat_up-20261206N`, PERM_UP_LEX=1, LEX_MAX=256, `run.log`): all four closed, 0 zeros, all
CERTIFIED (lrat-check).**

| family | n | parts | lex symmetries | lazy clauses | clauses in all | seconds |
|---|---|---|---|---|---|---|
| sl2_q17_e16 | 288 | 16 | 8 | 16 | 193 | 0.01 |
| sl2_q31_e10 | 320 | 10 | 5 | 7 | 73 | 0.00 |
| sl2_q41_e8 | 336 | 8 | 4 | 6 | 47 | 0.00 |
| sl2_q19_e18 | 360 | 18 | 9 | 24 | 250 | 0.00 |

**Why nothing finer is needed.** In SL(2,q) the stabiliser of a vector is the unipotent group of order q. So a
subgroup transitive on V has point stabiliser of order q or 1:
- order q means the whole of SL(2,q);
- order 1 means a regular subgroup, whose families are Cayley families of order |V|, already in the Cayley screens.

Intransitive subgroups give multi-orbit families, which no screen here covers. They would be a separate project.
