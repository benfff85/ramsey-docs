# Wave-3 family files and their generator (published 2026-12-20)

These files define every wave-3 family named in the [family index](../../results-readmes/results/ledger/family-index.tsv)
(names starting `y`), so anyone can rebuild a family from its name and check our part counts without trusting us.

| file | md5 | what it is |
|---|---|---|
| `perm_families.py` | `93e2a80d85100bca1f96a371c5999fa9` | the generator that made every family below (Python 3, standard library only) |
| `verify_families.py` | `351df764f71e46479f9ea738c172d301` | rebuilds every family below from its name alone and checks it (about 9 minutes) |
| `wave3-282-286.txt.gz` | `8fb74da0ae66d5434850fbe0fa8777a0` (unpacked `b8e3843fd186becf84d8404e59c2d73c`) | the 2,674 wave-3 families at 282–286 in the family index, as the screen ran them |
| `wave3-282-cube-trees.txt.gz` | `90894003313e31697302beb0fb933992` (unpacked `a4b731b58571e11a71c810433a2c02dd`) | the 535 families at 282 that our cube trees ran, as the trees ran them |

## Reading a wave-3 name exactly

A name `y{N}_{q1}-{q2}-…-{qr}[_f{f}]_a{a}` defines a permutation group G on n = q1 + q2 + … + qr + f dots:

- **The dots.** Orbit 1 is dots 0 … q1−1 (element x of Z_q1 is dot x). Orbit 2 is the next q2 dots (element x is dot
  q1 + x), and so on, in the order the name lists the sizes (largest first). The last f dots are fixed points. No `_f`
  means f = 0.
- **The rotation.** ρ: x → x + 1 mod q_i inside every orbit, fixing the fixed points. Its order is
  **N = lcm(q1, …, qr), the number after `y`.** Every q_i divides N. The sizes are not all equal, but two can be
  (`y124_124-124-31_f3_a5`).
- **The multiplier.** μ: x → a·x mod q_i inside every orbit, for a unit a mod N. **It is part of the group:**
  G = ⟨ρ, μ⟩, of order N × (the order of a mod N). `a1` means no multiplier, so G = ⟨ρ⟩.
- **The family.** Every red/blue colouring of the edges of K_n that is constant on each orbit of G on the edges.
  Those edge orbits are the family's **parts**; with m parts the family has 2^m colourings, all G-invariant. A family is
  *empty* (refuted) when none of them avoids a monochromatic K8; a *zero* would be one that does, which would give
  R(8,8) > n.

**Worked example: `y440_220-40-20_f2_a199`.**
- n = 220 + 40 + 20 + 2 = 282. Dots 0–219, 220–259 and 260–279 are the three orbits; dots 280 and 281 are fixed.
- N = lcm(220, 40, 20) = 440. The multiplier sends x to 199x mod 220, 199x ≡ 39x ≡ −x mod 40, and 199x ≡ −x mod 20.
- 199² ≡ 1 mod 440, so G = ⟨ρ, μ⟩ has order 880.
- ⟨ρ⟩ alone has 207 edge orbits; with μ there are **135**, the parts column of the family index.
- `python3 -c "import perm_families as pf; n, g = pf.mixed_family([220, 40, 20], 2, [199]); print(len(pf.edge_orbits(n, g)[1]))"` prints 135.

**Which families exist (the wave-3 definition).** `python3 perm_families.py --mixed OUT 282 300 20 4` writes all
83,051 candidates at 282–300 in about 7 s: every size list with each size ≥ 20, sizes not all equal, every two sizes with
gcd ≥ 20, up to 4 fixed points, and one cyclic multiplier subgroup per family (a is its generator), keeping estimated
m ≤ 160. The gcd rule is a heuristic cut to keep the list small, not a proof that the dropped families are empty.
`python3 perm_families.py --syms IN OUT` adds the third section. The method and results are in
[the screen's write-up](../../docs/2026-10-26-prescribed-automorphism-screen.md).

## File format

One family per line: `NAME n | g1 ; g2 | s1 ; s2 ; …`. Each permutation is written as the images of dots 0 … n−1.
- **`g1 ; g2`** generate G (the rotation, then the multiplier). They alone define the family.
- **`s1 ; s2 ; …`** are extra permutations that map parts to parts: the uniform multipliers of Z_N, swaps of adjacent
  equal orbits and swaps of adjacent fixed points. The solver uses them only for lex-leader symmetry breaking. They
  never change which colourings are in the family.
- The **cube-tree file** carries a larger third section for 520 of its 535 families
  (`mixed_syms(…, relative=True)`, 2026-12-08: it adds, for each orbit after the first, its smallest shift that still
  maps parts to parts). Every certificate records its lex symmetries, so a tree's proofs must be checked against the
  file the tree ran with. The generators are identical in both files.
- **`y240_240-40_f2_a1`** is in the cube-tree file only. It is the no-multiplier base of the `y240_240-40_f2_*`
  families: each of those adds a multiplier to the same rotation, so its colourings are among the base's.

## Check it yourself

From a folder holding these four files and the family index:

```
gzip -dc wave3-282-286.txt.gz | head -c 300        # macOS: use gzip -dc, not zcat
python3 verify_families.py ../../results-readmes/results/ledger/family-index.tsv
```

On 2026-12-20 that printed:
```
wave3-282-286.txt.gz: 2674 families, 2674 rebuilt exactly from their names, parts match the family index
wave3-282-cube-trees.txt.gz: 535 families, 535 rebuilt exactly from their names, parts match the family index
```

The family index gives each family's status (open, closed by a cube tree, closed by restriction) and its
certification level. The proof certificates themselves stay on the research machines (they are many gigabytes).
