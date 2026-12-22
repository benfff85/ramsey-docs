# Symmetric sub-families of wave 3's timeouts (2026-11-20)

> **Finished** · 2026-11-20 to 2026-11-29 · [Wave 3: the main search at 282–286](README.md) · [Home](../../README.md)
>
> **In short:** 177,580 sub-families from 11,104 wave-3 parents, first pass at 15 s; a 120 s sample certified 5 of 8. One rejected certificate was re-run and certified.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

Wave 3 ([`docs/2026-10-26-prescribed-automorphism-screen.md`](../symmetry-screens/2026-10-26-prescribed-automorphisms.md), "Wave 3": Z_N on copies of unequal sizes, 282–300
points) left **11,104 timeouts at 60 s** (242 with m ≤ 100, 4,121 with 101–150, 6,741 with 151–200), 0 zeros.
The 11-07 sub-family runs took Cayley timeouts only, so these never had one.

`build.sh`: the timeouts' lines from `../sat-wave3*.txt` → `perm_families.py --syms` → `scripts/sym_subfamilies.py`
→ `symsub/bNNNN.txt` (100 per batch, by part count). Smoke test: 3 parents (y1008_168-72-48, 288 points) gave 28
sub-families with 89–135 parts.

## Built 15:3xZ

- 11,104 parents, all with symmetries; **177,580 sub-families** (10 parents skipped, group above 50,000:
  `subs.txt.skipped`), m 8–199, mostly 100–160 (m < 60: 5,167; 60–99: 35,315; 100–139: 91,965; 140–199: 45,133).
  1,776 batches of 100 in `symsub/`.
- Sample (`sample-test/`, 8 sub-families across the batches, 120 s, one job): 5 complete and CERTIFIED in 0.0–0.94 s,
  3 timeouts (m 133, 176, 196). The split is bimodal (under 1 s or past 120 s), so the first pass runs at **15 s**:
  at 120 s the set would cost about 140 M4-hours, nearly all of it in timeouts.
- Queue entry `w3sub` (15 s, at most 3 lanes), ahead of the degree-288 sub-families. Its timeouts get a longer pass
  later.

**Transient certificate rejection, 2026-11-29 00:27Z.**
- In `symsub/b1226`, lrat-check did not verify the proof of `y192_192-96_f4_a95_s2_m135`, a complete family (n 292, 23,768 clauses, 4.65 s).
- The other 61 complete families in the batch were certified.
- That one family was re-run with the same binary (md5 0915ac7e) through `run-sat.sh`. It was **CERTIFIED** (UNSAT verified by lrat-check, 0 zeros), in `recheck-20261129/`.
- `b1226.log`, `b1226.jsonl.check` and `c007.txt.check` now say 62 of 62 certified. The originals are kept in `recheck-20261129/*.orig`.
- **Likely cause:** memory or CPU pressure on the M4 at the time (exact-window and descent jobs were running). The rerun verified cleanly.
