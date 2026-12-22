# perm_sat_up: clique checks on partial assignments (2026-11-11)

> **Reference** · 2026-11-11 to 2026-12-17 · [The solver and the machines](README.md) · [Home](../../README.md)
>
> **In short:** perm_sat_up puts clique checks inside the CaDiCaL search, about 10x faster than perm_sat_multi on completing families. Adds lex symmetry breaking and a 12-17 CPU cut of 24.5%.

A second solver for the prescribed-automorphism screen ([`docs/2026-10-26-prescribed-automorphism-screen.md`](../symmetry-screens/2026-10-26-prescribed-automorphisms.md)), plan
Track 2c ([`docs/2026-11-11-thirty-day-plan.md`](../../archive/plans/2026-11-11-plan-v2.md)). **About 10× faster than `perm_sat_multi` K = 4 on families that
complete. It does not convert the families that time out at 300 s.**

## CPU optimization, December 17, 2026 UTC

The candidate `bin/perm_sat_up-20261217A` updates only changed adjacency words, counts
remaining candidates once per recursion level and buffers certificates. It flushes on a
zero witness and before reporting the final status. After an interruption, reject any
incomplete certificate as before.

On an M4 Max, the candidate used 24.5% less CPU time over 32 solved cases than
`bin/perm_sat_up-20261207D`. The 16 recent cases from four active trees saved 20.0%.
All 32 certificates were byte-identical and independently verified with LRAT within
their fixed units. The comparison used one process at a time while other work continued.
The M4 switched all 18 search workers to this build by 03:04 UTC on December 17.
The M1 resumed its five wave 3 workers on the same binary at 09:43 UTC.
Historical certificate recovery retains its original binaries. The local benchmark report and recheck
commands are in `results/cpu-solver-20261217/REPORT.md` under the project root.

## What it does differently

`perm_sat` lets CaDiCaL complete a union of parts, finds a mono K8 in it and adds that clique's clause with all its
images under the family's symmetries. Here the clique check sits inside the search, through CaDiCaL 3's external
propagator (`cadical-sys` 0.8):

- After every propagation, each newly assigned part is checked for a mono K8 through its representative edge, among
  the parts assigned so far. One edge is enough, because a part is one edge orbit and the coloured graphs are
  invariant under the group.
- A clique found there gives a clause that is already false, so the solver backjumps at once.
- Because every mono clique is found when its last part is assigned, the images of a clause are never needed to
  stay correct. Not storing them is where most of the speed comes from: the clause database is 10–40 times smaller.
- A complete assignment is still checked in full, and only that check declares a zero.

Same arguments, family lines, JSON and certificate format as `perm_sat`, so `results/perm-screen/run-sat.sh` runs it
with `PERM_SAT_BIN=perm-sat-up/target/release/perm-sat-up`, and `scripts/check_perm_cert.py` certifies its results.
A "complete" therefore rests on the independent checker (LRAT), not on this code.

It is a separate crate with its own `target/`: building it cannot relink the screen's running binaries, and no
program links two CaDiCaL versions. Build with `cargo build --release` here. The benchmark below used the build
with md5 145bab73…. **Running screens use a pinned copy, `bin/perm_sat_up-20261111b` (md5 ece1a1e0…), never
`target/`**: a rebuild replaces the file under `target/`, and later chunks of a running screen would pick it up.

Options added after the benchmark (both off by default, and the diagonal behaviour is unchanged: same clause counts):
- `k` may be `s,t`: no red K_s and no blue K_t. Certificates of that kind go to `scripts/check_perm_cert_st.py`.
- `PERM_UP_ORDER=red|blue` decides the parts in index order. No help on the one instance tried, (5,8) on Z_149.
- `PERM_UP_HINT=file` (lines `u v c`) starts each hinted part in that colour; `PERM_UP_HINT_FIX=N` fixes the first N
  lines instead, and the status then reads `complete-within-hint`. Added 2026-11-12, build `bin/perm_sat_up-20261112h`
  (md5 0915ac7e…). Use: [`results/ladder-hints/README.md`](../ladder-k246/colourings-as-hints.md).
