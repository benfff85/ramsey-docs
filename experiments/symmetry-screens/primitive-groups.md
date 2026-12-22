# Primitive groups of degree 282–400 (2026-11-11, plan Track 3a)

> **Finished** · 2026-11-11 · [Symmetry screens (October to December 2026)](README.md) · [Home](../../README.md)
>
> **In short:** 448 primitive-group colouring families of K282 to K400: 445 complete, 0 zeros, 3 affine timeouts. No non-affine group gives a K8-free colouring.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

**Result: no colouring of K_n, 282 ≤ n ≤ 400, that is invariant under a non-affine primitive group avoids a
monochromatic K8.** Every such family is complete and CERTIFIED with 0 zeros.

## What was run

`scripts/gap_primitive_families.g` reads GAP's primgrp library and writes one family per primitive group: the
colourings are the unions of the group's orbits on edges. `results/perm-screen/run-sat.sh` then runs `perm_sat`
(60 s limit, k = 8) and certifies every complete through `check_perm_cert.py`.

| | library groups | natural A_n, S_n | rank 2 (2-transitive) | exported | rank above the cap |
|---|---|---|---|---|---|
| degree 282–300 (cap 60) | 172 | 38 | 21 | 106 | 7 |
| degree 301–400 (cap 40) | 701 | 200 | 86 | 342 | 73 |

- A 2-transitive group has one edge orbit, so nothing to test.
- All 80 groups above the cap are affine of prime or prime-square degree (Z_p or Z_19² with few multipliers).
  They are Cayley families with 42–198 parts. Those of order 282–300 are in the Cayley screen's lists.

## Results

| file | families | complete and CERTIFIED | timeouts | zeros |
|---|---|---|---|---|
| `p282-300.jsonl` | 106 | 103 | 3 | 0 |
| `p301-400.jsonl` | 342 | 342 | 0 | 0 |

- **Non-affine groups (almost simple, diagonal, product action): 142 families, all complete, 0 zeros.** They have at
  most 17 parts and none took more than 0.1 s. Among them are PGL(2,19) on 285 points, S13 and A13 on the 286
  triples, U5(2) on 297 points and the PSL(2,25) family on 300 points.
- **Affine groups: 306 families, 303 complete, 0 zeros.** The three timeouts are `g283_p6_r48` (m = 47),
  `g289_p22_r45` (m = 44) and `g289_p19_r49` (m = 48). By order and part count they match the Cayley families
  `c283_1_44_m47`, `c289_2_37_m44` or `c289_2_39_m44`, and `c289_2_173_m48`, which are timeouts in the Cayley
  screen too.
- Total 253 core-seconds.

## Positive control at degree 281

`p281-control.*`: the same pipeline on the 12 primitive groups of degree 281 with rank 3–60, which are Z_281 ⋊ Z_d.
Paley(281) is invariant exactly when d divides 140.

| d | 5 | 7 | 8 | 10 | 14 | 20 | 28 | 35 | 40 | 56 | 70 | 140 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| parts | 28 | 20 | 35 | 28 | 20 | 14 | 10 | 4 | 7 | 5 | 4 | 2 |
| zeros found | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 1 | 1 |

Nine families with a zero, three without, as predicted. All 12 are complete and CERTIFIED.

## Files

- `pA-B.txt`: family lines `g{n}_p{i}_r{rank} n | generators`, i the library index. `.info`: every library group
  with its order, rank and O'Nan–Scott type. `.gap.out`: GAP's output.
- `pA-B.jsonl`, `.check`, `.log`: results, certificate verdicts, the runner's log.
- `scripts/perm_families.py` `with_syms` now passes names that start with `g` through unchanged (test added).
