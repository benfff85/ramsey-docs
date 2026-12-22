# Exact circulant families near 282 (plan v4 C2, 2026-12-06)

> **Finished** · 2026-12-06 · [Symmetry screens (October to December 2026)](README.md) · [Home](../../README.md)
>
> **In short:** Exact circulant search at 282-286: full Z281 family timed out after 6 h, but lex on a 70-part sub-family found Paley(281) in 190 s; full families judged out of reach.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

**Question.** Is there a K8-free symmetric circulant 2-colouring of K_N for N = 282–286? A zero at N ≥ 282 proves
R(8,8) ≥ N + 1.
- Exoo and Tatarevic searched these circulants heuristically. Our Cayley screen covered only sub-families of ≤ 26
  parts, and local search on the full Z282 family floored near 885K mono K8.
- No exact closure exists.

**Families (`circfam.py N…` writes `cN.fam`).**
- The parts are the distances d = 1..N/2 (generators: the translation and the negation).
- The symmetry section lists generators of the multipliers x → ux, for `PERM_UP_LEX`, so each circulant is searched
  once per multiplier orbit.

**Calibration: Z281 (`c281`).** The October lazy SAT, without lex, could not recover Paley(281) inside Z281.
- 12-06 07:59Z: a lex run started with a 6 h cap (`c281.k8.out`, certificate on the NVMe `circ-exact/`).
- **Result, 13:59Z: timeout. No zero after 6 h** (lex over 140 symmetries, 2,543,868 lazy clauses, 104M checks; about
  3.3 CPU-h on the loaded M4). The solver cannot recover Paley(281), a known zero, inside the full family.
- **So, by plan v4's Gate 2 rule, the full families at 282–286 are out of reach**, and C2 goes to sub-families. The
  first of those is pass 4 of the multiplier screen ([`../recall-circulants/mult/`](multiplier-circulants.md)): orders 282–300, 165 families of
  6–80 parts, started 14:03Z.
- `cq.sh` stays ready for any full family that becomes worth a long run.

**Lex vs plain on a sub-family that hides Paley (`cal/z281_h4_0`, 12-06 14:03–15:03Z).** The family is the circulants
on Z281 fixed by the order-4 multipliers, 70 parts. It contains Paley(281). `cal/z281_h4_0-lex.fam` is the pass-3
family line plus `cal/addsyms.py`'s `| syms` section (generators of the unit group of Z281, 70 part symmetries). Both
arms ran side by side on the N binary, `8 1 - 3600`, on the loaded M4 (load average ~80).

| arm | result | time | lazy clauses | checks |
|---|---|---|---|---|
| `PERM_UP_LEX=1` | **zero found** | **190 s** | 93,883 | 2.8M |
| plain | timeout, no zero | 3,600 s | 591,401 | 21.2M |

- The zero decodes to exactly Paley(281): the red distances are the 140 quadratic residues.
- So on a 70-part circulant family lex is at least 19 times faster to the known zero. Plain never got there.
- Consequences:
  - pass 4's 14 plain timeouts rerun with lex (`../recall-circulants/mult/lex4/`);
  - the 22 multiplier families of 82–113 parts at 282–300, which pass 4 left out, run with lex as pass 5
    (`../recall-circulants/mult/pass5/`). These include z282_h4_p95, the Klein-four multiplier family at exactly 282
    vertices.
- The full families (141–150 parts) stay out of reach. The same lex setting missed Paley in c281 (140 parts) in 6 h.

**The queue (`cq.sh CAP N…`).**
- Each family runs with lex, CAP seconds and a certificate, and a closure is certified at once (`check_perm_cert.py`,
  no ties).
- A zero is decoded by `scripts/fam_decode.py` and recounted by `promote.sh --dry` (four counters), and the queue
  stops. One line per family goes to `cq.log`.
- **Self-test (`cq-selftest.log`, 12-06 13:10Z):** Z101 at k = 8 gave 4 zeros in 0.01 s. The decode and the four
  counters gave 0 mono K8 at 101 vertices, and the queue stopped.

**`scripts/fam_decode.py FAM ZERO OUT`** decodes a zero for any family file. Its parts are numbered by
`sym.edge_parts`, as in perm_sat_up. It reproduces both d109i zero seeds (Mathon's 220, four counters 0) byte for byte,
and one flipped part bit changes the seed.
