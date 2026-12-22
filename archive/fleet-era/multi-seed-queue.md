# Multi-seed basin program — 2026-07-02

> **Finished** · 2026-07-02 to 2026-07-17 · [The local-search fleet, April to October 2026](README.md) · [Home](../../README.md)
>
> **In short:** Multi-seed basin program: five Paley(281) seed queues with floors 27,104–27,798 rotated to campaigns 11–15. opt_3 added as campaign 16 on 07-17. Program complete.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

Paley(281)+row-opt seeds, recount-verified, pairwise Hamming 122-157 (diverse basins).
opt_1 EXCLUDED (byte-identical to original campaign-10 seed / explored basin).

| queue | file | mono-8 floor | campaign |
|---|---|---|---|
| 1 | opt_9.txt | 27104 | 11 (planned) |
| 2 | opt_4.txt | 27668 | 12 (planned) |
| 3 | opt_2.txt | 27677 | 13 (planned) |
| 4 | opt_7.txt | 27741 | 14 (planned) |
| 5 | opt_8.txt | 27798 | 15 (planned) |

Rotation: descend each ~2 days to wall, bank floor, flip RAMSEY_CAMPAIGN_ID to next.

## Extra seed (2026-07-17)
Program complete (c11–c15 banked; c11 & c13 deep-wall re-run). The owner asked for one
more. Picked **opt_3** = the most-independent UNUSED seed (min Hamming 141 to any
run seed; seed floor 28,153) → **campaign 16** (graph/stage 23815, total_pairs
392,455,868). Unused seeds ranked by independence: opt_3(141) > opt_6(132) >
opt_10(131) > opt_5(129) > opt_11(127) > opt_12(122). `rotate_c16.sql` here.
Reminder: seed floor does NOT predict basin floor (opt_9 had the lowest seed floor
*and* the best basin, 25,881).
