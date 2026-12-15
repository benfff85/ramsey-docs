# Thirty-day plan, 2026-11-11 to 2026-12-10

> **Superseded 2026-11-29 by `2026-11-29-plan-v3.md`**, which runs to 2027-01-09. The progress log below records 11-11 to 11-21; later work is in `../results/repair/HISTORY-2026-11.md`.

Second version, same day. The first version made a graded-loss repair engine the main bet and a ladder from the
order-220 colouring its measurable line. A deeper pass through the literature and five quick measurements changed
both. This version replaces it.

Inputs: every document in `single-flip-check/docs/` and `ramsey-mw/docs/investigations/`; the full texts of
Cremer 2026, Kuznetsov 2015 (arXiv source, with his tables), Exoo–Tatarevic 2015, the AlphaEvolve paper, Wouters
et al. 2022 and Tatarevic's R(12,12) note; and probes run today, kept in `results/plan-probes-20261111/`.

## 1. What changed today

### 1.1 Measurements (2026-11-11)

**Seed softness: how many forbidden cliques does one edge flip create?** (`seed_softness.py`)

| colouring | n | target | new cliques per flip: min / median / max | edge classes that flip for free |
|---|---|---|---|---|
| Paley(281) | 281 | (8,8) | 784 / 784 / 784 | 0 of 2 |
| Mathon doubling of Paley(109) | 220 | (8,8) | 0 / 126 / 126 | 1 of 219 (the antipodal partner only) |
| Kuznetsov's circulant K342, Cremer's seed | 342 | (8,10) | 0 / 16 and 41 / 793 and 9,605 | 14 of 171 |
| Kuznetsov's circulant K328 | 328 | (8,9) | 0 / 120 and 6,801 / 16,609 and 106,322 | 7 of 164 |
| a K8-free circulant found today by count tabu | 170 | (8,8) | 0 / 6 and 36 / 72 and 385 | 10 of 85 |

- The seeds that Cremer repaired are **soft**: many edges flip for free and a typical flip costs tens.
- The two large (8,8) colourings are **rigid**: every flip of Paley(281) costs 784, and every flip of the 220
  colouring but one costs 126. This one number accounts for the September pilots (every released repair undid
  its core departure), the offline descent (kicks are simply undone) and campaign 17.
- So the first version's ladder from 220 starts from the wrong kind of object. It is dropped.

**How far do our two finders reach where the truth is known?** Plain circulants (translation and inversion only),
K8 in both colours. Kuznetsov counted K8-free circulants by order: 933 at 195, 5,177 at 196, 1,453 at 203, 5 at
204, 1 at 206, none at 207–219, 130 at 220 (the doubling group), then Paley at 281.

| order | known K8-free circulants | `perm_sat_multi` K = 4 | `orbit_count_tabu` |
|---|---|---|---|
| 150 | exist (below his table) | zero in 1.6 s | |
| 170 | exist | zero in 27 s | zero in 8–50 s, 3 of 3 restarts |
| 186 | expected, not tabulated | timeout at 90 s | |
| 196 | 5,177 | | no zero in 100 s; best 172–240 per vertex |
| 203 | 1,453 | timeout at 150 s | |
| 206 | 1 | timeout at 150 s | |

- **Both finders stop between 170 and 186, about 20–35 orders short of where K8-free circulants are known to
  exist.** A timeout in the screen is therefore a real blind spot, not a soft "probably empty": at order 203 the
  screen misses 1,453 known solutions.
- This is the first positive control of realistic difficulty the project has had. Paley(281) in a small family
  is a needle that the SAT screen finds in a few iterations and that local search never finds; it calibrates
  nothing. In a 70-part family it is a different matter: see the next item.

**Added 06:10Z: the screen misses Paley(281) itself at m = 70, and the sub-family pass recovers it.** The run's
first ZEROS line came from the M1's batch b0692. Both zeros are Paley(281) at order 281, found in 0.04 s in
sub-families of `c281_1_53_m70` (Z_281 with the order-4 multiplier 53). That parent contains Paley and had timed
out four times (10 s, 60 s, 300 s, and 300 s at K = 4) with no zero. Verified three ways; write-up in
`results/cayley-families/sym-sub/paley281-control-20261111/`.

| order-281 family that contains Paley | parts | screen |
|---|---|---|
| `c281_1_49_m28` (multiplier group of order 10) | 28 | zero in 1.2 s |
| `c281_1_53_m70` (order 4) | 70 | timeout at 300 s, four passes |
| plain circulants (order 2) | 140 | never run |

- The blind spot is not special to soft circulants near order 200. It is there at the target order, on a
  70-variable instance whose answer we know.
- The sub-family pass is validated: it finds a hidden zero when the zero has more symmetry than its parent.
  An island with a large automorphism group would be found the same way; one with a small group would not.

**Three smaller results.**
- **(8,9) colourings cut down to 282 vertices are useless as seeds.** K328 has 746,157 K8s through each vertex
  in its K9-free colour, 30.6M in all; any 282 of its vertices keep about 9M.
- **Plain circulants of order 282–300 were never screened exactly.** `c283.txt.gz` holds one family (m = 47). The
  m = 141 family, and every circulant class with 100 < m ≤ 150, is absent. Exoo and Tatarevic searched 282–286
  heuristically only.
- **Transitive groups that are not Cayley were never screened.** GAP's library lists the primitive groups of
  degree 282–300. Besides the affine ones (Cayley on Z_p or Z_17², covered) and the 2-transitive ones, there are
  primitive actions on 285 points (order 6,840, rank 18), 286 (3-subsets of 13), 297 (order 13,685,760, rank 3)
  and 300 (seven groups, ranks 3–18). All are small enough to enumerate in seconds.

### 1.2 Literature, and what each item changes

