# Cube hunt: does splitting find zeros the unsplit solver misses? (2026-11-20)

> **Finished** · 2026-11-20 · [Symmetry screens (October to December 2026)](README.md) · [Home](../../README.md)
>
> **In short:** Control test on c281_1_53_m70: splitting into 64 cases did not find Paley(281). Both candidate cases timed out at 300 s with no zero. Symmetric sub-families find it instead.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

**No, not on the one control tried.** `c281_1_53_m70` (Z_281 with the order-4 multiplier 53, 70 parts) contains
Paley(281) and times out unsplit at 300 s (four passes). Split on its 6 largest parts (`make_cubes.py`, parts
1–6), Paley lies in case `101101` or `010010` (its colours on those parts, or the complement's, depending on which
colour the solver pins part 0 to). **Both cases time out at 300 s** with no zero (`direct/k6_*.jsonl`,
`perm_sat_up-20261112h`, `PERM_UP_HINT_FIX=6`). A case keeps 64 free parts, and that is still beyond the solver.

What does find Paley in this family is extra symmetry: its sub-families `c281_1_53_m70_s0_m10` and `_s1_m14` give
it in 0.04 s ([`results/cayley-families/sym-sub/paley281-control-20261111/`](paley-control.md)). So the hunt goes to symmetric
sub-families, not to cases: the coset timeouts' sub-families (`results/coset-families/symsub/`).

- `run-hunt.sh FAMILY_FILE K MAXSEC JOBS [NICE]`: every case of a split, no certificate, first zero per case. The
  full 64-case run was stopped after the two candidate cases answered.
- Not tried: deeper splits (k = 10–16), or splitting the circulants of order 196 and 203, where thousands of
  K8-free colourings are known.
