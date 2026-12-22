# Imprimitive actions of almost simple groups, degree 282–400 (2026-11-11, plan Track 3a)

> **Finished** · 2026-11-11 · [Symmetry screens (October to December 2026)](README.md) · [Home](../../README.md)
>
> **In short:** 382 imprimitive almost simple group families of degree 282-400 screened: 379 complete and certified, 0 zeros. Three timed out at 60 s.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

**Result: 382 families, 379 complete and CERTIFIED, 0 zeros.** Three time out at 60 s: `g330_as12_1_m59`,
`g330_as12_3_m58`, `g364_as15_1_m48`.

`scripts/gap_almost_simple_families.g` takes every almost simple group in GAP's primitive library (degree at most
1000, order at most 10^7; 213 up to isomorphism) and every class of subgroups of index 282–400, found by descending
through maximal subgroups. The family is the group's action on that subgroup's cosets. The primitive actions
themselves are in [`../primitive-families/`](primitive-groups.md). Examples here: PSL(2,19) on the 285 cosets of A4, PGL(2,17) and
PSU(3,3) on 288 points.

- `as282-400.*`: groups 1–202, 375 families (372 certified).
- `as282-400b.*`: groups 203–213, 7 families (all certified). In this part the 5 groups with socle PSL(2,q),
  q ≥ 200, are skipped: their only subgroups of index at most 400 are point stabilisers of the projective line,
  which give one edge orbit. The first export spent five hours reaching them and was stopped at group 203.
- `.groups` lists each group (order, the degree it was taken from, socle); `.info` the classes found and their
  part counts; `.jsonl`, `.check`, `.log` the screen, run with `perm_sat_up` at 60 s.
- Families have at most 59 parts and no symmetry section.
