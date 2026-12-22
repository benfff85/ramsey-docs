# The K8-free circulants on 217 and 218 vertices

[Data](README.md) · [How they were found](../experiments/symmetry-screens/multiplier-circulants.md)

**The rule.** The vertices are Z_n. The edge {i, j} is red exactly when min(|i − j|, n − |i − j|) is in the red set R, and blue
otherwise.

## n = 217 (= 7 · 31)

R has 54 of the 108 distances:

> 1 2 3 4 6 7 8 9 12 13 16 17 18 24 25 26 27 31 32 34 35 36 39 42 48 50 51 52 54 55 56 61 62 63 64 67 68 71 72 73 75
> 78 81 83 89 93 95 96 98 100 102 104 107 108

- **The multipliers fixing R** (u·R = R up to sign) form a group of order 18:
  {1, 6, 25, 26, 32, 36, 61, 67, 68, 149, 150, 156, 181, 185, 191, 192, 211, 216}.
- **It was found in five families,** and all five are one colouring: four are multiplier images of the first, and one is its
  colour swap composed with the multiplier 5.
- **One colouring up to isomorphism and colour swap.** By Muzychuk's theorem, for squarefree n the multipliers are the only
  isomorphisms between circulants.

## n = 218 (= 2 · 109)

R has 55 of the 109 distances:

> 1 2 3 5 6 7 8 9 10 14 15 18 21 24 25 27 29 30 31 32 35 40 42 43 44 45 49 50 52 54 56 58 61 62 63 68 70 71 72 73 75
> 76 81 83 86 87 89 90 92 93 96 97 98 105 109

- **The multipliers fixing R** form a group of order 54, of index 2 in the units modulo 218.

## Verification and context

Both colourings have no one-colour K8: [c217-circulant.txt](c217-circulant.txt) and [c218-circulant.txt](c218-circulant.txt) were
recounted by three programs, and each file was checked to be the circulant above.

Neither raises a bound. Paley(281) gives 282, and K8-free colourings on 220 vertices were known. Their interest is that the
published table of cyclic colourings ([Kuznetsov](../docs/references.md#constructions-near-the-diagonal)) lists none at 207–219.
