# The six field families left open in October, re-solved (2026-12-04/05)

**Background:** the Oct 27 field screen (`../sat-fields-frob.jsonl`, old `perm_sat`, 600 s) left 6 of the 54 families
in 283–512 as timeouts. They are Cayley colourings of the additive groups of GF(17²), GF(7³) and GF(19²), invariant
under ±1, the multiplicative subgroup and Frobenius. A zero in any of them would give R(8,8) ≥ 290.

**Re-run:** `perm_sat_up-20261112h` (md5 0915ac7e), 4 h limit, 3 jobs, via
`PERM_SAT_BIN=perm-sat-up/bin/perm_sat_up-20261112h sh results/perm-screen/run-sat.sh results/field-screen/open6/cand.txt 3 results/field-screen/open6/run1 14400`.
Every complete family is certified by lrat-check.

| family | n | parts | status | time | certificate |
|---|---|---|---|---|---|
| f343_e171_F | 343 | 59 | complete, 0 zeros | 2,439 s | **CERTIFIED** (LRAT) |
| f343_e342_F | 343 | 59 | complete, 0 zeros | 1,978 s | **CERTIFIED** (LRAT) |
| f289_e144_F | 289 | 80 | **timeout** at 4 h, 0 zeros found | 14,400 s | no completeness claim |
| f289_e288_F | 289 | 80 | **timeout** at 4 h, 0 zeros found | 14,400 s | no completeness claim |
| f361_e180_F | 361 | 99 | **timeout** at 4 h, 0 zeros found | 14,400 s | no completeness claim |
| f361_e360_F | 361 | 99 | **timeout** at 4 h, 0 zeros found | 14,400 s | no completeness claim |

**Final (2026-12-05):**
- 2 of 6 are closed and certified (the GF(7³) pair). The other 4 remain OPEN after 4 h each on perm_sat_up, 17.2
  core-h in all.
- **Next for them:** sub-family splitting (fix a few parts, as the symsub screens do) or much longer runs.

- The two f343 families have identical clause and check counts (797,308 / 21,071,902), so they are probably the same
  partition.
- Near-miss check (`../../repair/dead/nearmiss/`): f343_e171's best member found has 7.67M mono K8, nowhere near a
  zero.
