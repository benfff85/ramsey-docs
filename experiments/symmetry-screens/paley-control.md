# The run's first ZEROS line is Paley(281) at order 281 (2026-11-11)

> **Finished** · 2026-11-11 · [Symmetry screens (October to December 2026)](README.md) · [Home](../../README.md)
>
> **In short:** Sub-family pass recovered Paley(281) zeros from parent c281_1_53_m70, which four timed-out full runs missed. Verified 0 mono K8; a control, not a K282 colouring.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

Not a K282 colouring. It is a positive control, and it shows a timeout hiding a known zero.

## What fired

M1 batch b0692 (parent batch p0692, 40 parents, 374 sub-families, all complete and CERTIFIED) reported

    ZEROS: [('c281_1_53_m70_s0_m10', ['1101101000']), ('c281_1_53_m70_s1_m14', ['11011011000100'])]

The parent `c281_1_53_m70` is Z_281 with the multiplier 53 (53² = −1, order 4), so 70 parts. It is the only
order-281 parent among the 29,003 of run 1.

## Verification on the M4

- `p0692.txt` has md5 582e2ecd… on both machines. Its sub-family list regenerates on the M4 to md5 85896359…, the
  value in the M1's `b0692.gen`.
- `verify.py zero-fams.txt .` expands each zero through `perm_families.edge_orbits`:
  - m = 10: 10 parts of 3,934 edges, 5 in colour 1. m = 14: 14 parts of 2,810 edges, 7 in colour 1.
  - Both are circulants whose colour-1 distances are exactly the quadratic residues mod 281.
  - The two 39,340-character edge strings are identical (md5 e28f9d49…).
- `target/release/clique_census FILE 281 8 8` counts 0 monochromatic K8 in each.

## Why it matters

The parent itself was a timeout four times, with no zero found:

| pass | budget | solver | iterations | clauses | zeros |
|---|---|---|---|---|---|
| shards s0064 | 10 s | `perm_sat` | 511 | 132,860 | none |
| t60 b0005 | 60 s | `perm_sat` | 1,496 | 395,780 | none |
| t300 b0002 | 300 s | `perm_sat` | 1,917 | 511,070 | none |
| t300k4 b0003 | 300 s | `perm_sat_multi` K = 4 | 610 | 645,190 | none |

Yet Paley(281) is one of its colourings: the residues form the subgroup of order 140, which contains ⟨53⟩.
The sub-families found it in 0.04 s (3 iterations, 120 clauses) and 0.05 s (6 iterations, 560 clauses).

- **The sub-family pass works as designed.** It recovered a zero that four full passes of the parent missed. It can
  only do so because Paley has symmetry beyond the parent's group.
- **A timeout hides zeros at order 281 too**, not only at orders 186–206 (the plan's recall table).
- **`c281_1_53_m70` is the best benchmark instance we have**: a satisfiable family at the target order, with 70
  variables, that the screen cannot solve. The ladder at order 281 is m = 28 (`c281_1_49_m28`, solved in 1.2 s),
  m = 70 (this one) and m = 140 (plain circulants, never run). No multiplier subgroup lies between: the subgroups
  of Z_281* that contain −1 and lie inside the residues have orders 2, 4, 10, 14, 20, 28, 70, 140.

## Files

- `parent.txt`: the parent's family line. `zero-fams.txt`: the two sub-family lines.
- `c281_1_53_m70_s0_m10.bits`, `c281_1_53_m70_s1_m14.bits`: the expanded colourings (upper triangle, row-major).
- `verify.py`: the expansion and the comparison with the residues.
- The M1's watcher now skips this one line: `.tmp/watchers/wait-m1-symsub3.sh` with `known-zeros-m1b.txt`.