- **Cremer 2026, full text.** The graded loss (largest mono clique through each edge, summed) was 8–9 times
  slower as the main objective and was used mostly to break ties. The work was done by a conflict-list repair:
  pick a conflict, sample edges in it, flip the best under Metropolis acceptance with a short tabu (5–19), plus
  risk chains, breakout weights with ejection chains, and patches. From 10,146 conflicts the K343 run went
  102 → 30 → 6 → 0 in about half a core-hour. His repository reports that agent runs on the other open cases with
  r, s ≤ 10 gave no further improvement; R(8,8) is in that range, though it is not named.
- **Kuznetsov 2015, tables.** "Regular" cyclic (8,8) colourings thin out at 206. The 220 group and Paley(281) are
  isolated. He says isolated colourings can only be found by full enumeration of degenerate classes, which is
  what our Cayley screen does for 281–300.
- **Exoo–Tatarevic 2015.** Their workhorse is tabu on a weighted count with adaptive colour weights, on
  block-circulants first and single edges second. They also failed on R(7,8) "with a variety of methods".
- **Wouters et al. 2022.** Metropolis on the plain count from random starts reaches 40 vertices for (5,5), where
  the record is 42, and 33 for (4,6), where it is 35: about 95% of the record at small k.
- **AlphaEvolve 2026.** All off-diagonal. The dominant recipe is "extend the best colouring by one vertex, then
  targeted repair". Nothing transfers between cases.
- **Every diagonal record is algebraic except R(5,5)**, where search beat Paley(41) by one vertex in 1989.
  Paley(101) has stood for R(6,6) since 1966.
- **`cadical-sys`** (Rust) exposes CaDiCaL's external propagator. The 10-27 hard-tail note said lazy symmetry
  was out of reach because the `cadical` 0.1.16 crate does not; that obstacle is gone.

### 1.3 The picture

K8-free colourings come in two kinds. **Soft families** can be found and repaired by search; for circulants they
end near 206, and general colourings usually reach 1–3 vertices past the best circulant. **Rigid islands** are
algebraic accidents: the 220 doubling and Paley(281). A 282-vertex witness is 76 vertices past the soft frontier,
and theorem 1 says it is not in Paley's neighbourhood. So it is most likely **a third island**, and only exact
methods find islands. Search still matters for two things: measuring where the soft frontier really is, and
being ready if anything soft turns up near 282.

The plan follows from that: widen the exact hunt to the structured classes nobody has screened, fix the screen's
blind spot, turn nulls into theorems, and build the repair engine with known-answer tests.

## 2. Tracks

### Track 0: finish the running screen (days 1–5)

- Sym-sub run 1 ends about 11-13. Copy the M1's shares back with the md5 protocol, tally, document.
- The run has its positive control (11-11): it found Paley(281) inside a parent that four passes had timed out on.
- One bounded follow-up: timed-out sub-families of the partial parents at 300 s, 2 M4-days. Then the Cayley tail
  waits for Track 2.

### Track 1: a benchmark with known answers (days 1–7)

Ties to: the count-tabu calibration of 11-03 ("cannot find Paley at m = 28") and every null since. None had a
positive control.

- **1a. Recall table.** Both finders on plain circulants of order 150–206 at 60 s, 300 s and 3,600 s. Half a day.
  Fixes the numbers in 1.1 as a standing benchmark.
- **1b. `cyclic_ladder`.** A Rust port of Kuznetsov's connected search (flip, reflect, relabel, grow the order).
  Pass: K8-free circulants at 196, 203, 204 and 206, and the 220 group. Output: a library of soft (8,8) seeds at
  the frontier, and SAT-side benchmark instances with known solutions.
- the owner's call: ask Kuznetsov for his lists ("available upon request" in the paper). It would save the build.

### Track 2: fix the screen's blind spot (days 3–14)

Ties to: the hard-tail probes of 10-27 (eight levers null) and the 29,000 timeouts.

- **2a. `perm_sat_st`.** Clique sizes per colour. Needed for 3d and for controls with known Ramsey values.
- **2b. Phase hints.** Seed CaDiCaL's phases from count tabu's best union. Tabu gets close in seconds and CDCL
  stays near its saved phase; neither has been given the other's output. A day to build.
- **2c. Lazy symmetry** through `cadical-sys`'s external propagator: one stored clause per orbit, images
  propagated on demand, instead of up to 4,096 eager copies per clique.
- **Gate (day 14).** Benchmark: `c281_1_53_m70` (contains Paley, unsolved at 300 s; added 11-11), orders 186, 196
  and 203 (solutions known), 20 hard-tail timeouts, 10 near-limit completes. Pass = Paley found in
  `c281_1_53_m70` within 300 s, or a first solve at 196 or 203, or 5× on the completes. On a pass, rerun the tail
  and the plain circulants of 282–300 with the new solver. On a fail, the tail is declared beyond exact methods
  and gets no more compute.

### Track 3: island hunting in classes nobody has screened (days 1–20)

Ties to: the Cayley screen (regular groups only), the prescribed-automorphism screen (intransitive block
families), the field families. `structurally-new-base-investigation.md` says the four Cayley groups are "the only
vertex-transitive 282-candidates"; that assumes vertex-transitive means Cayley, which is not true in general.

- **3a. Primitive groups, degree 282–400.** Export generators from GAP, run `perm_orbits` (every union) or
  `perm_sat`. Degrees 282–300 are ten small families; a day including the extension to 400 at rank ≤ 30.
- **3b. Transitive actions with a non-trivial point stabiliser.** For n = 282–300 and each group of order n·s
  (s = 2…7, SmallGroups), the action on the cosets of each core-free subgroup of order s. Count the families
  first (day 2); cap at 3 M4-days. This also covers Cayley colourings invariant under a non-cyclic automorphism
  group at 27 ≤ m ≤ 100, which the Cayley lists skipped.
