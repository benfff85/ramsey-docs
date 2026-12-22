# Lex rerun of the Cayley-family 300 s timeouts (plan v4, 2026-12-06)

> **Finished** · 2026-12-06 to 2026-12-12 · [Symmetry screens (October to December 2026)](README.md) · [Home](../../README.md)
>
> **In short:** Lex rerun of 29,074 Cayley families: 10,988 certified, 18,086 timed out at 120 s. No zeros at 282-300; the Paley(281) positive control was recovered, and 18 timeouts at 282-286 moved to long282.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

**What.** Every family that the prescribed-automorphism screen left OPEN after its longest plain passes
(`../sym-sub/t300b-timeouts.txt`, `t300c-timeouts.txt` and `t300k4-timeouts.txt`; see
[`docs/2026-10-26-prescribed-automorphism-screen.md`](2026-10-26-prescribed-automorphisms.md)), now run with lex-leader symmetry breaking.
- Their symmetric sub-families were all screened in November (sym-sub run 1). The only zero was Paley(281).
- The full families were never closed.

**Why now.** On 12-06, lex found Paley(281) in the 70-part circulant family z281_h4_0 in 190 s. Plain found nothing in
3,600 s ([`../../circ-exact/README.md`](circulants-near-282.md)). In November, `c281_1_53_m70` hid Paley(281) through four plain timeouts of up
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
  `results/hunt-queue-lex.txt`, behind [`coset-families/rerun900-lex/`](coset-lex-rerun.md) and the g288big lex rerun. So
  `coset-families/fill-lanes8.sh` adds lanes as the hunt lanes free up.
- A watcher reports any batch log with a zero, ZERO, REJECTED, UNCERTIFIED, FAILED, INCOMPLETE, MISSING or a
  Traceback.
- **Chunks:** b0001–b0290's `bNNNN.jsonl.chunks` are links onto the NVMe (`ramsey-scratch.noindex/caylex/`). b0000
  was claimed before the links were made, so its chunk directory is on the internal disk.

**Results.**
- **b0000 (lane 590, 120 s, 15:13–16:25Z): 100 families, 49 complete and CERTIFIED, 51 timeouts, 1 zero, 2.0 core-h.**
  - **The control passed.** The zero is in c281_1_53_m70 and decodes to exactly Paley(281): the red distances are the
    140 quadratic residues. That is the family that hid Paley through four plain timeouts of up to 300 s in November.
  - By parts (complete / run): 40s 5/8, 50s 33/37, 60s 6/7, 70s 3/24, 80s 2/16, 90s 0/8. Lex closes most families
    below 70 parts, which plain had left open at 300 s. Above 70 parts it rarely closes within 120 s.
  - Completions took a median of 13 s, a 90th percentile of 52 s and at most 110 s. So 86% of the batch's CPU went
    to timeouts.
  - By order (complete / run): 282 0/6, 283 0/1, 284 0/1, 285 3/9, 286 7/11, 287 1/2, 289 0/5, 290 3/18, 291 3/6,
    292 4/11, 293 0/1, 294 28/28.
- **Consequences (16:28Z):**
  - New lanes on this directory run a 30 s first pass; the cap in `results/hunt-queue-lex.txt` went from 120 to 30.
    Lane 590 keeps 120 s.
  - Timeouts at 282–286 go to [`../../long282/`](../wave-3/long-runs.md) for 2 h lex runs, after removing duplicates of the circulant passes.
    b0000 gave 12 new families there; its other 6 were circulant families already in pass 4 or pass 5.

## Done, 2026-12-12 08:49Z
- **All 29,074 families have a result** (from the per-family `b*.jsonl`):
  - 10,988 complete, every one CERTIFIED (10,988 lrat-check lines in the `.check` files);
  - 18,086 timed out at 120 s.
- **Zeros:** none at 282–300. The only zero is the positive control `c281_1_53_m70` (Paley(281)), as built.
- **282–286:** 10 of the 28 are certified. The 18 timeouts are all in [`../../long282/`](../wave-3/long-runs.md) (checked 12-12 against its
  README and family files), so none are left to route.
- **Note:** the `TIMEOUT (not screened)` log lines truncate their name lists (281 of 291 do). Use the `.jsonl`.
