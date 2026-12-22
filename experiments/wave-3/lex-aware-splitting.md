# Lex-aware cubes (plan v5 A3 tooling, 2026-12-07)

> **Reference** · 2026-12-07 · [Wave 3: the main search at 282–286](README.md) · [Home](../../README.md)
>
> **In short:** Each case keeps the lex-leader clauses, so case zeros cover the whole family. Tests pass; fixed splits are unbalanced, so adaptive splitting is needed.

**What.** Split a family into the 2^K cases of K parts (not part 0, which the solver fixes red), and run every case
with the lex-leader clauses. That was refused before: `perm_sat_up` asserted that PERM_UP_LEX and fixed hint edges do
not mix.

**Why it is sound as one case of a full split.** The least member of each symmetry orbit satisfies every lex clause
and lies in exactly one case. So if every case is UNSAT, the family has no zero, and the cases' zeros together are
exactly the whole lex run's zeros.

**The changes.**
- **`perm-sat-up/bin/perm_sat_up-20261207C`** (md5 e058a484…, source md5 cc9b3906…; backup
  `src/main.rs.bak-20261207-precube`; built in `target-cube/`). It is the N binary plus `PERM_UP_LEX_CUBE=1`, which
  allows fixed hint edges under lex. Without it the assertion still fires. Every other behaviour is unchanged.
- **`scripts/check_perm_cert_cube.py`** (backup `.bak-20261207-prelex`) now handles the certificate's `lex E C L` line:
  - it rebuilds the lex group from the family's syms, exactly as the solver does (breadth first, the first E
    elements);
  - it fails if any element splits a part or if the count differs from E;
  - it adds the lex clauses with their auxiliary variables.

  The verdict keeps its prefix "CERTIFIED WITHIN UNITS: NAME," (check_cubes.py reads it) and adds "(lex over E
  symmetries)".

**Tests.**
- **Rust unit test `lex_cubes_together_keep_every_orbit`.** Circulants on 11, 13 and 17 vertices, diagonal and
  off-diagonal, each split on 1–2 parts: the union of the cases' lex zeros must equal the whole lex run's.
  - It was RED on the N source: the assertion fired.
  - It is GREEN on C.
  - A mutation (fixed hints treated as phases) makes it fail at the union assertion.
  - All 15 unit tests pass.
- **`test.sh BINARY`, on C:**
  - **T1 PASS:** c284_4_3_m71 split on 2 parts gives 4 cases, all `complete-within-hint`, 0 zeros. `check_cubes.py`
    prints "FAMILY CERTIFIED BY CASES": every case's LRAT proof checked with lex rebuilt, and the cases cover all 4
    colourings.
  - **T2 PASS:** z281_h10_2 split on 3 parts: the cases' zeros equal the whole lex run's, one zero, Paley(281).
  - On N, T1 and T2 fail (the binary panics).
- **`t3.sh TESTDIR`, negative tests on a certified case:**
  - the untouched certificate is CERTIFIED (lex over 35 symmetries);
  - keeping only 10 K8 clauses is REJECTED, because the rest is SATISFIABLE;
  - a lex line claiming 36 symmetries is REJECTED ("this check finds 35");
  - a family whose syms include a random permutation is REJECTED ("a symmetry splits a part").
  - Note: deleting one K8 clause is not a corruption. Every clause is a genuine K8 constraint, so the rest can still
    be UNSAT; the first T3 tried exactly that and was replaced.

**First calibration: fixed splits are unbalanced.** In T1 the four cases of c284_4_3_m71 took 207.7 s (81,183
clauses), 0.58 s, 0.01 s and 0.01 s. The case with both split parts blue carries the whole difficulty: it took about
as long as the whole family at this load. So A3's runs need adaptive splitting:
- split, run each case with a short cap, and re-split only the cases that time out;
- or choose the split parts by lookahead (`tools/CnC`).

Splitting on the largest parts alone buys little.