- **3c. Plain circulants of order 282–300.** With today's solver these time out (order 186 already does). Run
  only after Track 2's gate.
- **3d. A theorem about automorphisms.** Target: **a K8-free colouring of K282 has no automorphism of prime
  order p ≥ 149.**
  - Such an automorphism has one orbit O of size p and 282 − p fixed vertices. Each fixed vertex is joined to O
    in one colour, so the colouring on O is a circulant with no K7 in that colour.
  - More fixed vertices force more: 8 fixed vertices red to O contain a red edge (else a blue K8), so O has no
    red K6; 28 contain a red triangle, since R(3,8) = 28, so O has no red K5.
  - That leaves about 26 instances: (5,8)-circulants on Z_p for p ≤ 227, (6,8) for 229 ≤ p ≤ 263, (7,8) for
    p ∈ {269, 271, 277, 281}. The first two groups sit far above the cyclic thresholds (about 100 and 126) and
    should close fast. The four (7,8) cases are at 1.3–1.4 times their threshold (202) and may not; a theorem
    for 149 ≤ p ≤ 263 is still new.
  - It tells the island hunt where not to look, and it is a clean statement for the write-up.

### Track 4: the repair engine, with controls first (days 3–24)

Ties to: the retired SA, tabu and VDS (run at 790,000 conflicts with balanced-pair moves on the count; none had a
conflict list or a soft seed), the September core-departure and core-distance pilots (window MaxSAT; protected
departures bottomed at 25,904 and 26,434), `offline_descent`, and campaign 17.

- **4a. Build `repair`.** Cremer's algorithm 1 with the conflict list, colour pair (s, t), short tabu, Metropolis
  schedule, risk chains, breakout weights. The graded loss as a tie-break, as he used it, with a switch to make
  it primary. Brute-force and mutation tests as usual.
- **4b. Controls.** No R(8,8) run before these pass.

| control | pass |
|---|---|
| K342 + a copy of vertex 0, (8,10); seed verified K8-free in colour 1 today | 0 conflicts on K343 within 4 core-hours |
| Exoo's route for (5,5): Cyclic(43), delete a vertex, repair | a (5,5)-colouring of K42 |
| (5,5) and (4,6) from random starts | at least 40 and 33, the published Metropolis level |
| the order-170 circulant + 1 vertex, then on upward | each rung to 0 |

- **4c. The soft frontier at k = 8.** From the Track 1 seeds at 203–206, add a vertex and repair, repeatedly.
  Metric: the largest n with a K8-free colouring that is not a sub-colouring of Paley(281) or the doubling.
  Expectation: 207–212. Past 220 would be a surprise worth both machines. Record softness at each rung; it
  should predict the stall.
- **4d. At 282, bounded (3 M4-days in total).** The record with at least 19 protected departure edges; and
  Paley(281) minus k plus k vertices with every edge free, k = 2…20. Expectation: null, by rigidity. It runs
  because the engine will exist and the September pilots used a different method. Stop rule: nothing below
  24,927, and nothing below 26,000 at core distance ≥ 19, after 72 hours.
- **4e. Small-k proxy (hours).** How high does the engine get for (6,6) from random starts, against Paley(101)?
  That ratio is the best available guess for k = 8.

### Track 5: confidence and write-up (background)

- Second-solver pass over theorem 1's 1,182 cubes on the M1 (about 260 core-hours). Everything rests on it and
  it is uncertified.
- A note with theorems 1–7, the automorphism theorem if it closes, the screen's coverage, and the recall table.
  Sending it to Radziszowski, Exoo, Tatarevic or Kuznetsov is the owner's call.

## 3. Calendar

| days | dates | M4 | M1 | building |
|---|---|---|---|---|
| 1–3 | 11-11 to 11-13 | sym-sub run 1; 3a; recall table | sym-sub share 2 | `perm_sat_st`, `cyclic_ladder` |
| 4–7 | 11-14 to 11-17 | sym-sub follow-up (2 days); 3b | theorem 1 second pass | `repair` |
| 7 | 11-17 | **Gate A**: benchmark ready, 3a and 3b done | | |
| 8–14 | 11-18 to 11-24 | 3d instances; solver experiments on the benchmark; engine controls | second pass; first ladder rungs | phase hints, lazy symmetry |
| 14 | 11-24 | **Gate B**: solver pass or fail; engine controls pass or fail | | |
| 15–24 | 11-25 to 12-04 | solver passed: tail and circulants 282–300. Otherwise: frontier ladder and the bounded 282 runs | ladder | |
| 25–30 | 12-05 to 12-10 | finish, verify, write up | | |
| 30 | 12-10 | review against section 4; next plan | | |

The fleet stays paused all month. Nothing here uses it.

## 4. What to expect, honestly

| outcome | my estimate |
|---|---|
| primitive and coset families screened | 95% done; under 1% that one holds a zero |
| automorphism theorem, at least for 149 ≤ p ≤ 263 | 70% |
| solver gate passes (Paley at m = 70 in 300 s, a first solve at 196 or 203, or 5×) | 30% |
| engine passes its controls | 80% |
| soft frontier measured; it reaches 221 or more | 80%; 10% |
| a count below 24,927 at 282 | 5% |
| a K8-free colouring of K282 this month | under 1% |

The month is worth running at those odds because each line ends in something that stays true: a class closed, a
theorem, a measured frontier, or a solver that can be trusted on instances with known answers. The same tools are
what a longer hunt needs.

**What would change the plan at once:** any zero from Track 3 (verify with the three independent counters before
saying anything); a solver pass; the ladder going past 220; any state below 24,927.

## 5. Not in the plan

- More Paley + row work, or fleet stages on a Paley-core campaign.
- The ladder from the 220 colouring (rigid) and (8,9) or (8,10) colourings cut to 282 (30.6M K8s).
- Count-guided near-miss mining in symmetric families: the count has no funnel there, and exhaustive data to
  m = 20 shows nothing within three orders of magnitude.
