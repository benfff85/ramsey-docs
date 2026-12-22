# Lex rerun of wave 3's timeouts (plan v4, 2026-12-06)

> **Superseded** by [Wave 3, first pass: 30 seconds each](first-pass-30s.md) · 2026-12-06 to 2026-12-07 · [Wave 3: the main search at 282–286](README.md) · [Home](../../README.md)
>
> **In short:** Lex 120 s rerun plan for 11,104 wave-3 timeouts in 112 batches; split on 12-06 so 282-286 runs separately and 287-300 stays here.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

- **What.** Wave 3 of the prescribed-automorphism screen (Z_N on copies of unequal sizes, 282–300 points;
  [`docs/2026-10-26-prescribed-automorphism-screen.md`](../symmetry-screens/2026-10-26-prescribed-automorphisms.md)) left **11,104 families OPEN at 60 s**: 242 with m ≤ 100,
  4,121 with m 101–150 and 6,741 with m 151–200.
  - Their symmetric sub-families ran from 11-20 ([`../wave3-symsub/`](sub-families.md)).
  - The full families never ran again.
- **Batches (`build.py`).** The lines with symmetries come from `../wave3-symsub/parents-syms.txt`.
  - The names carry no part count, so the families are ordered by the pass that timed out on them (wave3, wave3b,
    wave3c, which is by parts), then by name.
  - 112 batches of 100. The chunk directories are links onto the NVMe (`ramsey-scratch.noindex/w3lex/`).
  - By order: 808 at 282, 711 at 283, 585 at 284, 28 at 285, 542 at 286, …, 1,141 at 300.
- **Run.** The fourth entry of `results/hunt-queue-lex.txt` (tag `w3lex`), after the coset rerun900, the g288big
  and the Cayley lex reruns. It uses `coset-families/fill-lanes8.sh` lanes: `perm_sat_up-20261206N`,
  `PERM_UP_LEX=1`, `PERM_UP_LEX_MAX=256`, 120 s. Every complete is certified.
- **Why.** On 12-06 lex found Paley(281) in a 70-part circulant family in 190 s, where plain found nothing in 3,600 s
  ([`results/circ-exact/README.md`](../symmetry-screens/circulants-near-282.md)).

**12-06 23:50Z: split (plan v5 A1).** The 2,674 families at 282–286 moved to [`../wave3-lex-282/`](first-pass-30s.md), which runs first.
- This directory keeps the other **8,430 (287–300) in 85 batches** (b0000–b0084), in the same order, and reuses the
  NVMe links.
- The original 112 batches and their links are in `orig-batches/`, and the original list is `included.txt.orig`.
- `../wave3-lex-282/split.py` did the split.
