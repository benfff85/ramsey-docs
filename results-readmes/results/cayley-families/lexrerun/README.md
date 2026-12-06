# Lex rerun of the Cayley-family 300 s timeouts (plan v4, 2026-12-06)

**What.** Every family that the prescribed-automorphism screen left OPEN after its longest plain passes
(`../sym-sub/t300b-timeouts.txt`, `t300c-timeouts.txt` and `t300k4-timeouts.txt`; see
`docs/2026-10-26-prescribed-automorphism-screen.md`), now run with lex-leader symmetry breaking.
- Their symmetric sub-families were all screened in November (sym-sub run 1). The only zero was Paley(281).
- The full families were never closed.

**Why now.** On 12-06, lex found Paley(281) in the 70-part circulant family z281_h4_0 in 190 s. Plain found nothing in
3,600 s (`../../circ-exact/README.md`). In November, `c281_1_53_m70` hid Paley(281) through four plain timeouts of up
to 300 s.

**The batches (`build.py`).**
- 29,593 lines merge to 29,074 families: 519 names were in two lists, with identical lines.
- Each line is `name n | gens | syms`. The syms are the normaliser elements that sym-sub used, and
  `scripts/perm_families.py --syms` passes them through unchanged (checked).
- 291 batches of 100, `b0000.txt` to `b0290.txt`.
- The 582 families not of order 288 come first, sorted by order then parts: b0000–b0005. They include all 28 at
  282–286 (6 at 282, 1 at 283, 1 at 284, 9 at 285, 11 at 286).
- The 28,492 of order 288 follow, by parts (80–99 for most).
- `included.txt` lists the names.
- **Built-in positive control:** the first family of b0000 is `c281_1_53_m70`. Its zero, Paley(281), must come out.

**The run.**
- `run-batches.sh` lanes: `perm_sat_up-20261206N`, `PERM_UP_LEX=1`, `PERM_UP_LEX_MAX=256`, 120 s, 2 jobs per lane.
- `run-sat.sh` certifies every complete with `check_perm_cert.py`, which rebuilds the lex clauses. The timeout
  certificates are reaped.
- Lane 590 was started by hand at 15:13Z (log `../run-caylex-lane590.log`). The directory is also the third entry of
  `results/hunt-queue-lex.txt`, behind `coset-families/rerun900-lex/` and the g288big lex rerun. So
  `coset-families/fill-lanes8.sh` adds lanes as the hunt lanes free up.
- A watcher reports any batch log with a zero, ZERO, REJECTED, UNCERTIFIED, FAILED, INCOMPLETE, MISSING or a
  Traceback.
- **Chunks:** b0001–b0290's `bNNNN.jsonl.chunks` are links onto the NVMe (`ramsey-scratch.noindex/caylex/`). b0000
  was claimed before the links were made, so its chunk directory is on the internal disk.

**Results.** (to be filled in as batches finish)