- The graded loss as a main objective before the controls say it helps.
- Rung 2 of delete-and-extend by SAT at P281, and the glue search (both closed in earlier documents).

## 6. Decisions that are the owner's

1. ~~Retire campaign 17's ACTIVE stage and clear its Redis keys~~ **Done 2026-11-11** (stage 7047915 INACTIVE).
2. ~~Delete the 554 MB `*.interrupted-20261102` directories~~ **Done 2026-11-11.**
3. Email Kuznetsov for his (8,8) cyclic lists; send the note in Track 5.
4. ~~Vast.ai burst compute~~ **Decided 2026-11-11: no Vast.ai spend.** All compute stays on the M4 and the M1.

## 7. Progress log

### Day 1, 2026-11-11 (to 19:25Z)

| track | item | state | result |
|---|---|---|---|
| 0 | sym-sub run 1 | running on the M4 with `perm_sat_up` since 16:40Z, about 20 batches an hour; the M1 is out | 14,083 parents covered, 7,016 partial, 7,903 pending; the only zeros are Paley(281) at order 281 |
| 3a | primitive groups, degree 282–400 | **done** | 448 families, 445 certified, 0 zeros; the 3 timeouts are known Cayley timeouts |
| 3a | imprimitive actions of almost simple groups (added) | **done** (213 groups) | 382 families, 379 certified, 0 zeros |
| 3b | coset actions, stabiliser order 2–7, degree 282–300 except 288 | at most 60 parts done; 61–100 parts running | 1,962 families, 1,920 certified, 0 zeros, 42 timeouts |
| 2c | `perm-sat-up/` | **built and benchmarked** | about 10× on families that complete; 0 of 8 timeouts converted |
| 2a | per-colour clique sizes | **done** inside `perm-sat-up` (k = s,t) with `scripts/check_perm_cert_st.py` | tests against R(3,4) = 9 and R(3,5) = 14 |
| 3d | automorphism theorem | **done for p = 97 and 149 ≤ p ≤ 241, with no computation**; 251–281 open | `results/automorphism-theorem/README.md` |

**What the day changed.**
- **The solver gate (Gate B) is half met, early.** The 5× test on near-limit completes passes (2–32×, geometric
  mean 10). The tests that matter more do not: the 300 s timeouts stay timeouts, and Paley is not found in
  `c281_1_53_m70`. On the order-281 ladder the clauses needed grow by about 1.3 per part (88, 472, 1,648 and
  11,378 at 10, 14, 20 and 28 parts), which puts 70 parts at 10^8–10^9 clauses. So the tail is out of reach of
  any constant factor, and "rerun the tail with the new solver" is not supported by the sample.
- **What the new solver is good for:** everything that completes. The remaining Track 3 screens run through it,
  and so does the sub-family run: on batch b0370 it used 2.8 times less time and completed 46 of 65 timeouts.
- **Track 3b's limit is the part count.** At degree 282 every coset family has at least 71 parts. The classes this
  track can close are the ones with a large group; the primitive and almost simple passes are those.
- **Track 3d came out differently, and better.** The fixed vertices of an automorphism force more than the plan
  used, and the published upper bounds (R(4,8) ≤ 79, R(5,5) ≤ 46, R(5,6) ≤ 85, R(5,7) ≤ 133, R(5,8) ≤ 193,
  R(6,6) ≤ 160) then leave nothing to compute: **a K8-free colouring of K282 has no automorphism of prime order
  97 or 149–241, and no module of 28 to 247 vertices.** The seven primes 251–281 reduce to (6,7), (6,8), (7,7)
  and (7,8) circulants with 125–140 parts, which time out; the plan's "should close fast" was wrong about those.
- **The M1 is out for now.** A macOS update it is staging holds its disk. Its 12 unstarted batches went to the M4.
- **A lost half day.** The first hand-over script refused on a race, and the M4's 14 cores sat idle from 12:06Z
  to 16:40Z.

**Not started:** 1a's recall table beyond the order-281 ladder, 1b, 2b, Track 4, Track 5.

### Day 2, 2026-11-12 (to 09:30Z)

- **Track 0, sub-family run 1: complete.** 29,003 parents: 21,148 covered, 7,848 partial, 6 skipped, and the one
  order-281 control zero (Paley). 1,717,584 sub-families, 1,701,659 certified, 15,925 timeouts. No zero at order
  282 or above.
- **Second pass over 14,264 old-solver timeouts at 120 s:** the M1 has batches 0–27 (19 done, 87%
  converting, 0 zeros); the M4 took 28–57 at 09:25Z with 14 jobs.
- **Track 3b, 61–100 parts:** the M4's reboot (macOS update, about 22:33Z on 11-11) cut the run at 893 records.
  It resumed on the 1,762 families left, 2 jobs, and is still running; nearly all of these time out.
- **Both machines restarted for macOS 27.2.1.** OrbStack and Tailscale do not start by themselves on the M4.
- **Not started:** Tracks 1, 2b, 4, 5.

### Day 2, continued (09:30Z to 11:30Z)

- **Track 3b, 61–100 parts: complete.** 2,342 families: 921 CERTIFIED, 1,421 timeouts at 60 s, 0 zeros. With the
  at-most-60 pass: 2,841 of 4,304 certified. `results/coset-families/README.md`.
- **Track 1a, recall benchmark: set up, queued.** `results/recall-circulants/`: plain circulants at orders 150, 160,
  170, 180, 186, 190, 196, 203 and 206; `perm_sat_up`, `perm_sat_multi` K = 4 and `orbit_count_tabu` (3 seeds), 3,600 s
  each, stop at the first zero. It starts when the M4's share of the second pass ends.
