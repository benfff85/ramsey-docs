# Wave 3's families at 282–286, first (plan v5 A1, 2026-12-07)

> **Finished** · 2026-12-06 to 2026-12-07 · [Wave 3: the main search at 282–286](README.md) · [Home](../../README.md)
>
> **In short:** Wave 3's 2,674 families at 282-286 get a 30 s lex first pass: 640 complete and certified, 2,034 timeouts, 0 zeros, no rejected or uncertified certificates.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

**What.** These are the 2,674 wave-3 families with 282 ≤ n ≤ 286: 808 at 282, 711 at 283, 585 at 284, 28 at 285 and
542 at 286.
- Wave 3 is Z_N on copies of unequal sizes ([`docs/2026-10-26-prescribed-automorphism-screen.md`](../symmetry-screens/2026-10-26-prescribed-automorphisms.md)).
- Each was OPEN at 60 s plain. Their symmetric sub-families were screened from 11-20 ([`../wave3-symsub/`](sub-families.md)).
- Most have 101–200 parts.

**Why separate.** 282–286 is where a zero is likeliest, and a zero there proves R(8,8) ≥ 283. In [`../wave3-lex/`](lex-rerun-plan.md) these
families were spread over all 112 batches and queued fourth, behind days of order-288 work.

**How it was made (`split.py`, 12-06 23:50Z, before any wave3-lex batch was claimed).**
- [`../wave3-lex/`](lex-rerun-plan.md)'s 112 batches and their chunk links moved to `../wave3-lex/orig-batches/` (renamed, not deleted).
- Here: the 2,674 families, ordered by n, then in wave3-lex's order (pass band, then name). They are in 27 batches of
  100, with chunk links onto the NVMe (`ramsey-scratch.noindex/w3lex282/`).
- [`../wave3-lex/`](lex-rerun-plan.md) keeps the other 8,430 (287–300) in 85 batches.
- The script checks that the two sets together hold exactly the original 11,104 lines.

**The run.**
- It is the first entry of `results/hunt-queue-lex.txt` (tag `w3lex282`, one lane). The lane cap in
  `results/hunt-lanes-lex.txt` went from 7 to 8 for it, then to 9. The lane filler read the old queue and the new cap
  in one pass, so the 8th lane went to g288big (lane 613, 23:50:54Z).
- `coset-families/fill-lanes8.sh` lanes: `perm_sat_up-20261206N`, `PERM_UP_LEX=1`, `PERM_UP_LEX_MAX=256`, 30 s. Every
  complete is certified.
- A watcher reports any zero, REJECTED, UNCERTIFIED, FAILED, INCOMPLETE, MISSING or Traceback in the batch logs, and
  the end.
- Timeouts with ≤ 100 parts go to [`../../long282/`](long-runs.md) (`add.py`) for 2 h runs. The larger ones stay open (plan v5 §10).

**Result: the 30 s lex first pass is complete** (it ended before 08:56Z on 12-07).
- **2,674 families: 640 complete and CERTIFIED, 2,034 timeouts, 0 zeros, and no REJECTED or UNCERTIFIED
  certificate.**
- **By n** (closed / open): 282: 218 / 590; 283: 161 / 550; 284: 130 / 455; 285: 5 / 23; 286: 126 / 416.
- **Where the timeouts went:** all have more than 100 parts, so none went to long282. The 590 open at 282 have a
  300 s second pass ([`../wave3-lex-282-t300/`](second-pass-300s.md), running since about 07Z), and the open sets at 283–286 wait.
- **Isomorphism:** almost none are copies; the 20 copies are all at 286 (`../../dedupe-282/`).
