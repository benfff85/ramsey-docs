# Isomorphism classes of the 282–286 families (2026-12-07)

> **Reference** · 2026-12-07 · [Wave 3: the main search at 282–286](README.md) · [Home](../../README.md)
>
> **In short:** Isomorphism classes of 56 families at 282–286: 22 classes, only 14 new from long282. Relabelling changes solve time up to 3.2×; add2.py screens new families.

**What.** Two families are isomorphic when a vertex bijection maps every part of one onto a part of the other. Then
they have the same zeros up to relabelling, and one run settles both. `add.py` compared edge partitions only after
relabelling along an n-cycle generator, so it missed most isomorphic copies.

**The tools** (`single-flip-check/scripts/`):
- `fam_iso.py inv FAM...` prints a label-free invariant: parts coloured by size, refined by triangle statistics until
  stable. Families with different invariants are not isomorphic.
- `fam_iso.py iso A B` decides one pair.
  - **ISOMORPHIC** comes with an explicit vertex map, checked on all n(n−1)/2 edges.
  - **NOT ISOMORPHIC** means the invariants differ, the refinement with vertex 0 fixed differs (valid for a
    transitive B), or the search found no map.
  - **UNDECIDED** means the search hit its budget. Callers keep such families apart.
  - The search uses vertex colours from refinement, then a short individualisation–refinement search.
  - It is bounded (50,000 steps, then 30 refinements). Refuting a highly symmetric non-isomorphic pair without
    automorphism pruning ran over 10 min on one 288-vertex pair.
- `test_fam_iso.py`:
  - a randomly relabelled copy must come out ISOMORPHIC with the same invariant;
  - the true map must pass the edge check, and the map with one transposition must fail it;
  - families with different n must come out NOT ISOMORPHIC.
- `fam_classes.py MAPDIR FAM...` groups families. Each family is compared with every class representative that has
  its invariant. The representative is the first family in command-line order, so list families with results first.
- `dedupe_batches.py` does the same for whole lex-rerun batch files (see [`../../dedupe-288/`](../symmetry-screens/dedupe-288.md)).

**Soundness of using a class result.** Say φ maps the parts of A onto the parts of B, and a colouring of B's parts
has no mono K8. Then the colouring of A that gives each part the colour of its image has no mono K8 either, because φ
maps cliques to cliques. So if A is CERTIFIED to have no zero, so is B, given the map. The maps are in this
directory (`REP__NAME.map`, the last field is φ as a list of images).

**The 12-07 classification (`classes-20261207.txt`).**
- The 56 families are the 8 circulant families at 282–286 from lex4 and pass 5, plus the 48 long282 families.
- They fall into **22 classes**. Only **14 of the 48 long282 families are new classes**:
  - 18 are isomorphic to a circulant family (pass 4/5);
  - 16 are isomorphic to another long282 family.
- The big classes:
  - **c282_1_135_m71 (6 members):** c282_3_96, g282_s6_17_1, g282_s6_17_2, g282_s6_19_1 and g282_s6_21_1. All six were
    run and CERTIFIED, in 1,700–3,244 s.
  - **z282_h4_p95 (5):** c282_1_2_m95, c282_2_5_m95, g282_s2_7_1_m95 and g282_s2_8_1_m95. It was open at 2 h three
    times (pass 5, and the M1 twice).
  - **z286_h4_p83 (5):** c286_1_3_m83, c286_2_41_m83, g286_s2_8_1_m83 and g286_s2_9_1_m83. It was open at 2 h three
    times.
  - **z285_h4_p86 (4):** g285_s2_6_1, g285_s2_9_1 and g285_s4_28_1. It was open at 2 h on every run.
  - **z285_h8_4 (4):** g285_s4_24_1, g285_s4_25_1 and g285_s4_27_1, all CERTIFIED.
  - **c284_4_3_m71 (3):** g284_s3_6_1 and g284_s6_31_1, all CERTIFIED.
  - **g282_s6_18_1_m94 (3):** g282_s6_18_2 and g282_s6_23_1.
- **Not isomorphic despite equal invariants** (the search was exhaustive):
  - g285_s4_16_1_m59 vs z285_h8_4. So the 59-part family that stayed open at 2 h is not the one that closes in
    200–600 s.
  - c285_1_3_m79 vs z285_h4_0; c285_1_20_m86 vs z285_h4_p86; c285_1_22_m95 vs z285_h4_p95.

**What the copies show about the solver.** Isomorphic copies are the same problem under different labellings, and
the labelling alone changes the solve time:
- the z285_h8_4 class took 193, 206, 206 and 626 s (3.2×);
- the c282_1_135 class took 1,700–3,244 s (1.9×);
- g282_s4_31/33 took 504 and 808 s;
- the c284_4_3 class took 138–167 s.

So a single run per family per setting cannot resolve a solver change smaller than about 2×. Track S must average
over relabelled copies.

**Actions taken (12-07 03:08–03:12Z).**
- The 8 h tier stopped c286_1_3_m83 and c286_2_41_m83 at 7.5 min. Both are copies of z286_h4_p83, which runs there.
  It also skips g285_s2_6_1_m86, a copy of z285_h4_p86.
- run3's not-yet-started copies have `"status": "duplicate"` placeholders in `../out/`, which `job3.sh` skips:
  g286_s2_8_1, g286_s2_9_1, g286_s3_3_1 (whose class is CERTIFIED), g285_s2_10_1, g285_s2_5_1 and g285_s2_1_1.
- On the M1, the three running copies were stopped at 1 h 33 min: g282_s2_7_1_m95, g282_s2_8_1_m95 and
  g285_s2_3_1_m95. Six queued copies got placeholders. The M1 now runs only the three remaining representatives
  (c282_1_5_m94, g282_s2_6_1_m94 and g282_s6_18_1_m94).
- New 282–286 timeouts go through `../add2.py`, which adds a family only if it is isomorphic to no known one.