- **Track 1b, ladder search: built and passing its first target.** `cyclic-ladder/` ports the flip, relabel and
  reflect search of Kuznetsov's paper. 11 tests, including the true maxima for K4 (17) and K5 (41) by enumeration;
  nine planted bugs each fail at least one test. Run 1 (4 low-priority threads, 1,800 s, from order 40, machine
  loaded): **order 196 reached, 1,127 K8-free circulants there** (the paper has 5,177), 17 at 195, 21,820 at 193.
  All 25,030 written colourings (orders 170–196) pass `cyclic-ladder/check.py`, which shares no code with the
  search. Not yet reached: 203, 204, 206. Run 2 (seed 2, 4 threads, 4 h) started 11:13Z.

### Day 2, continued (11:30Z to 15:30Z)

- **Second pass over the old timeouts:** the M1 finished batches 0–27 and its files are copied back (84 files, md5
  match). 51 of 58 batches are in: 12,514 families, 10,895 CERTIFIED (87%), 1,619 timeouts, 0 zeros. The M4 is on
  batch 34 of its descending 57–28.
- **Track 1b: the ladder stalls at 196 with default settings.** A second seed stopped at 193; a restart from run 1's
  195–196 colourings found nothing new. The paper lists colourings at 197, 198, 200, 201 and 202, so the chain is
  there and the run holds too little of orders 188–196 to find it (1,127 of 5,177 at 196). Run 4 uses a fixed
  floor of 188 with all downward moves, 6 threads, 6 h. `cyclic-ladder/README.md`.

### Day 2, continued (15:30Z to 17:45Z)

- **Second pass over the old timeouts: complete.** 14,264 families: 12,244 CERTIFIED, 2,020 timeouts, 0 zeros.
  3,681 sub-family timeouts remain in all.
- **Track 1a:** the recall benchmark started at 17:25Z on the M4 (14 jobs).
- **Track 1b:** run 4 (fixed floor 188) reached **order 197** (43 colourings; the paper has 48) and 5,040 at 196
  (paper 5,177); all 5,655 at 195–197 pass `check.py`. It then sank into order 193 (158,780 colourings and growing)
  without reaching 198, and was stopped at 15,000 parents. Run 6 searches three flips deep from the 5,655, floor
  195, 6 threads, 8 h; a probe put that at about 40 core-seconds per parent. The M1 runs a fresh climb with wider
  settings (seed 3, 8 h).

### Day 2, continued (17:45Z to 19:45Z)

- **Track 1a, partial:** all three finders find a K8-free circulant at 150, 160 and 170 (0.06–48 s) and none at 180,
  186 or 190 in 3,600 s. Orders 196, 203 and 206 still running.
- **Track 1b: stuck at 197.** Depth 3 from the 572 at 195 (M1) and from the 43 at 197 (M4) found nothing. A new
  tail-search move (keep the low classes, search the top ones; exact against enumeration in its tests) also found
  nothing from 197 at widths 16, 40 and 70 with small node budgets. A fresh M1 climb with wider settings ended at 193.
- **Track 2b started:** `perm_sat_up` takes a hint (`PERM_UP_HINT`, optional fixed prefix; 11 tests). Probe 1 (M4)
  fixes the low classes of the 43 order-197 colourings at orders 198–206; probe 2 (M1) gives them as phases only at
  198, 200 and 203. `results/ladder-hints/README.md`.

### Day 2, continued (19:45Z to 20:50Z)

- **Track 1a, recall table: done** (`results/recall-circulants/check-zeros.out`; every zero recounted by
  `check-zeros.py`). Plain circulant family, one zero wanted, 3,600 s limit, seconds to the first zero:

  | order | parts | `perm_sat_up` | `perm_sat_multi` K = 4 | tabu (3 seeds) |
  |---|---|---|---|---|
  | 150 | 75 | 0.1 | 1.7 | 0.1–0.3 |
  | 160 | 80 | 0.06 | 2.1 | 0.4–1.0 |
  | 170 | 85 | 0.26 | 24 | 11–48 |
  | 180, 186, 190, 196, 203, 206 | 90–103 | none | none | none (best 135 at 180, 3,136 at 196, 6,293 at 203) |

  So the 60 s, 300 s and 3,600 s columns are the same: every finder stops between 170 and 180. Zeros are known at
  196, 203 and 206 (Kuznetsov) and, from the next entry, at 180.
- **Track 1a, with a multiplier group prescribed: zeros at 180 and 202 in under 3 s.**
  `results/recall-circulants/mult/`: circulants on Z_n invariant under a subgroup H of the units (−1 and up to two
  more generators), 6–70 parts, orders 180, 186, 190, 198–206: 102 families, `perm_sat_up` at 120 s. 82 complete
  with no zero, 15 time out, **5 hold zeros: four at order 180 (|H| = 4 or 8, 37–68 parts) and one at 202
  (|H| = 10, 21 parts, 0.03 s)**; all recounted by `check-zeros.py`. The paper has 3 colourings at 202. Nothing at
  203, 204 or 206 except time-outs at |H| = 4. This is the screen's own method (a prescribed symmetry) finding a
  zero 30 orders above where the plain finders stop. Second pass running: orders 171–230 (435 families, 120 s) and
  the 15 time-outs at 1,800 s.
- **Track 2b, probe 1: nothing.** All 1,161 jobs: with the top 30 or top 50 classes free every instance is refuted
  (774), with the top 70 free every one times out at 60 s (387). So no K8-free circulant of order 198–206 keeps the
  lowest 49 classes of any of the 43 order-197 colourings. Probe 2 (M1, phases only): 45 of 129 done, all time-outs.
- None of the 5,655 ladder colourings of order 195–197 has a multiplier symmetry or anti-symmetry.
- **Ladder run 6** (depth 3 from order 195–197): 2,000 of 5,655 parents after 8,151 s, nothing new.

