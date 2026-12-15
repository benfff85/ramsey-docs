# Inventory audit · 14 December 2026

[Results](../../../RESULTS.md) · [Ledger guide](../ledger/README.md) · [Benchmark design](../solver-ab/README.md)

The private SQLite inventory built at **08:59 UTC** flagged 999 names as complete without a matching certificate.
The underlying 1,075 records contained 1,038 completions and 37 timeouts. Every name had at least one completion.
No run in this cohort reported a zero. The audit applies only to these names.

| Evidence | Names | Vertices |
|---|---:|---|
| Saved proofs independently checked during the audit | 6 | 529 and 625 |
| Benchmarks equivalent to 14 certified originals | 30 | 282–300 |
| Earlier controls equivalent to certified inputs | 2 | 281 |
| Identical input certified under a self-test name | 1 | 231 |
| Historical runs without proof evidence | 960 | 171–280 |
| **Total** | **999** | |

**All 36 flagged names at 282 or above have supporting evidence.** Of the 999, six have fresh direct checks
and 33 rely on earlier verdicts under other names. The other 960 remain uncertified. This review did not
convert those observations into closures or establish a new Ramsey bound.

## Partial field batch

The wide field batch covered 218 inputs at orders 513–1024. The checker independently verified LRAT proofs
with zero solutions for `f529_e2`, `f529_e3`, `f529_e22`, `f529_e24`, `f625_e2` and `f625_e24`.
The remaining 212 inputs have no completion in this batch. Two of them, `f529_e176` and `f625_e208`, have
unfinished certificates. The 283–512 screen was a separate experiment.

## Matching inputs across runs

Each benchmark was compared with its certified original by checking that a vertex bijection carries the
entire edge partition from one to the other. Two benchmark names beginning with `c284_4_3_m71` each occur
under two labellings. Checking both versions gives 32 benchmark maps. Two more maps verify the 281-vertex
controls. The 231-vertex self-test input matches exactly after dropping the name.

| Certified input | Names in the flagged set |
|---|---|
| `c281_1_60_m35` | `z281_h8_1` |
| `c282_1_135_m71` | `c282_1_135_m71_r1`, `c282_1_135_m71_r2` |
| `c284_4_3_m71` | `c284_4_3_m71_r1`, `c284_4_3_m71_r2` |
| `c288_308_169_m69` | `c288_308_169_m69_r3`, `c288_308_169_m69_r4` |
| `c288_512_156_m79` | `c288_512_156_m79_r2` |
| `c288_674_93_m71` | `c288_674_93_m71_r2`, `c288_674_93_m71_r4` |
| `c288_70_28_m64` | `c288_70_28_m64_r1`, `c288_70_28_m64_r2`, `c288_70_28_m64_r3`, `c288_70_28_m64_r4` |
| `c288_798_423_m67` | `c288_798_423_m67_r1`, `c288_798_423_m67_r2` |
| `c294_21_30_m55` | `c294_21_30_m55_r2`, `c294_21_30_m55_r3`, `c294_21_30_m55_r4` |
| `g281_p14_r8` | `z281_h40_6` |
| `g282_s4_31_1_m71` | `g282_s4_31_1_m71_r1`, `g282_s4_31_1_m71_r2` |
| `g286_s4_32_2_m65` | `g286_s4_32_2_m65_r1`, `g286_s4_32_2_m65_r2` |
| `selftest_z231_h10_4` | `z231_h10_4` |
| `z283_h6_0` | `z283_h6_0_r1`, `z283_h6_0_r2` |
| `z285_h8_4` | `z285_h8_4_r1`, `z285_h8_4_r2` |
| `z291_h8_1` | `z291_h8_1_r1`, `z291_h8_1_r2` |
| `z300_h8_1` | `z300_h8_1_r1`, `z300_h8_1_r2` |

These links explain reuse of evidence. The inventory builder matches by name, so a linked name may still
appear as uncertified in later snapshots. The run files, checker logs and explicit permutations remain local.
The [multiplier report](../recall-circulants/mult/README.md) also records a separate correction to the positive cases.
