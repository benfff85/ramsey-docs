# Lex rerun of the open rerun900 coset families (plan v4, 2026-12-06)

- `../rerun900/` held the 1,463 coset-family timeouts (42 at 300 s, 1,421 at 60 s), in 59 batches of 25.
  - 17 batches ran at 900 s plain: about 4 core-h each, with 211 timeouts again.
  - The other 42 were held at 0 lanes in `results/hunt-queue.txt`.
- `build.py` takes the 42 unrun batches whole, plus the 211 timeouts. That makes **1,249 families of 47–100 parts at
  282–300**, in 13 batches of 100 sorted by parts.
  - By order: 25 at 282, 2 at 283, 4 at 284, 18 at 285, 12 at 286, 4 at 287, 7 at 289, 23 at 290, 10 at 291,
    18 at 292, 1 at 293, 148 at 294, 3 at 295, 85 at 296, 39 at 297, 2 at 298, 5 at 299, 843 at 300.
  - Each line is `name n | gens | syms`.
- The run: the first entry of `results/hunt-queue-lex.txt` (tag `r900lex`). It uses fill-lanes8.sh's lanes:
  `perm_sat_up-20261206N`, `PERM_UP_LEX=1`, `PERM_UP_LEX_MAX=256`, 120 s, certificates.
- Why lex: on 12-06 it found Paley(281) in a 70-part circulant family in 190 s. Plain found nothing in 3,600 s
  (`results/circ-exact/README.md`).
- **Chunks:** every `bNNNN.jsonl.chunks` is a link onto the NVMe (`ramsey-scratch.noindex/r900lex/`).