### Day 2, continued (20:50Z to 21:45Z)

- **Multiplier families, pass 2 and long reruns: done.** Orders 171–230 (435 families, 120 s): 52 with zeros (corrected 2026-12-14 after checking the zero lists), at
  171–178, 181–183, 185, 193, 194, **217 and 218**; the 15 time-outs of pass 1 at 1,800 s: zeros at 180 and 190.
  All 53 distinct colourings recounted by `cyclic-ladder/check.py`. Some families with a zero have only 6 parts.
  Still nothing at 195–201 or 203–216. Pass 3 (orders 231–281, 571 families) started 21:40Z.
- A ladder from the order-202 colouring finds nothing within three flips (runs 8 and 9).

- **Multiplier families, pass 3 (orders 231–281, 571 families, 120 s): zeros only at 241, 257 and 281**, one
  colouring each, the Paley colouring in all three cases (recounted); 514 complete with no zero, 42 time-outs. So with a multiplier group
  of 6–70 parts the zeros run densely to 194, appear again at 202, 217 and 218, and above that only at three primes
  congruent to 1 mod 4. The 84 time-outs of passes 2 and 3 are running again at 1,800 s.

### Day 2 into Day 3 (21:55Z to 01:10Z)

- **Multiplier families, the 84 time-outs at 1,800 s: done.** 25 complete with no zero, 55 still time out, 4 hold
  zeros (orders 182, 184 twice, 194; recounted). One took 1,629 s with 58 parts: a time-out at 120 s or 300 s on a
  family of 50–70 parts says little. Order 184 is new to the list; nothing new above 218.
- **Ladder run 6: finished** (queue empty after 5,656 parents, 6 threads, about 5.5 h): one more colouring at 197
  (44 now), nothing at 198. Depth 3 does not cross 197.
- **Probe 2 (M1): finished**, 129 jobs at 600 s with the order-197 colourings as phases only: all time out.

- **Sub-family timeouts, third pass started 01:06Z:** the 2,020 that timed out at 60 s and 120 s, now at 900 s on
  both machines (`results/cayley-families/sym-sub/timeouts-rerun3/`).

### Day 3 and Day 4 (11-13 to 11-14 17:31Z)

- **Sub-family timeouts, third pass (900 s): done.** 1,281 of 2,020 complete and CERTIFIED, 739 time out, 0 zeros.
- **Fourth pass (the 1,661 never retried, 900 s): done.** 1,267 complete and CERTIFIED, 394 time out, 0 zeros.
- So of run 1's 15,925 sub-family timeouts, 14,792 are now certified and **1,133 remain**. The M1's results for both
  passes are copied back with matching md5s.
- **Fifth pass started 17:31Z on 11-14:** those 1,133 at 3,600 s on both machines
  (`results/cayley-families/sym-sub/timeouts-rerun5/`).

### Day 5 (11-15)

- **Cube pilot** (`results/cube-pilot/README.md`): splitting a family on its 6 largest parts into 64 cases
  settled all five fifth-pass timeouts tried (3,600 s unsplit), in 1,300–7,700 core-s each, 0 zeros. On two
  families that complete unsplit it saved work once and cost more once.
- **Certificates by cases:** `scripts/check_perm_cert_cube.py` and `scripts/check_cubes.py`. Three of the five are
  CERTIFIED BY CASES; the other two are being checked. The check costs about as much as the solve.
- **Bulk run started 08:00Z** (`results/cube-bulk/README.md`): the other 75 timeouts of fifth-pass batches
  b0020–b0022, 2 jobs on the M4 beside the fifth pass.

### Day 6 and Day 7 (11-16 to 11-17)

- **Fifth pass:** M4 17 of 18 batches done (833 families: 452 CERTIFIED, 381 timeouts), M1 4 of 5 (200: 115 and 85).
  0 zeros. Last batches running on both.
- **Bulk by cases:** 35 families done, 33 CERTIFIED BY CASES, 2 open, 0 zeros. All 461 fifth-pass timeouts so far
  are queued (`results/cube-bulk/list2.txt`), to run on 14 jobs once the M4's fifth pass ends.
- The M1 dropped off Tailscale at about 23:20Z on 11-17.
- **M4 fifth pass finished 00:24Z on 11-18:** 883 families, 475 CERTIFIED, 408 timeouts, 0 zeros. The split run
  went to 14 jobs; a second split (`results/cube-bulk/refine.sh`) started on one of the two open families.

### Day 8 and Day 9 (11-18 to 11-19 03:30Z)

- **Fifth pass, both machines: done.** 1,133 families, 603 CERTIFIED, 530 timeouts, 0 zeros.
- **Case splits of those 530:** 124 settled and certified by cases (M4 114, M1 5, pilot 5), 7 open, about 400 to
  go, 0 zeros. About 2.5 families an hour on the M4 and 0.3 on the M1, so roughly six more days. One family
  (`c294_21_66_m97_s2_m81`) timed out in all 64 cases.
- `results/cube-bulk/refine-queue.sh` second-splits each open family in turn once the current refine ends.
- **Track 3b's 1,463 coset timeouts** (60 s, and 300 s for 42) are queued at 900 s
  (`results/coset-families/rerun900/`). `fill-lanes.sh` hands them each M4 lane the Cayley run frees.
- **Behind the calendar:** Track 4 (`repair`) and Track 5 have not started; Gate B is 11-24.

### Day 10 (11-20): from certifying to hunting

- The Cayley case-split run slowed to about 0.9 families an hour (141 with a verdict, 13 open), so finishing it
  would take weeks of both machines, to certify sub-families of an already well-screened class. **Its 281
  unstarted families (and 81 of the M1's) are held** (`results/cube-bulk/held-20261120.txt`, claims made, to be
  released later). Lanes finish their current family, then go to hunting. The second-split queue keeps its lane.