- **`PERM_UP_TIES=file`** (added 2026-11-30; build `bin/perm_sat_up-20261130t`, md5 d6620d5c…, built in
  `target-ties/`).
  - **Format:** lines `u v x y t`. Edge uv's part and edge xy's part get the same colour (t = 0) or opposite colours
    (t = 1). Each tie is two binary clauses, and both colours swapping leaves a tie unchanged.
  - **Status:** a tied run that completes reads `complete-within-ties`.
  - **Use:** doubled families D(G) = (G Ḡ; Ḡ G), where each layer part is tied opposite to its cross part
    ([`results/repair/gspace/dcirc/`](../doubled-families/doubled-circulants.md)).
  - **Certificates:** they do not record the ties, so `check_perm_cert.py` cannot verify a tied run.
- From the same build, `PERM_UP_HINT_FIX` is trimmed before parsing. macOS `wc -l` pads its count with spaces,
  which used to parse as 0 and fix nothing.

## Tests

`cargo test --release`: 12 tests (the 12th, 2026-11-30: ties give exactly the brute-force zeros of doubled circulants
on Z_n × Z_2, n = 5–13, for both opposite and equal ties).
- Zeros equal plain enumeration on small cyclic families in every mode (images, shrinking, forgetting, partial checks
  off), with symmetries, and with three vertex orbits.
- Paley(17) is the only K4-free symmetric circulant on 17 vertices.
- With the partial checks on, the only complete assignments the solver reaches are zeros.
- A direct test of the propagator: a mono clique among assigned parts gives the expected false clause, and
  backtracking removes the edges again.
- Off the diagonal: zeros equal enumeration for (3,4) on Z_8 and Z_9 and (3,5) on Z_13 and Z_14, which also checks
  R(3,4) = 9 and R(3,5) = 14 on circulants, with and without symmetry images; a fixed decision order changes nothing.
- Hints: with the first F classes fixed as in a zero (or its complement), the zeros are exactly those that agree
  there, for every F; phase hints alone leave the zeros unchanged.
- Mutations (wrong colour in the part check, a literal dropped from each clause, edges left in after a backtrack,
  blue using red's clique size, the other colour's twin clause kept off the diagonal) each fail at least two tests.

## Benchmark (2026-11-11, M4 under the sym-sub run's load)

Twelve order-288 Cayley families drawn at random (seed 11) from t300c's completes, four per time band, and eight of
its timeouts. Baseline: `perm_sat_multi` with `PERM_SAT_MULTI=4`, the production setting.

**Settings on the four fast families (seconds):**

| family | baseline | shrink on, images | shrink off, images | shrink off, no images | + forgettable |
|---|---|---|---|---|---|
| c288_620_172_m98 | 18.5 | 7.5 | 6.5 | 3.4 | 3.4 |
| c288_108_464_m100 | 14.3 | 6.2 | 6.0 | 1.3 | 1.4 |
| c288_393_32_m99 | 39.3 | 2.3 | 4.6 | 1.2 | 2.0 |
| c288_668_69_m99 | 23.4 | 18.4 | 18.9 | 7.2 | 7.8 |

Shrink off and no images is the default now. Clauses: 9,138–23,113 against 95,064–462,882 for the baseline.

**Side by side, 300 s limit, "forgettable" variant:**

| band | family | baseline | perm_sat_up | ratio |
|---|---|---|---|---|
| mid | c288_533_162_m96 | 125.9 s | 13.6 s | 9.3 |
| mid | c288_488_145_m96 | 136.4 s | 4.7 s | 29.1 |
| mid | c288_519_469_m100 | 89.1 s | 2.8 s | 32.2 |
| mid | c288_613_175_m99 | 129.8 s | 6.6 s | 19.6 |
| slow | c288_522_112_m99 | 253.7 s | 22.3 s | 11.4 |
| slow | c288_618_414_m99 | 182.3 s | 24.8 s | 7.3 |
| slow | c288_996_23_m100 | 263.1 s | 126.0 s | 2.1 |
| slow | c288_525_410_m96 | 149.4 s | 37.2 s | 4.0 |

Geometric mean 10.2. The default variant, run separately on the slow four, took 32.8, 26.6, 17.1 and 19.1 s, so the
two variants differ by trajectory more than by design.

**The eight timeouts: none completes in 300 s, with either variant.** They hold 0.1–1.4M clauses by then.

**The order-281 ladder (families of Z_281 that contain Paley, no symmetry section):**

| parts | 10 | 14 | 20 | 28 | 70 |
|---|---|---|---|---|---|
| clauses `perm_sat` needs | 88 | 472 | 1,648 | 11,378 | over 656,530 (timeout at 1,800 s) |
| `perm_sat_up`, shrink off | | | | complete in 1.0–1.3 s | timeout at 300 s |

