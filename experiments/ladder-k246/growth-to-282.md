# n246 grown to 282: how many mono K8 does the ladder's structure carry at 282? (2026-11-30)

> **Finished** · 2026-11-30 · [The repair ladder: a K8-free K246](README.md) · [Home](../../README.md)
>
> **In short:** Conflicts grew super-linearly, 255 at 247 to 2,874 at 251; extrapolated to 282 they land far above Paley(281)+1's 24,927 mono K8, so not a better fleet seed.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

**Question:** could a K282 grown from the K246 ladder zero (c204 core + 42 extras) start below Paley(281)+1's 24,927
mono K8? If so it would be a softer basin for the idle GPU fleet (pair-move descent at 282).

**Method** (`grow.sh`): one vertex at a time, `repair --extend 2000` (tabu row search from the cheapest copy) then
60 s of repair, from `ladder-seeds/n246.txt`.

**Result: no.** Conflicts grow super-linearly: 255 at 247, 690 at 248, 1,176 at 249, 1,921 at 250, 2,874 at 251 (`g1.log`; steps +435, +486, +745, +953); stopped at 251 on
the M4's CPU budget. At this rate 282 lands far above 24,927, so the ladder structure is not a better fleet seed by
naive extension. (A 20,000-step row search took >4 min per vertex at 247: `g1-aborted-20000steps/`.)