- **Splitting does not find hidden zeros.** On `c281_1_53_m70`, both cases that could hold Paley time out at
  300 s (`results/cube-hunt/README.md`). Extra symmetry does find it, in 0.04 s.
- **New hunts:**
  - the 9,405 symmetric sub-families of the coset timeouts (M4 and M1);
  - Cayley families of orders 301–400 with at most 40 parts (39,826 so far);
  - coset actions at degree 288, never exported (export running).

  The lane queue is `results/coset-families/fill-lanes3.sh`.
- **By 13:00Z, 0 zeros everywhere.** Cayley 301–400 with m ≤ 40: all 50,529 complete and CERTIFIED (no timeouts).
  Degree-288 parents with m ≤ 79: 2,290 done, 297 timeouts at 120 s. Coset timeouts' sub-families: 6,000 of the
  M4's 6,000 at 120 s with 16 timeouts; the M1's share 24 of 35 batches.
- **Degree-288 sub-families: 1,374,593** (`g288/symsub/`, 6,873 batches). A 15-family sample: all complete and
  CERTIFIED in 0.1–4 s, about 1.5 core-s each with overhead. So the whole set is about 36 M4-hours, cheaper per
  family than anything else queued. The M1 has the top 1,000 batches (m 74–97; `fill-m1b.sh`, 90 s).
- **`fill-lanes5.sh`** replaces fill-lanes4: the queue (`results/hunt-queue.txt`) gains a per-entry lane cap. The
  900 s reruns are capped at 2 lanes (their 53 unclaimed batches held until 2 of 4 lanes drain).
- **Gaps found and filled:**
  - coset families with more than 100 parts (202, never exported): their 987 sub-families reach transitive groups
    of order n·s·p > 2000, outside SmallGroups (`results/coset-families/big/`);
  - wave 3's 11,104 mixed Z_N timeouts never had a sub-family run (`results/perm-screen/wave3-symsub/`, building);
  - Cayley 301–400 with 41–60 parts (`results/cayley-301-400/export-m41-60.sh`, exporting).
- **15:40Z, both built and queued.**
  - Wave 3 sub-families: 177,580, mostly with 100–160 parts. An 8-family sample split cleanly: 5 complete in
    under 1 s, 3 timeouts at 120 s. So the first pass runs at 15 s (`w3sub`, at most 3 lanes); at 120 s it would
    cost about 140 M4-hours.
  - Cayley 301–400 with 41–60 parts: 180,668 families, no GAP errors. In an 8-family sample all were complete in
    under 0.3 s. Queued as `cay301b` (60 s, no cap).
  - Both sit ahead of the degree-288 sub-families in `results/hunt-queue.txt`.
  - Timing sample for degree 288 with s = 4 (157,877 groups of order 1,152): `g288/s4-sample/`.
- **Later on Day 10:** degree-288 copies removed by an Aut(G)-orbit test (`scripts/gap_coset_dedup.g`: 9,053 of the
  23,096 exported parents are copies, about 12 M4-hours saved), and 11,950 representatives with 101–200 parts found
  and sent to the sub-family builder (`results/coset-families/README.md`). Cayley 301–400 with 41–60 parts done
  (180,668, 197 timeouts, 0 zeros). The builder finished on Day 11 (~15:01Z): 816,067 sub-families with 25–139
  parts (174 parents skipped, group above 50,000), 4,081 batches; a 12-family sample all certified in seconds;
  queued as `g288big`.

### Day 11 (11-21): the repair engine, and its controls pass

- **Hunting (0 zeros everywhere):** Cayley 301–400 with 61–80 parts exported (364,011 families, `run3/`, sample 12 of 12
  complete) and queued as `cay301c`. `fill-lanes6.sh` replaces fill-lanes5: the total number of lanes is read from
  `results/hunt-lanes.txt` (now 6), so cores can be lent to Track 4. The wave-3 sub-family lanes were retired after
  their batches (`results/coset-families/retire-lane.sh`) to make that room.
- **Track 4a: `src/bin/repair.rs` built** (`results/repair/README.md`): Cremer's Algorithm 1 with exact conflict lists,
  6 tests against brute force, 4 of 5 mutants caught. Global preparation, risk chains and the other moves are not built.
- **Track 4b: every control passes.**
  - Kuznetsov's K342 + a copy of vertex 0, (8,10): 10,146 conflicts (the paper's number) → **0 on K343 in about 2
    minutes**, two seeds of two. The pass mark was 4 core-hours.
  - Exoo's route: the best circulant on 43 vertices minus a vertex → **a (5,5)-colouring of K42 in 36 iterations.**
  - From random starts: (5,5) at 40, 41 and **42** (record level; 1 of 2 runs at 42), (4,6) at 33.
  - The paper's temperature schedule is tuned for (8,10); at (5,5) it is far too hot. Small k needs T ≈ 0.6–0.8.
- **Softness of the stored K8-free circulants of order ≥ 202:** the two at 202 have no mono K7 at all (every flip
  free); 217: 6–452 per flip; 218: like the 220 doubling; 241, 257 and Paley(281): one cost everywhere (539, 385, 784).