The clause count grows by about 1.27–1.31 per part. Extended to 70 parts that is 10^8–10^9 clauses, so no constant
factor reaches `c281_1_53_m70`. The solver's gain is a constant factor: about 10× in time, which by the tail's
survival law (survivors ∝ t^−0.5) should move the time-out boundary, not remove it.

**Profile on a timeout (5 s sample):** 74% CaDiCaL `propagate`, 12% the propagator's assignment and backtrack
bookkeeping, 5% the clique search.

**Certificates.** The four fast families' certificates (9,138–23,113 clauses) are CERTIFIED by
`check_perm_cert.py` in 0.4–4.9 s each.

## A whole sub-family batch

Batch b0370 of the sub-family run (669 families, 60 s): 2,481 core-seconds and 19 timeouts, against 6,879 and 65
for `perm_sat_multi` K = 4. On the 604 complete under both: 710 s against 2,979 s. All 650 completes CERTIFIED. The
sub-family run moved to this solver on 2026-11-11.

## Off-diagonal probes

(5,8) on Z_149 (74 parts) times out at 3,600 s with 503,350 clauses; (6,7) on Z_251 at 120 s; (7,8) on Z_277 and
Z_281 at 60 s. See [`results/automorphism-theorem/README.md`](../symmetry-screens/automorphism-theorem.md) for why those instances matter.

## Lex-leader symmetry breaking (`PERM_UP_LEX=1`, 2026-12-06)

**What it adds.** The family line's third section (`| syms`) lists vertex permutations that map the family's parts
to parts. Before 12-06 that group was used only for clause images (`PERM_UP_IMAGES`, off by default), so no run
broke it. `PERM_UP_LEX=1` adds lex-leader clauses for every element of the group, and on the diagonal for every
element composed with the colour swap. Each orbit of colourings then keeps exactly its least member:
- **The order:** parts in index order, red before blue. This is consistent with part 0 being fixed red.
- **The encoding:** one "equal so far" variable per position. Those variables are only ever forced true, so the
  encoding is exact: about 3m clauses per element.
- **Guards:**
  - every symmetry must map the ties onto the ties (asserted);
  - fixed hints are refused, since a hint need not be symmetric.
- **Labels:** a complete run still decides whether the family is empty; its zeros are one per orbit.
  - From `-20261206M` on, the status stays `complete` (or `complete-within-ties`) and the JSON carries
    `"lex": true`, so `results/perm-screen/run-sat.sh` counts lex runs unchanged.
  - The first build, `-20261206L`, labelled them `complete-within-lex` or `complete-within-ties+lex`.
- **Certificates:** each gets a `lex <elements> <clauses>` line.
  - `scripts/check_perm_cert.py` rebuilds the clauses itself (`scripts/lexleader.py`) and certifies.
  - Its verdict still starts `CERTIFIED: NAME,` and ends with the scope, e.g. "(within ties; lex over 100
    symmetries)".

**Binaries** (both built in `target-lex/`, so no running binary was touched):
- `bin/perm_sat_up-20261206L`, md5 85a70ae1…;
- `bin/perm_sat_up-20261206M`, md5 31d1256e…, the one to use.

**Test:** `lex_leader_keeps_exactly_one_zero_per_symmetry_orbit`.
- **What it checks:** on 5 circulant cases (diagonal and (3,4), (3,5)) and 4 doubled ones (with ties, with and
  without ∞ and its copy swap), the run's zeros equal the least member of each orbit of the brute-force zeros.
- **Coverage:** the symmetries really remove zeros, for example 8 → 2 on Z13 + ∞ at k = 5.
- **Mutations caught:**
  - dropping the colour swap gives 2 zeros where 1 is right;
  - reversing the order gives 0 zeros where 2 are right;
  - dropping the both-blue equality gives 3 where 2 are right.
- **Suite:** all 13 tests pass.

**Production check:** Z101 + ∞ at k = 7 (`results/repair/gspace/dcirc/lex/`, 100 symmetries):
- complete in **7.1 s against 187 s without lex**;
- 2 zeros, both S = QR(101), as predicted: the 8 earlier zeros differ only in irrelevant anti-twin bits, and they
  fall into 2 orbits.

## Not done

- Theory propagation (forcing the last part of a clique whose other parts share a colour). It costs about one clique
  search per unassigned part per propagation round, 100 times the present check.
- Several cliques per check (the K = 4 idea).
- A cheap shrink that drops the most recently assigned parts only.
