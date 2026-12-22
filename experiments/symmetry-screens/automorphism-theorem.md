# Automorphisms a K8-free colouring of K282 cannot have (2026-11-11, plan Track 3d)

> **Reference** · 2026-11-11 · [Symmetry screens (October to December 2026)](README.md) · [Home](../../README.md)
>
> **In short:** From published Ramsey bounds alone, a K8-free colouring of K282 has no automorphism of prime order 97 or 149-241, and no module of size 28-247. Primes 251-281 remain open.

**Result, from published Ramsey upper bounds alone (no computation):** a 2-colouring of K282 with no monochromatic K8
has
- **no automorphism of prime order p for p = 97 and for every prime 149 ≤ p ≤ 241** (20 primes), so the order of
  its automorphism group is divisible by none of them;
- **no module of size 28 to 247** (a module is a vertex set that every outside vertex sees in one colour);
- no automorphism of prime order p with one cycle for 29 ≤ p ≤ 241, nor with two cycles for p = 29, 31, 41, 79, 83, 89.

`scripts/automorphism_cases.py 282` prints the full table (`cases-282.txt`); `scripts/test_automorphism_cases.py`
has 10 tests, several of them cases worked by hand.

## The lemma

Let O be a set of p vertices and F a set of f other vertices, each joined to all of O in one colour: r in red (the
set R), b in blue (B).
1. R has no blue K8, so R holds a red K_j whenever r ≥ R(j,8). A red K_j in R with a red K_(8−j) in O is a red K8.
   So O has no red K_s, where s = 8 − j for the largest such j. Thresholds: r ≥ 1, 8, 28, 79, 193 give
   s = 7, 6, 5, 4, 3 (R(2,8) = 8, R(3,8) = 28, R(4,8) ≤ 79, R(5,8) ≤ 193). The same in blue with b.
2. So O is coloured with no red K_s and no blue K_t, which needs p < R(s,t).
3. If p ≥ (the upper bound on R(s,t)) for every split r + b = f, there is no such O and F.

An automorphism of prime order p with c cycles fixes f = 282 − cp vertices, and each fixed vertex is joined to each
cycle in one colour, because the cycle is one orbit. Take O = one cycle and F = the fixed vertices.

**Example, p = 149, one cycle, f = 133.** Say r ≥ b, so r ≥ 67. If r ≥ 79, O has no red K4 and no blue K8, but
R(4,8) ≤ 79 ≤ 149. Otherwise 67 ≤ r ≤ 78 and b ≥ 55 ≥ 28, so O has no K5 in either colour, but R(5,5) ≤ 46.

## Bounds used

Radziszowski, *Small Ramsey Numbers*, Dynamic Survey DS1.18 (April 2026), Table Ib (upper bounds, Angeltveit and
McKay), read from the PDF on 2026-11-11, and the exact R(3,k):

| | R(3,8) | R(4,5) | R(4,6) | R(4,7) | R(4,8) | R(5,5) | R(5,6) | R(5,7) | R(5,8) | R(6,6) | R(6,7) | R(6,8) | R(7,7) | R(7,8) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ≤ | 28 | 25 | 40 | 58 | 79 | 46 | 85 | 133 | 193 | 160 | 270 | 423 | 492 | 832 |

The result for 149–241 is not sensitive to most of them: with R(4,8) ≤ 84, R(5,5) ≤ 48, R(5,6) ≤ 87,
R(5,7) ≤ 143 or R(6,6) ≤ 165 in turn, the module range 28–247 is unchanged. It does need R(5,8) ≤ 193: with 216
the range breaks into 28–66, 79–203 and 216–247.

## What stays open

The seven primes 251–281. There the lemma leaves these colourings of the cycle, which is a circulant on Z_p:

| p | fixed vertices | enough to refute |
|---|---|---|
| 251 | 31 | (6,7) |
| 257, 263 | 25, 19 | (6,8) |
| 269, 271 | 13, 11 | (6,8) and (7,7) |
| 277, 281 | 5, 1 | (7,8) |

Family files: `z-6-7.txt`, `z-6-8.txt`, `z-7-7.txt`, `z-7-8.txt` (plain circulants, 125–140 parts), for
`perm_sat_up` with k = s,t and `scripts/check_perm_cert_st.py`.
- First probes time out: (6,7) on Z_251 at 120 s (350,066 clauses), (7,8) on Z_277 and Z_281 at 60 s.
- Kuznetsov's largest known cyclic colourings are of order 126 or 133 for (6,8) and 202 or 215 for (7,8), so
  these instances are expected to be empty. His lists are not claimed complete for them.

## What it means for the search

- A K8-free colouring of K282 with a large automorphism group has that group's order built from the primes below
  149 other than 97, or from 251–281. Paley(281) plus a vertex would be the p = 281 case.
- No such colouring is a substitution with a block of 28 to 247 vertices.
- The plan guessed "(5,8)-circulants for p ≤ 227, (6,8) for 229–263, (7,8) above". The bounds do better: nothing
  is left to compute below 251. They also correct it: 269 and 271 need (7,7) as well.