- **Track 4c: the soft frontier is about 232, not 207–212.** Vertex ladders from the (7,7)-good 202 colourings: copy
  a vertex (the cheapest of up to 12), repair, repeat. Every lineage climbed fast to about 225 and stalled at 230–232
  (six lineages: 230, 230, 231, 231, 232, 232; one later reached 233, and a 1-conflict K234 state was polished to 0).
  Polish then carried the ladders to K235 (twice, independently), K236 (three different colourings), K237 (four
  polishes ending at 2 and an exact descent 2 → 0 in 7 s) and **K238, the top** (2026-11-21 ~13:46Z; three counters;
  red degree up to 172, a pair with 139 common red neighbours, so not Paley). At 238, 99 tries ended 6–272 conflicts
  out and chained polishes left the deep states unchanged; what worked was **drift** (tens of thousands of random free
  flips that keep the conflict set, then repair: 6 → 4 → 2) and an exact descent 2 → 0 in 584 s. Independently, the
  2-state's conflicts all ran through two vertices: deleting one and solving its row exactly (`--extend-sat`) was SAT in
  104 s, which leaves a K8-free K237 after one more deletion. `repair --rebuild` (each conflict vertex's whole row
  solved exactly, other conflicts allowed to stay) then took the same 2-state to 0 in one step (875 s, vertex 64's
  row): a **second K238**, 165 edges from the first. The ladders now drift, descend and rebuild every near-miss.
  With that end-game the next rung came in 13 minutes: **K239** (~14:23Z; three counters; red degree up to 176, a pair
  with 141 common red neighbours), from the second K238: a 60 s try at 16, a drift polish to 1, descent to 0; a
  **second K239** (~17:12Z, other lineage, 1,385 edges from the first) by two drift polishes and a descent. Rung 240
  stopped all five ladders (80 tries, best 22 conflicts against 12 at 239, so the end-game, capped at 20, never ran);
  from ~19:25Z five `--endgame` ladders polish the five lowest 240 states with the cap at 40, and 42 minutes later
  one of them gave **K240** (~20:07Z; three counters; red degree 70–176): four drift polishes 22 → 18 → 17 → 14 → 3,
  exact descent 3 → 0 in 19 s. The gap to Paley(281) is now 41 vertices. A **second K240** (~22:26Z, three counters, red degree 76–179) came from the other K239 lineage (copy try at 11, drift polishes and sweeps to 2, descent to 0), 1,711 edges from the first; from then 11 ladders climb at 241 from the two K240s. **K241** (~22:31Z; three counters; red degree 74–185) followed from the first K240: a 900 s copy try at 29, four drift polishes and a sweep to 1, exact descent to 0. The gap to Paley(281) is now 40 vertices. **K242** (2026-11-22 ~04:25Z; three counters; red degree 69–179) came from a cap-60 ladder: a 1,800 s copy try at 28, nine drift polishes with sweeps and rebuilds, last polish to 0. A **second K241** (m1-L54, other lineage, 2,019 edges from the first) landed the same minute. The gap to Paley(281) is now 39 vertices. At ~21:05Z `repair` got 3.6–6.2× faster on real 241 states with bit-identical results (a per-edge memo of the
  created counts with exact invalidation, and capped counts where preparation and ejection only need the cheapest edge;
  `results/repair/README.md`, "Speed"). Every rung from 234 up was won by polish: a try ends one
  to seven conflicts out and a 600–1,200 s re-repair with ejection chains reaches 0 (K236: 98.5 s, seed 201, from a
  1-conflict state). Exact window repair finishes such states too: every vertex window of up to 96 vertices around
  that 1-conflict state is UNSAT, but a 128-vertex window found a second K236 (7 edges changed: one conflict edge
  and six edges of one row), and a sweep over windows of "the conflict's edges plus one whole row" found a third in
  0.5 s. The ladders now end every near-miss with an exact descent (one conflict at a time, one row per window). K229 checked by three counters (repair's recount,
  `clique_census`, plain Python), and it is not a sub-colouring of Paley(281) (degree 157 > 140, a pair with 111 common
  neighbours > 70) or of the 220 doubling.
  - Global preparation (`--prep-every`), ejection chains (`--eject-every`) and a row search for the new vertex
    (`--extend`, which turns a 1,008-conflict copy into a 67-conflict row) were added and tested. K233 came from an ordinary
    copy (start 26,148 conflicts) repaired in 12 s; K234 from polishing a 1-conflict state with preparation and
    ejection chains (0 in 42 s and 74 s, two seeds). The exact question (does K232 have a one-vertex extension with no conflict?) is a 3.1-million-clause
    SAT instance on 232 variables, undecided in 600 s.
  - The rigid seeds do not extend: after an hour each, 257 + one vertex 38,976 → 11,860, 218 + one 12,978 → 972.
  - At 282 (4d): one hour from the record found nothing below 24,927.
  - Track 4e, (6,6) against Paley(101): the engine stops at 67 from random K60 and from the record-level (5,5)-good
    K42 alike (about two thirds). At (5,5) it reaches the record 42. The paper's temperature schedule is too hot for
    k = 5 and 6; T ≈ 0.8–1.2 constant works.
  - So the gap from the soft frontier (239) to Paley(281) is 42 vertices, not 76. The conclusion stands: 283 needs an
    island, found by exact methods. Two or three ladders keep running; the rest of the cores go back to the screen.

## Sources

- Cremer, R(6,8) ≥ 135 and R(8,10) ≥ 345: https://arxiv.org/abs/2610.12122 ; witnesses:
  https://github.com/fritzcremer/ramsey-lower-bounds
- Kuznetsov, cyclic colourings: https://arxiv.org/abs/1505.07186 ; code: https://github.com/ekuznetsov139/ramsey
- Exoo–Tatarevic: https://arxiv.org/abs/1504.02403
- Nagda–Raghavan–Thakurta (AlphaEvolve): https://arxiv.org/abs/2603.09172
- Wouters, Giotis, Kang, Schuricht, Fritz: https://arxiv.org/abs/2112.11426
- Tatarevic, R(12,12): https://mtatar.wordpress.com/2017/02/14/r12/
- IPASIR-UP: https://doi.org/10.4230/LIPIcs.SAT.2023.8 ; `cadical-sys`: https://docs.rs/cadical-sys
- Epoch AI, the R(6,6) open problem: https://epoch.ai/frontiermath/open-problems/ramsey-66
- Leaps in Bounds, R(8,8): https://leapsinbounds.org/constants/ramsey-8-8/
