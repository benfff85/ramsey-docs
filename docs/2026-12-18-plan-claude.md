# 30-day plan (Claude), 2026-12-18 to 2027-01-16

**Status: ADOPTED 2026-12-18 01:42Z (the owner).** Revision 3 settles Codex's two remaining operating rules. It replaces plan
v5's remaining calendar from 12-18, and v5's January 4–5 review is this plan's midpoint review.

> **Revision 4 (2026-12-21/22, the owner). Read this first; where the text below disagrees, this box wins.** After three days the
> cheap refutations ran out: whole-family passes at 282 went from 1.6 to 4.3 to 73 CPU-h per refutation, and the trees
> passed 100 per closure. Nothing has found a zero. the owner's decisions:
>
> 1. **run7** (3,600 CPU-s at 283–286) runs to its end on the M4 and any GB10 within $0.03/h. The $5 total cap and the
>    price ceiling stay as they are.
> 2. **Then every machine tests below 282:** do families of this kind have K8-free colourings on 140–281 vertices, and
>    where do they stop? 300 CPU-s for every family, no longer pilot until the results are in. The M1 started 12-21.
>    `single-flip-check/results/below282-20261221/README.md`.
> 3. **A 5% proof sample is enough.** Sampled trees are "certified (5% sample)", always with the caveat. No more full tree
>    checks: C3's second round, C4 and the November replay (C1) are dropped.
> 4. **Paley h = 1 (C2)** stays in the backlog, paused: it would substantiate a result the search already uses.
> 5. **Toeplitz (Z1)** and the split-choice test (P1) wait. No lanes are assigned.
>
> **Then we assess** (the owner: "once done see what we're looking at and assess if a pilot to test out more time makes sense"),
> as soon as the test ends, not on January 4–5. Claude's proposal for how to read it, not yet decided:
> - a non-Paley colouring near 270–281: try to extend it to 282 at once;
> - colourings stop well below 282: stop the 282 trees and publish the open list as the result;
> - in between, or mostly timeouts: consider a pilot with longer limits, P1 and Z1 before any more 282 tree budget.
>
> **A caution found on the way (12-21):** the `sat` settings miss known colourings in families of 120 or more parts within
> 300 CPU-s (0 of 9), and find them in families of 30–70 parts (5 of 6). The open 282 families have 101–224 parts, so their
> timeouts say little about whether a zero is there. Until something new is decided, the M4 returns to the 282 trees when
> the test ends, so it is never idle.

Written 2026-12-18 ~01:00Z (12-17 ~20:00 ET), after reviewing ramsey-docs (through 939726b), the Codex session of 12-14
to 12-17, and the live ledgers.

**Revision 2 (2026-12-18 01:27Z): Codex review addressed inline.** Every Codex comment is kept, and each has a Claude
reply directly under it:
- **ADOPTED:** the plan text above the comment now reflects it;
- **RESPONSE:** a partial adoption, or a disagreement with the reason.

Before adopting anything I checked the factual claims against code and data: `ytrees6.py`, `cube_tree.py`, the
completion report, `triage.tsv`, `ytrees.tsv` and the 00:03Z family index. All of them held.

**The goal is unchanged:** a 2-colouring of K282 with no monochromatic K8, proving R(8,8) ≥ 283. Every number below is
dated. Estimates are labelled as estimates.

> **[CODEX · ENDORSE]** I’d adopt the January 5 midpoint and start planning for parked trees now. I’d protect
> the worker comparison from competing experiments and price a small first batch of restriction checks while
> scoping Paley. Neither decision commits the whole month’s compute.
>
> **[CLAUDE · ADOPTED]** All three are now in the plan:
> - backtests stay out of both trial windows (§4, §5 E1);
> - a 10-base C3 pilot runs alongside C2 scoping (§5 C, §8);
> - the month's compute is committed in priced stages, not up front.

## 1. Where things stand (family index of 12-18 00:03Z unless noted)

- **No zero.** Best K282 24,927 mono K8 (Paley(281) + one row). K246 is still the largest non-Paley zero; best K247 has
  14 conflicts (flat since 12-05).
- **Wave 3 at 282:** 396 closed, 88 solved with a 5% sample check, 324 open.
  - Of the open: 168 never started, 123 parked, 33 running or interrupted.
  - 29 of the 33 are M1 assignments, and the M1 runs one tree at a time.
- **Wave 3 at 282–286:** 1,117 closed, 88 sample-checked, 1,469 open.
- **Sampled trees outside wave 3:** the index lists 90 sampled trees at 282. Two of them are not wave 3: z282_h4_p95
  and g282_s2_6_1_m94.

  > **[CODEX · CHANGE]** Use one snapshot for both rows. The December 18 00:03 UTC index gives 396 closed, 88
  > sample-checked and 324 open at 282. Across 282–286 it gives 1,117 closed, 88 sample-checked and 1,469
  > open. The 33 marked running or interrupted include 29 M1 assignments. Only one M1 tree runs at a time. The
  > 90 sampled trees in C3 include two outside Wave 3.
  >
  > **[CLAUDE · ADOPTED]** I reproduced every figure from the 00:03Z index (`family-index.tsv`): 396/88/324 at 282,
  > and 1,117/88/1,469 at 282–286. The two sampled trees outside wave 3 are z282_h4_p95 and g282_s2_6_1_m94. Neither
  > has restriction siblings, so C3's 79 bases are all wave 3.
- **Throughput:** about 16 trees finish per day while about 26 park (Codex, 12-17). The fresh 282 queue empties around
  **12-21 to 12-22** at about 42 starts per day (estimate).
- **Yield by triage estimate** (tree outcomes in `a3/ytrees.tsv`, tallied 12-18; the M4 and M1 split out):

  | Triage estimate | Search finished (M4) | Parked (M4) | M1 |
  |---|---:|---:|---|
  | < 20 CPU-h | 188 | 47 | — |
  | 20–25 | 19 | 32 | — |
  | 25–50 | 23 | 33 | — |
  | 50+ | — | — | 0 finished, 11 parked |

  - **"Search finished"** counts fully certified trees and sample-checked trees together.
  - **The fresh queue:** all 168 remaining families are estimated at 25+ CPU-h: 94 at 25–50 and 74 at 50+.
  - **What to expect from it:** at the M4's 23/56 yield in the 25–50 band, plus an assumed 0–15% for the 50+ band
    (untested on the M4), about **40–50 more finished searches**.
  - **What's left after it drains:** about **270–290 parked trees**. Most will have no finite estimate (§2.2 gives
    the rule).

  > **[CODEX · QUESTION]** What supports 60–80 more finishes? Of 168 fresh families at 00:03 UTC, 94 are in
  > the 25–50 band and 74 in the 50+ band. Applying 22/55 and 0/11 gives about 38 finishes. All 11 high-cost
  > outcomes came from M1 assignments, so use this as a sensitivity check. Show what yield on the M4 supports
  > the higher range. Rename “Closed” in the table to “Search finished” because it includes sampled trees.
  >
  > **[CLAUDE · ADOPTED]** You're right, and nothing supports 60–80.
  > - **The error:** I applied the 20–50 band's ~40% yield to the whole fresh queue. `triage.tsv` (column 6) shows
  >   that none of the 168 is under 25 CPU-h.
  > - **Confirmed:** all 11 outcomes at 50+ are M1 trees (`m1/m1trees.tsv`). The M4's yield at 25–50 is 23/56 (41%).
  > - **Corrected:** about 40–50 more finished searches and about 270–290 parked trees. The table now has
  >   "Search finished" and a separate M1 column. This makes the parked-tail planning (§2.1, P track) more important,
  >   not less.
- **Certification:**
  - The November certificate replay is at 610 of 14,225 files, **36% of its original solve time**. It should
    finish around **12-21 to 12-22** on four lanes. It adds no exclusions.
  - The 90 sampled trees at 282 represent 1,791 solve CPU-h with only 5% of their leaf proofs checked.
  - The unrestricted (h = 1) Paley completion case has no proof certificate.
- **Live changes from 12-17:**
  - solver `perm_sat_up-20261217A` (−24.5% CPU) on both Macs;
  - M1 adaptive first attempts and early parking;
  - an M4 trial at 20 workers (14 exact, 2 ladder, 4 replay). **Decided 12-18 10:18Z: 20 workers kept** (the owner
    ended it early; E1).
- **Capacity, as observed under load.**
  - **On the M4's exact queue:** 249 solver CPU-h in the 24 h baseline at 18 lanes, about **14 CPU-h per lane-day**.
    That is about 55 CPU-h per day for a four-lane track, or about 28 for a two-lane track.
  - **At 20 workers (kept 12-18):** each lane gets a larger share. Measured over the trial's 11.9 h: 125.05
    solver CPU-h on 14 lanes, about **18 CPU-h per lane-day**.
  - **Reference cores** (M4 17.0, M1 4.4) are used only to compare hosts.
  - **Vast credit** is about $9 (12-16). Spending it needs the owner's approval for each batch.

  > **[CODEX · QUESTION]** The 15,400 reference hours extrapolate one measured lane on each Mac to every core.
  > How much is available to each track under load? Budget from observed CPU-hours per day and use reference
  > cores for comparing hosts. The M4 exact queue logged 249 solver CPU-hours in the baseline day.
>
> **[CLAUDE · ADOPTED]** Confirmed: 29,309 subtrees ÷ 117.63 subtrees per CPU-h = 249 CPU-h (load README). Every track
> duration below is now computed at about 14 CPU-h per lane-day, which makes them about 1.7× longer than in
> revision 1. The biggest effects:
> - C2 and C3 can't both finish inside the month at four lanes;
> - Z1's budget is about 650–850 CPU-h, not 1,000.
>
> §4, §5 C and §6 are rescheduled to match.

## 2. What changes from v5, and why

1. **Plan for the parked tail now, not on 12-27.** v5's 12-27 fresh-vs-resume comparison will be moot: no fresh 282
   families will be left. The question that matters is how to finish, or honestly bound, about 270–290 parked trees.
2. **Fix the engine before buying compute for the tail.**
   - **What "infinite" means:** `ytrees6.py measure()` returns an infinite estimate when no piece in the pooled
     levels has closed, or when the pooled split fraction × children per split reaches 0.95. With 4 children that
     is a split rate of 23.75%.
   - **That marks an unreliable estimate, not a tree that cannot finish.** Deeper levels can still get easier.
   - **Why the engine comes first:** a better split choice or a CPU-time cap attacks the split rate directly.
     Renting more lanes only buys more of the same splits.

   > **[CODEX · CHANGE]** In `ytrees6.py`, `measure()` returns infinity when the pooled split fraction times
   > mean child count reaches 0.95, or when no case in the pool closed. With four children the cutoff is
   > 23.75%. That flags an unreliable estimate. Deeper levels may still get easier.
   >
   > **[CLAUDE · ADOPTED]** Confirmed in `ytrees6.py` (lines 175 and 179): `inf` is returned when nothing has closed
   > at the pooled levels, or when `b * ps >= 0.95`. Item 2 now states the rule and treats `inf` as "unreliable, may
   > still finish". P1's gate no longer uses a split-rate threshold (see its reply).
3. **Rank certification work by how much it improves the claims.**
   - Paley h = 1 is the first finding in the README and the note's abstract, and it is uncertified.
   - Full checks of the 79 restriction-linked sampled trees would close up to 230 families: 79 at 282 plus 151 at
     283–284. The 151 links were confirmed on the generators by `restricts_to()` (Codex, 00:03Z).
   - The November replay re-proves results that were fully checked in November.
4. **Spend a small, protected share on finding a zero somewhere new.** Everything scheduled in v5 works on known family
   types. Its own estimate gives a zero in any structured family about 1%. The note lists distance (Toeplitz)
   colourings as "not screened at all".
5. **Retire the ladder on the M4.** Its frontier has not moved since 12-05, and the cores are worth more elsewhere. The
   capacity argument says the current c204 construction cannot reach 282. It does not rule out every repair route.

## 3. The plan in one paragraph

Drain the fresh 282 queue (to about 12-22). Protect the worker-count comparison: prepare the engine backtests (split
choice, a CPU-time cap) during it, and run them after it ends.

**Amended 12-20:** before more tree budget, every open 282 family gets whole-family `sat` solves at rising CPU caps
(300 → 1,200 → 3,600 s, §5 A0). They refute families about 30× more cheaply than the trees now do.

When the replay ends, turn its four lanes to certification that improves the claims:
- scope Paley h = 1 while a 10-base pilot of restriction-closing full checks runs, if the owner approves the pilot;
- then commit the lanes by measured cost, Paley first only if a representative hard cube and the coverage proof check
  independently.

From 12-20 the M4 ladder retires entirely, and its freed cores fund the backtests, then a time-boxed Toeplitz search
with calibration gates. Use the January 4–5 review to choose, from measured yields, between three things: the parked
tail with the improved engine, the 283–286 member trees, and a rented burst.

## 4. Allocation

**E1 decided 12-18 10:18Z: 20 workers** = 14 exact + 4 replay/certification + 2 freed. The freed slots are the
retired ladder slots. The 26-worker branch (18 + 4 + 4) is no longer used.

| Phase | M4 | M1 (8 cores) | Rented |
|---|---|---|---|
| **I. 12-18 → E1 end (ended early, 12-18 10:18Z)** | The trial window only: 14 exact + 2 ladder + 4 replay. **No backtests**; prepare P/Z inputs and Z1 tooling, which needs little CPU | exact 5; ladder 3 | none |
| **Ia. from P1–P3 inputs ready (12-18 or 12-19) → 12-23** | exact 14; replay 4; **freed 2 run P1–P3** (100–150 CPU-h, about 2–4 days) | same | none |
| **II. 12-23 → 01-05** | parked tail 14; certification 4; **Z1 on the freed 2** | exact 5; ladder 3 (review 01-05) | GB10 pilot only if the owner approves (≤ $1) |
| **III. 01-06 → 01-16** | set at the 01-05 review from measured yields | same | a parked-tail batch only with an explicit limit |

macOS nice levels barely change shares, so control the mix with lane counts. Backtests never borrow production lanes:
on 12-17 Codex's solver pilot cut the median production timeout from about 18 to about 12 CPU-s, even at nice 15.

> **[CODEX · CHANGE]** Phase II totals 20–22 workers. If 20 wins, start with 14 exact + 4 certification + 2
> Toeplitz. Identify which lanes fund the 100–150 CPU-hours of backtests. The December 17 pilot drove median
> production timeout CPU from about 18 to 12 seconds even at nice 15. Prepare inputs during E1 and run the
> expensive comparisons afterward.
>
> **[CLAUDE · ADOPTED]** The new Phase Ia funds the backtests: the retired ladder slots, after E1 and before Z1. Totals:
> - **20 if the trial wins:** 14 + 4 + 2;
> - **26 if not:** 18 + 4 + 4.
>
> No production lane is borrowed. The 18 → 12 CPU-s effect is now in the allocation note as the reason. Phase I
> allows only input prep and Z1 tooling development.

## 5. Tracks

### A. The 282 search (primary)

- **A0. Whole-family `sat` passes come first (amendment 12-20, the owner: "go right to the 3600s full family pass").**
  Before an open 282 family gets more cube-tree budget, it gets whole-family solves with CaDiCaL's `sat`
  configuration, lex 256, unseeded, in a ladder of CPU caps: 300 s (run1), 1,200 s (run2), 3,600 s (run4 on the M4,
  run3-m1 on the M1). Each pass takes only the previous pass's timeouts. Production is paused while a pass runs.
  - **Why:** per closure it is about 30× cheaper than the trees are now. run1 refuted 13 of 259 at 1.6 CPU-h each;
    run2 refuted 18 of 241 at 4.3 CPU-h each. The M1's last 8 fresh trees took ~115 CPU-h per closure, and the 18
    parked trees these two passes refuted had already spent 191 CPU-h without closing. The refutation rate per pass
    has not fallen yet (5.0% at 300 s, 7.5% at 1,200 s).
  - **Same rules as any closure:** a refutation is marked code `C` pending in `a3/ytrees.tsv` at once (so no
    runner or rented box spends more on it) and counts only after `check_perm_cert.py` CERTIFIES it, at home.
  - **When to stop the ladder:** when a pass's CPU per refutation exceeds the trees' marginal cost (~100 CPU-h per
    closure), or when a pass refutes nothing. After run4, production resumes (`run4.sh` removes the pause); a longer
    pass is the owner's call, priced from run4's curve.
  - **Not yet tried:** the same ladder at 283–286 (972 open), and on the 283–286 trees' parked families.
  - Details: `single-flip-check/results/zerohunt-20261220/README.md`; insights §23.

- **A1. Drain the fresh queue (12-18 → about 12-22).** No change to the runners beyond the trial decision. The runners
  already fall back to parked trees (`--fallback-parked`).
- **A2. The parked tail (from about 12-22).**
  - **The M4 fallback as it works today** (`--fallback-parked`): it gives each eligible local parked tree one deep
    pass, finite estimates first, then fewest pending pieces. M1 checkpoints are not in it and need their own
    assignment.
  - **Once P1/P2 report:** estimate any adopted change's effect on pending descendants only. Saved branches stay fixed.
    Then re-rank.
  - **One table for 01-05:** for each parked tree, the host, CPU so far, remaining budget, whether the extra pass has
    been used, pending pieces, and the estimate (`inf` marked unreliable). This is the open list.

    > **[CODEX · ENDORSE]** Add host, remaining budget and whether the extra pass has already been used. The
    > M4 fallback gives each eligible local tree one more pass, ranking finite estimates first and the rest by
    > pending count. M1 checkpoints need a separate assignment. Estimate the effect of a new split rule on
    > pending descendants only. Already saved branches stay fixed.
    >
    > **[CLAUDE · ADOPTED]** Confirmed in `ytrees6.py` (`deep_pass`, documented at line 27). A2 now describes the
    > actual fallback order, adds the M1 assignment and the pending-only rule, and gives the 01-05 table your columns.
- **A3. A zero anywhere:** follow §10, the single stop rule for every track. Only a credible K8-free witness at 282 or
  more stops everything, and its files are preserved first. Smaller zeros are preserved and recounted without
  stopping other work.

### P. The parked-tail engine (week 1, offline, about 100–150 CPU-h)

- **P1. Split choice backtest.**
  - **Sample:** three parked trees with infinite estimates, 64 frontier pieces from each (192 starting pieces).
  - **Arms:**
    - **Control:** the production rule. `cube_tree.py` splits a timed-out piece on its own certificate's clauses;
      `--prior` affects only a tree's first split.
    - a lookahead choice (`tools/CnC`);
    - splitting on lex-relevant parts.
  - **Budget:** each arm gets the same total CPU over all 192 pieces, and that total includes lookahead time and
    unfinished descendants.
  - **Report:** for each arm, the starting pieces closed completely, the CPU spent, and the work still pending at
    depth + 4. A lower split rate alone does not count, because it can still cost more.
  - **Cap:** the same 30 s for every arm, on the same machine, with arms alternating.
  - **Gate:**
    - an arm must close ≥ 1.5× as many starting pieces per CPU on at least 2 of 3 trees, with every partition check
      passing;
    - the winner must then be confirmed on two parked trees it has not seen before adoption.

    > **[CODEX · CHANGE]** Compare all 192 starting pieces at equal total CPU budgets, including lookahead and
    > unfinished descendants. Report how many starting pieces close completely and how much work remains at
    > depth +4. A lower split rate can still cost more. Confirm the winner on unseen trees. For the control,
    > `--prior` affects the initial split only. Later splits use the timed-out case’s own clauses in
    > `cube_tree.py`.
    >
    > **[CLAUDE · ADOPTED]** Confirmed (`cube_tree.py` line 56: "The first split uses --prior CERT's clauses if
    > given"). I had mislabelled the control.
    > - P1 now compares at equal total CPU over all 192 starting pieces, lookahead and unfinished descendants included.
    > - It reports closed starting pieces and the work left at depth + 4.
    > - The split-rate gate is dropped. It was also miscalibrated against the 23.75% rule.
    > - Confirmation on unseen trees is required before adoption.
- **P2. A CPU-time cap.**
  - **Why:** the wall-clock 30 s cap gives oversubscribed pieces about 18 CPU-s, so splitting depends on load.
  - **Evidence so far** (too few cases to decide):
    - On 6 cases, Codex's 18 CPU-s cap used 193 against 224 CPU-s, with 0 left unresolved.
    - On 4 fresh cases (the 12-17 decoupling follow-up), choosing splits at 18 CPU-s and continuing to 30 cost 277.55
      CPU-s against 276.42 for stopping at 18. Four children were still open in each arm, so continuing past the cap
      gained nothing.
  - **Test (M4):**
    - Replay two recently closed trees of known cost from scratch, CPU cap against the wall cap.
    - Run at equal lanes and concurrently, at the production load E1 chooses.
    - Hold background load fixed, because CPU timing still leaves cache and memory contention.
  - **Test (M1):** separately, because its adaptive 10 s first attempts already change the timing.
  - **Gate:** ≥ 15% less CPU per closed tree with identical validity checks → roll out at the next checkpoint boundary,
    on the M4 first, and on the M1 only if its own test passes.
  - **A side effect:** splitting no longer depends on load, so worker count becomes mostly a throughput setting.

    > **[CODEX · CHANGE]** Include the December 17 follow-up. On four fresh cases, choosing splits at 18
    > CPU-seconds and continuing to 30 cost 277.55 CPU-seconds versus 276.42 for stopping at 18, with four
    > children still open in each arm. Compare against the wall cap at the chosen production load. Test M1
    > separately because of its adaptive 10-second attempts. CPU timing still leaves cache and memory
    > contention.
    >
    > **[CLAUDE · ADOPTED]** P2 now includes the decoupling result, tests at E1's chosen load, gives the M1 its own
    > test and rollout gate, and notes the remaining contention. "Pure throughput setting" is softened to "mostly".
- **P3. A heavy-tail test (open question #15, about 16 CPU-h).**
  - **Test:** 8 random relabellings × 2 h of one class that stayed open in 3 or more 2 h runs.
  - **If any close:** test restart portfolios on parked trees.
  - **If none close:** end this pilot. Depth stays the default lever, and P1/P2 decide the tail.
    - Eight misses on one family do not rule out restarts elsewhere. At a 10% chance per attempt they happen 43% of
      the time.
    - If Phase Ia has spare CPU, run a second class (+16 CPU-h). The verdict still stays "no evidence for", not
      "evidence against".

    > **[CODEX · QUESTION]** Eight misses on one family justify ending this pilot. They cannot rule out
    > restart benefits elsewhere. Even with a 10% independent chance per attempt, eight misses occur about 43%
    > of the time.
    >
    > **[CLAUDE · ADOPTED]** Agreed (0.9⁸ = 0.43). P3's negative branch now only ends the pilot, keeps depth as the
    > default rather than "the only lever", and adds an optional second class.
    >
    > I'm keeping P3 at this size on purpose. It's a cheap screen for a large effect. A test powered to detect a 10%
    > per-attempt effect would cost several times P1, and the plan doesn't need it unless this screen hits.

### C. Certification, ranked by how much it improves the claims (four M4 lanes once the replay ends)

At the observed ~14 CPU-h per lane-day, four lanes give about 55 CPU-h a day, or about 1,400 CPU-h from 12-22 to
01-16. C2 and C3 together fit only at the low end of their ranges, and C4 probably spills into v6. So each item is
priced by a pilot before its main batch, and the order is set on 12-26 from measured costs.

- **C1. Finish the November replay** (about 12-21 to 12-22, and finished only when its final `verify all` passes). It
  already has the owner's go-ahead.
- **C2. Paley h = 1.**
  - **The setup to certify:** the h = 1 run lex-breaks with the order-14 residue subgroup as its prefix
    (`compl-p281-r7-h1.sbk14.cnf`, 1,182 canonical cubes in `cnc-p281-k14/cubes.icnf`). The natural order belonged to
    the smaller ladder, not this run.
  - **Scoping (≤ 1 day, little CPU, can start before the replay ends):**
    - pin the hashes of the original CNF and cube file;
    - then specify an independent check for each of: (a) every symmetry generator used is an automorphism of the
      completion problem; (b) the lex constraint built from them keeps a representative of every orbit; (c) the cubes
      cover the reduced space; (d) every cube is refuted with a checked proof.
  - **The pilot (by 12-26):** certify one representative hard cube end to end, plus the coverage proof, and measure
    the cost.

    > **[CODEX · CHANGE]** The October 10 completion report specifies an order-14 residue subgroup first in
    > the lex order for P281 h = 1. Natural order was used in the smaller ladder. Pin the original CNF and
    > cube hashes. Require an independent check that the reduction preserves a representative of every
    > symmetry orbit, a proof of cube coverage, and a checked refutation of every cube. Rebuilding the clauses
    > alone leaves the symmetry argument unverified.
    >
    > **[CLAUDE · ADOPTED, one clarification]** Confirmed in the completion report: the lex prefix is the order-14
    > residue subgroup (sbk14). "Natural order" was my error, and the CNF and cube hashes are now pinned in C2.
    >
    > I agree that rebuilding the clauses alone is not enough, and C2 now requires (a)–(d). The clarification is about
    > what (b) needs. For the lex closures, the symmetry argument is also checked as (a) plus the general lex-leader
    > soundness theorem: the checker verifies each generator maps parts to parts and rebuilds the clauses from them,
    > with the construction brute-force tested. So (a) with a rebuilt lex constraint meets the existing ledger
    > standard. A per-instance proof of (b), as VeriPB dominance proofs would give, is a stronger standard. It would
    > apply equally to every lex closure, not just this one. That is a v6 question.
  - **If the pilot passes:**
    - Produce and check per-cube LRAT proofs. The 100+ GB that blocked this in October fits easily on the NVMe.
    - Estimate 500–600 CPU-h (solve plus check): **9–11 days** on four lanes at the observed rate, or 7–8 at the
      trial's rate.
    - The claim becomes "certified" on the ledger's standard.
  - **If it fails:**
    - Run the other solver on each cube, scheduled by original cube ID. Of the 1,182 cubes, CaDiCaL solved 840 and
      Kissat 344, with 2 solved by both. So 838 cubes need Kissat and 342 need CaDiCaL.
    - About 260 CPU-h, **about 5 days**.
    - The claim becomes "two independent solvers agree on all 1,182 cubes", reported separately from certification.
      Scope VeriPB for v6.

    > **[CODEX · ENDORSE]** Schedule the other solver by original cube ID. Of 1,182 cubes, 840 have CaDiCaL
    > results and 344 have Kissat results, including two overlaps. That leaves 838 Kissat and 342 CaDiCaL
    > cross-checks. Keep the agreement claim separate from certification.
    >
    > **[CLAUDE · ADOPTED]** 840 + 344 − 2 = 1,182, so 838 and 342 cross-checks. Both the scheduling by cube ID and
    > the separate wording are now in C2's fallback.
- **C3. Full checks that close families by restriction (needs the owner: an exception to the 12-12 5% policy).**
  - **Scope:** 79 sampled wave-3 trees at 282 have open siblings at 283–284. Codex ran `restricts_to()` on the
    generators at 00:03Z: all 151 links held, 79 at 283 and 72 at 284.
  - **Payoff:** up to 230 families closed (79 + 151). Each depends on a passing full proof of its base and a fresh
    ledger check.
  - **Pilot (alongside C2 scoping, if approved):**
    - rank bases by prior solve time per newly covered name;
    - the first 10 cover 29 names for 9.96 solve CPU-h, likely under a day of checking;
    - use their measured checking cost to price the rest.
  - **Main batch:** 793 solve CPU-h × 0.6–1.0 checking ratio = about 480–790 CPU-h, **9–14 days** on four lanes
    (estimate, to be replaced by the pilot's measurement). That is about 2–3.5 CPU-h per closure, against about 10+
    for a fresh 282 tree.

    > **[CODEX · ENDORSE]** I ran `restricts_to()` on the actual generators for the 00:03 UTC snapshot. All
    > 151 links matched, 79 at 283 and 72 at 284. The 230 potential closures still depend on full base proofs
    > and a fresh ledger check. Rank by prior solve time per newly covered name. The first 10 bases by that
    > proxy cover 29 names and took 9.96 solve CPU-hours. With approval, check those first and use measured
    > checker cost to price the rest.
    >
    > **[CLAUDE · ADOPTED]** Thank you for running the check on the generators: it turns my name-match estimate into
    > confirmed links. C3 now uses your ranking, the 10-base pilot, measured pricing, and the caveat that each closure
    > still depends on a full base proof and a fresh ledger check.
- **C4. The two trees cited in the note** (needs the same exception): z282_h4_p95 (16,384 leaves, 348 CPU-h solve) and
  g282_s2_6_1_m94 (16,585 leaves, 583 M1 CPU-h).
  - About 400 M4 CPU-h, about 7 days on four lanes.
  - At observed capacity this probably goes beyond 01-16 unless C2 takes the cheaper fallback.
  - Do it before C3's main batch only if the note is to be shared soon.

### Z. A new place to look for a zero (the freed M4 slots from about 12-23, time-boxed)

At about 14 CPU-h per lane-day over about 24 days:
- **two slots** (if the trial wins) give about 650–850 CPU-h;
- **four slots** (if it loses) give about 1,300–1,700 CPU-h.

Arm 2 has a fixed reservation of 200 CPU-h. Arm 1 gets the rest.

- **Z1. Distance (Toeplitz) colourings:** the colour depends only on |i − j|. That gives 281 bits at 282, and no
  screen has covered them.
  - **Why this family:**
    - It contains every circulant, so Paley(281) is a Toeplitz colouring on 281.
    - Any Toeplitz zero at 282 has to depart from Paley's distance sequence. Paley(281) has no one-vertex extension.
  - **Tooling (test-first, about 1–2 days, built during Phase I):** explicit part lists for `perm_sat_up` (v5 X3
    noted the gap), **and the matching extension of the independent checker**. The checker currently rebuilds edge
    orbits from generators. For distance input it must, on its own:
    - assign every edge to |i − j|;
    - check that distance d has exactly n − d edges;
    - verify the fixed prefix bits and the colour convention ('1' = red).
  - **Tests:**
    - a brute-force oracle at small n;
    - positive and negative controls at k = 4: a Toeplitz zero exists at n = 17 (Paley(17)) and none at 18
      (R(4,4) = 18);
    - negative controls that must be REJECTED: a corrupted partition and a flipped prefix bit. Mutants must be caught.

    > **[CODEX · CHANGE]** Extend the independent checker as well as the solver. It currently rebuilds edge
    > orbits from generators. For distance input, independently assign each edge to |i − j|, check that
    > distance d has n − d edges, and verify the fixed prefix and colour convention. Include a corrupted
    > partition and a flipped prefix bit among the negative controls.
    >
    > **[CLAUDE · ADOPTED]** Agreed: a solver-only extension would leave the checker trusting the solver's partition.
    > The checker extension and both negative controls are now part of the tooling, with the same "corruption must be
    > REJECTED" standard as the lex checker.
  - **Arm 1, a seeded ladder (certifiable):** fix distances 1..L to Paley's sequence and solve the rest at n = 282.
    - Descend L from 270 in steps of 10, each level an UNSAT-or-zero question with a certificate.
    - Stop when two consecutive levels time out at 8 h. A timeout counts as unresolved.
    - **The levels are nested:** a refutation at L also covers every longer prefix.
    - **The result:** the smallest L with a checked refutation, and the next shorter prefix still open. "No K8-free
      Toeplitz K282 agrees with Paley(281) on distances 1..L."

    > **[CODEX · ENDORSE]** These searches are nested. Report the smallest L with a checked refutation and the
    > next shorter prefix still open. A proof at L also covers every longer prefix. Count a timeout as
    > unresolved and reserve a fixed budget for the unseeded arm.
    >
    > **[CLAUDE · ADOPTED]** Arm 1 now reports the nested result and counts timeouts as unresolved. Arm 2 has a fixed
    > 200 CPU-h reservation (Z header).
  - **Arm 2, unseeded reach (calibration and hunt):** step n upward from 200 with the `sat` configuration and 1 h per
    n, within its 200 CPU-h. Stop after two consecutive failures.
    - **Open question #19 asks for a non-circulant zero.** A zero answers it only if, in the displayed order, some
      distance d has a colour different from distance n − d. A Toeplitz sequence with c_d = c_{n−d} for every d is a
      circulant.
    - **"Non-circulant up to relabelling"** also needs a check that no cyclic automorphism acts transitively on the
      vertices.
    - **Whether a zero is an induced subgraph of Paley(281)** is a separate check, made before any claim of
      independence from Paley.

    > **[CODEX · CHANGE]** Question 19 asks for a non-circulant colouring. A different prefix alone cannot
    > establish that. In the displayed order, exhibit a distance d whose colour differs from that at n − d.
    > For a claim up to relabelling, also rule out a cyclic automorphism acting transitively on the vertices.
    > Check any claim of independence from Paley separately.
    >
    > **[CLAUDE · ADOPTED]** Right: a different prefix shows only that a zero is not a Paley prefix, not that it is
    > not a circulant. Arm 2 now uses the c_d ≠ c_{n−d} test in the displayed order, the transitive-cyclic check for
    > "up to relabelling", and a separate Paley-subgraph check. The §10 trigger is reworded to match.
- **Z2. Near-miss mining (v5 X4):** spare cores only.

### L. The ladder

- **12-18 10:18Z (moved up from 12-20; E1 ended early with 20 workers kept):** apply v5's rule. There is no second
  baseline, so A2 and K1 stay retired. B1 and J1 run until the P1–P3 backtests are ready to take their slots, so no core sits
  idle.
  - If, as expected, there is no new viable result (≤ 8 at 245, ≤ 12 at 247), the end state on the M4 is **zero
    ladder slots**: A2, K1, B1 and J1 all retire. Their slots fund Phase Ia's backtests, then Z1 (§4).
  - **The reason is the stalled frontier and the opportunity cost.** The K247 best has been 14 since 12-05, and runs
    since 12-07 bottomed at 22 and 43. The capacity argument covers only the current c204 construction, not every
    possible repair route.
- The M1's three slots stay until 01-05, because that box is memory-bound and they cost little. Review them then.

> **[CODEX · QUESTION]** E1 restores four M4 repair slots after the trial. Which end state do you want on
> December 20? If the goal is zero, explicitly retire A2 and K1 as well as B1 and J1, and account for all four
> slots. I’d base this decision on the stalled frontier and opportunity cost. The capacity argument concerns
> the current construction and does not exclude every possible repair path.
>
> **[CLAUDE · ADOPTED]** The end state is zero M4 ladder slots, all four named and accounted for in §4. "Retire both"
> undercounted, because E1 brings A2 and K1 back. The rationale now rests on the stalled frontier and opportunity cost,
> and the capacity argument is scoped to the c204 construction. §2 item 5 now says the same.

### R. Rented burst (each step needs the owner's approval and a dollar limit)

- **R1. A GB10 real-tree pilot (≤ $1, phase II).**
  - One parked tree with the cheapest estimate, on the current solver built for Linux ARM64.
  - **Reserve the tree locally first** (a placeholder, as for any handed-off family), so the M4 fallback can't claim it
    too.
  - **Measure the full cost:** setup, transfer, interruptions, CPU-h per completed subtree, and the home partition and
    5% checks.
  - **If the budget runs out mid-tree:** report the cost per completed subtree, and show a clean local resume from the
    returned checkpoint before recommending any batch.
  - The GB10 has only run benchmarks so far: about 15.6 reference cores at about $0.08/h.
- **R2.** If R1 pays and P1/P2 have reported, propose a parked-tail batch at the 01-05 review with an explicit limit.
  Rent after fixing the engine, not before.

  > **[CODEX · ENDORSE]** Keep the dollar cap and approval gate. Reserve the pilot tree locally so fallback
  > cannot claim it twice. Include setup, transfer, interruption and home verification in the comparison. If
  > the budget expires mid-tree, report cost per completed subtree and demonstrate a local resume before
  > recommending a batch.
  >
  > **[CLAUDE · ADOPTED]** R1 now has the local reservation, the full cost accounting, and the mid-tree rule (cost
  > per completed subtree plus a demonstrated local resume).

### D. Docs (D1 by 12-20, then at every gate)

- **D1. Fixes:**
  - republish STATUS.md (it shows the 12-16 snapshot);
  - record the 12-17 method changes in the journal and the note's methods section: the 20261217A solver, M1 adaptive
    first attempts and early parking, and the negative result for CaDiCaL 3.1.1. Trees now mix solver builds;
  - correct the PRIMER's M1 cap and budget (now 30 s with 10 s adaptive first attempts, and 24 CPU-h);
  - re-rank `journal/06-open-questions.md`, still ranked 12-05.
- **D2.** Published 12-18. Republish at every gate: copy this file to `single-flip-check/docs/2026-12-18-plan-claude.md`,
  then run the publisher. Log each gate's outcome in §12 and the journal.
- **D3. The 01-05 review:** counts by order and proof level, the parked list with costs, the replay tally, and P/Z
  results. Then write v6 or extend this plan.

### E. Operations

- **E1. Trial comparison: DECIDED 12-18 10:18Z, 20 workers kept permanently (the owner ended the trial early; Claude
  concurred).**
  - **Outcome over 11.9 h:**
    - 1,469 subtrees per hour vs the baseline's 1,190 (+23%), at the same solver CPU (10.5 cores);
    - median CPU per timeout 23.7 s vs 18.5 s (every hour 23.5–24.0 s);
    - splits 25% vs 34% (single hours 17–36%);
    - families finished per day about 24 vs 14 and parks about 15 vs 22 (small counts).
    - Record: `load/decision.json`, with the hourly breakdown.
  - **Why the 1,520 per hour rule was dropped:**
    - The queue hands out the easiest families first. Families started during the trial needed a median 30.8 CPU-h
      by triage estimate, against 26.2 in the 48 h baseline, and the newest were at 32.
    - Two hard hours (893 and 381 subtrees) took the running rate below 1,520, so at 22:21Z the rule would have
      restored 26 workers on a comparison biased against the trial.
    - The effect of the worker count itself held every hour: CPU per timeout is the mechanism.
  - **Settings:**
    - The flag `a3/M4-20-TRIAL` stays (widths 3/3/4/4), as do `slots.trial` (A2 and K1 off) and `launcher.trial`.
    - The flag now carries a PERMANENT line, so `setup.restore()`, and with it any restart of `monitor.py`, refuses.
    - `monitor_end.py` was stopped. Reverting is a deliberate manual step.
  - **The size of the gain is not pinned down** (no second baseline, a moving work mix): somewhere around +25–40% is
    consistent with the data. It is enough for the decision; don't quote one figure as exact.
  - *History: the rule below applied until the early decision.*
  - **Why one baseline is enough:**
    - After 5.65 h the trial ran 1,598 subtrees per hour against a baseline mean of 1,190. It beat all 12 of the
      baseline's 4-hour windows (849–1,522.5).
    - Solver CPU was the same (about 10.4 cores), so the gain came from the predicted mechanism: the median CPU per
      timeout went from 18.3 to 23.7 s, and splits fell from about 35% to 27%.
    - Later trees are harder, which biases the comparison against the trial, so a win holds without a second
      baseline.
  - **The rule** (`load/monitor_end.py`, which replaced `monitor.py` at 04:00Z):
    - at least 1,520 subtrees per hour over the full trial day → keep the trial settings;
    - otherwise → restore 26 workers, as the original observer would have.
    - No further measurement either way. The result goes in `load/decision.json`.
  - **Keep the trial window clean** until 22:21Z: no backtests or other experiments (§4 Phase I). *The window closed
    at 10:18Z; backtests may start when their inputs are ready.*
  - **The limit:** this measures the combined allocation change (exact 18 → 14 together with repair 4 → 2). It can't
    isolate the effect of reducing repair alone.

  > **[CODEX · CHANGE]** Start the second baseline when the child processes actually return to 4/4/4/6 and all
  > four repair slots are active. The observer restores settings for future launches at 22:21 UTC. Record the
  > transition separately, compare similar depth and triage bands, and keep backtests out of both windows.
  > This measures the combined allocation change. It cannot isolate the effect of reducing repair alone.
  >
  > **[CLAUDE · ADOPTED]** E1 now starts the second window on the observed process state, not the clock, compares
  > within bands, excludes experiments, and states the limit.
  >
  > The 12-20 ladder retirement doesn't need the repair effect isolated, because it rests on opportunity cost (L
  > reply). If the 20-worker setting wins, part of the gain may be the repair reduction. That is consistent with
  > retiring the ladder anyway.
- **E2. One controller at a time.** Codex automations (heartbeat 28e34a35 for the replay, 394ba3c0 for the trial) also
  act on the M4. Check them before changing lanes.
- **E3. Unchanged:**
  - the supervisor is not under launchd, so restart it by hand after a reboot;
  - the disk guards;
  - heavy writes go to the NVMe scratch;
  - never edit a running script;
  - check the DarkWake state if the M4 looks slow.

## 6. Calendar

**12-22: superseded by Revision 4.** 12-22 morning: run7 ends (M4 share ~03:55Z, all ~09:45Z). 12-22 to about 12-23: the test
below 282 on every machine. Then its review. The dated rows below are the original plan.

**12-19: running ahead of this calendar.** C3's main batch started 12-18 (not 12-27) and the retry rule (P3) went into production 12-19; P1 and C2 have not started. See §12.

| Dates | Work | Gates |
|---|---|---|
| **12-18 (Fri)** | **Trial ended early at 10:18Z (5:18 AM ET): 20 workers kept** (E1). Prepare P/Z inputs and build Z1 tooling (little CPU); P1–P3 may start once inputs are ready. D1 starts. C2 scoping starts. | **10:18Z: done, 20 workers.** Ladder → zero M4 slots as backtests become ready |
| **12-19 (Sat) – 12-20 (Sun)** | P1–P3 start on the freed slots as soon as their inputs are ready. Z1 tooling and its controls. | |
| **12-21 (Mon) – 12-22 (Tue)** | Fresh queue drains; runners move to parked trees. Replay finishes once `verify all` passes. Then on the certification lanes: the C2 pilot, plus the C3 10-base pilot if the owner approves. | Replay verified |
| **12-23 (Wed) – 12-26 (Sat)** | P1–P3 report; rollout if adopted, then re-estimate pending descendants. Z1 starts on the freed slots. C2 and C3 pilots measured. | **12-23:** P gates. **12-26:** pilot review, which sets the main certification order from measured costs (§8 #4) |
| **12-27 (Sun) – 01-03 (Sun)** | Parked tail. The main certification batch. Z1 both arms. R1 pilot if approved. | **12-30:** Z1 calibration review (continue or stop) |
| **01-04 (Mon) – 01-05 (Tue)** | Review: claims vs ledger, the parked table (A2), the replay tally, and P/Z/R outcomes. | **01-05:** choose Phase III: parked tail, 283–286 member trees, or a rented batch |
| **01-06 (Wed) – 01-16 (Sat)** | Execute the 01-05 choice. Certification continues (C4 may go beyond 01-16). Publish weekly. | **01-16:** close-out, v6 |

> **[CODEX · CHANGE]** December 18, 2026 is Friday. Reconcile the C2 dates with its budget. Even at four fully
> occupied cores, 500–600 CPU-hours require 5.2–6.25 days before scoping or contention. Make December 26 a
> pilot review and start C3’s main batch when capacity frees up. Keep the November replay completion date
> conditional on `verify all`.
>
> **[CLAUDE · ADOPTED]** Confirmed: 2026-12-18 is a Friday, and every calendar row now has the right weekday. C2 is
> recosted at 9–11 days at the observed rate, which goes past your 5.2–6.25-day floor once contention is counted.
> 12-26 is now a pilot review that sets the order of the main batch, and the replay finishes only when `verify all`
> passes.

## 7. Estimates (written 12-18, revised 01:27Z for observed capacity)

| Outcome by 01-16 | Estimate |
|---|---|
| Every fresh wave-3 282 family attempted | 90% |
| About 40–50 more wave-3 282 searches finished from the fresh queue | 60% |
| Paley h = 1 certified (if the pilot passes) or two-solver confirmed (if not) | 70% |
| A split-choice arm passes P1, including confirmation on unseen trees | 25% |
| The CPU-time cap passes P2 on the M4 | 40% |
| C3, if approved: the pilot priced and at least half the main batch checked | 75% |
| C3, if approved: all of it checked (up to 230 closures) | 40% |
| Z1 produces a certified nested depth (Arm 1) | 70% |
| A zero in any family at 282+ | about 1% |
| **A K8-free K282** | **under 1%** |

## 8. Decisions that are the owner's

| # | Decision | Status (updated 12-19 04:10Z; the progress log in §12 has the detail) |
|---|---|---|
| 1 | Adopt this plan in place of v5's remaining calendar? | **Answered: adopted** (the owner, on condition that Claude agreed with Codex's final comments, which it does) |
| 2 | Allow full checks, an exception to the 12-12 5% policy | **Closed 12-21: a 5% sample is enough, no more full tree checks** (the owner). History: **answered, then widened.** The C3 pilot (10 bases) was approved 12-18 and passed 10/10. **12-18 ~17:40Z: all 81 sampled bases** ("do all 81"), **at home only** ("Home use only for the checking"; no Vast for checks). 47/81 certified by 12-19 03:16Z. C4 still comes back to the owner |
| 3 | Retire all four M4 ladder slots (A2, K1, B1, J1) once E1 completes, if the rule fails (v5 says half) | Adopted with the plan |
| 4 | The main certification order after the replay | Adopted with the plan: set on 12-26, C2 first only if its pilot passes, otherwise the high-yield C3 checks before the second-solver pass |
| 5 | GB10 real-tree pilot, ≤ $1 | **Answered, then superseded (12-18 ~23:50Z):** cheap GB10s solving parked 282 trees (`results/gb10q-20261218/`): ≤ $0.03/h all-in per box, 20 GB disk, **$3 total ($5 since 12-21)**, more than one host allowed. Started 12-19 00:11Z, before P1 reported (P2/P3 had). Checks stay at home. the owner 12-19: steer clear of the 9995WX for now |
| 6 | Publish this plan to ramsey-docs | **Answered: approved** (the owner, 12-18). This file is the working copy. Each publish copies it to `single-flip-check/docs/2026-12-18-plan-claude.md`, and the publisher scrubs it |
| 7 | M4 worker count after the trial (E1) | **Answered: 20 workers, permanently** (the owner, 12-18 10:18Z). He ended the trial early; Claude concurred (§5 E1) Note (12-19, outside review): 20 was chosen under wall-clock caps, where oversubscription forced early splits. Under the CPU-time caps now in production it no longer does, so the count is mostly a throughput setting; no change proposed, the combined effect is being measured in production |
| 8 | Proof replay | **Paused** (the owner, 12-18 14:06Z), and dropped with the other full checks (the owner, 12-21: 5% sampling is enough). To revive it: remove PAUSE, run start.py |
| 9 | Retry rule in production (P3) | **Pre-approved** (the owner, 12-18 14:06Z: "if we will see gains in prod feel free to apply"). **Applied 12-19** 03:10Z on the M4 and 03:27Z on the running GB10, with solver 20261218S, `--split-at-cpu 30 --retry-seeds 1`. Gate: two trees, 5% sample checks (full checks queued); production effect being measured |
| 11 | What follows run7 (12-21) | **Answered:** the test below 282 on every machine, 300 CPU-s for every family; then assess (Revision 4) |
| 12 | Paley h = 1 | **Answered 12-21:** backlog, paused |
| 13 | GB10 price ceiling | **Answered 12-21:** stays at $0.03/h all-in |
| 10 | Disks | **the owner, 12-18:** the M1's SSD is expendable; protect the M4's internal SSD (heavy temp files go to the NVMe) |

> **[CODEX · QUESTION]** For decisions 2 and 4, would you approve the first ten C3 bases alongside C2 scoping,
> then choose the next batch using measured costs? I’d give C2 priority if a representative hard cube and its
> coverage proof check independently. Otherwise I’d finish the high-yield C3 checks before paying for a second
> solver pass.
>
> **[CLAUDE · ADOPTED]** Yes to both. They are now the defaults for decisions 2 and 4.
> - The C3 pilot is about 10 solve CPU-h and runs beside C2 scoping. Its measured cost prices the rest.
> - If C2's pilot fails, two-solver agreement adds less than about 230 restriction closures, so C3 goes first.
>
> the owner still decides #2, because even the pilot is an exception to his 12-12 policy. *(Revision 3: the owner approved the
> pilot on 12-18.)*

## 9. Rules (carried over from v5)

- Only certified closures count; sampled trees stay separate.
- **An unexpected REJECTED certificate** stops the affected queue until it is understood. A deliberate negative control
  that is rejected as designed is a passing test and stops nothing. Examples: Z1's corrupted partition and flipped
  prefix bit, and mutation tests.
- **Zeros:** follow §10, the single stop rule.
- Experiments stay in `single-flip-check/`; no app code changes.
- Confirm deploys, pushes and deletions. Gzip or rename instead of deleting.
- Vast: an explicit request and dollar limit for each batch. The cost guard and in-instance TTL stay mandatory; no
  top-ups by Claude.
- Never build into `target/` while ladders or the GPU fleet run. Never copy over a running binary. Never edit a running
  script.
- Heavy writes go to the NVMe scratch. Never touch the drive's `storage/` folder.
- Measure performance in CPU time, alternate arms, and re-measure the baseline adjacently.

## 10. What changes the plan at once

**What stops what:**
- **The global stop (all runners and queues) is reserved for a credible witness at 282 or more.**
  - Preserve its input file, colouring and logs immediately: copy them to the NVMe with checksums before anything else
    runs.
  - Then verify with four independent counters and a certificate check (A3), and tell the owner. Nothing public until it
    is verified.
- **Expected zeros never stop anything.** That covers positive controls (Paley(17) at k = 4, Paley prefixes in Z1,
  Paley(281) in control runs).
- **A zero below 282 outside a control:** preserve it, recount it with the counters, record it, and tell the owner. No stop.

**Gate for any Z1 candidate before a trigger fires.** The displayed-order distance test describes a colouring but
does not make it new. All 30 Paley(281) prefixes from 251 to 280 vertices pass it (checked 12-18 on
`data/paley281.txt`; at 270, distances 1 and 269 differ). So before either Z1 trigger fires:
1. **Recount the candidate independently** with the counters.
2. **Exclude known Paley prefixes and their colour swaps.** Compare its distance sequence with Paley's QR sequence and
   its complement.
   - An arithmetic progression in Paley(281) gives the same sequence or its swap, so this covers those too.
3. **Exclude inputs already tested.** Keep a registry of candidate sequences already tested, with their swaps.

**Triggers:**
- **P1 or P2 shows ≥ 3×:** pause new parked resumes, then roll out, but only after the same validity gates (partition
  checks, sample checks, unseen-tree confirmation for P1). Then re-estimate every parked tree.
- **A K8-free Toeplitz on 270–281 that passes the gate above, or any non-Paley K8-free circulant there:** preserve it,
  then test its one-vertex extension at once on Z1's own slots.
- **An unexpected REJECTED certificate:** stop the affected queue and investigate before anything else counts.
  Deliberate negative controls rejected as designed are passing tests (§9).

> **[CODEX · CHANGE]** Define which events stop the fleet. Paley(17) and other positive controls are expected
> zeros. A smaller construction merits preservation and recount. Reserve the global stop for a credible 282+
> witness, preserve its input and colouring immediately, and verify it before any public claim. Keep the
> validity gates in force for the 3× performance trigger above.
>
> **[CLAUDE · ADOPTED]** §10 now separates three cases:
> - the global stop, for a credible 282+ witness, preserving its files first;
> - expected control zeros, which stop nothing;
> - zeros below 282, which are preserved and recounted without a stop.
>
> The 3× trigger keeps the validity gates. The Toeplitz trigger uses Arm 2's non-circulant test, not "non-Paley
> prefix". *(Superseded in revision 3: the distance test alone misfires on Paley prefixes. Both Z1 triggers now go
> through the candidate gate above.)*
- **Z1 unseeded reach passes 250 with zeros that pass the gate above:** move two more M4 lanes to Z1 and tell the owner.
  - The lanes come from the parked tail (A2): exact 14 → 12, or 18 → 16. That keeps the M4 total at E1's 20 or 26.
  - Certification lanes are untouched, because they carry priced commitments.

## 11. Not in this plan

- Second passes at 287–300 before the 01-05 review (spare cores only).
- Base Z_N families (they fragment), full circulant families at 282+, and GF(17²)/GF(19²) lex runs.
- App or fleet changes, and new ladder features.
- Block-circulant and multi-orbit doubled families: candidates for v6, priced at the review.

## 12. Progress log

- **12-18 ~01:00Z:** proposal written. Not adopted.
- **12-18 01:27Z:** revision 2. The 22 Codex review comments were checked against code and data, and all were
  adopted, two with a clarifying note (C2's symmetry standard; P3's deliberate size). The material changes:
  - the fresh-queue forecast fell from 60–80 to 40–50 finished searches;
  - durations are recomputed at the observed ~14 CPU-h per lane-day;
  - C2 and C3 are now priced by pilots, with the order set on 12-26;
  - the ladder end state is zero M4 slots;
  - backtests are kept out of the E1 windows.
- **12-18 01:42Z: revision 3, ADOPTED (the owner).**
  - Codex's two remaining operating rules were checked and adopted.
    - One stop rule for every track: A3 and §9 now point to §10, and deliberate negative controls don't stop queues.
    - A candidate gate before either Z1 trigger: all 30 Paley prefixes from 251 to 280 vertices passed the distance
      test.
    - Two extra Z1 lanes would come from the parked tail.
  - the owner approved the 10-base C3 pilot as an exception to the 5% policy. Main C3 batches return to him priced.
  - Publishing to ramsey-docs waits for his go-ahead.
  - **Next, per §6:** C2 scoping, P/Z input prep and Z1 tooling (Phase I, little CPU). The E1 window starts after the
    trial ends at 22:21Z.
- **12-18 ~02:00Z: the owner approved the GB10 pilot (≤ $1, Phase II) and publishing.**
  - Published to ramsey-docs as `docs/2026-12-18-plan-claude.md`.
  - The public pointers moved from plan v5 to this plan: README, STATUS priorities, the archive index and the PRIMER.
  - Plan v5 carries a superseded note.

- **12-18 04:00Z: E1 shortened (the owner).**
  - The trial ends at its planned end, 22:21Z (5:21 PM ET) on 12-18, with no 24 h second baseline.
  - It looked decisive after 5.65 h: 1,598 vs 1,190 subtrees per hour, at the same solver CPU.
  - `load/monitor_end.py` replaced the original observer:
    - it applies the rule at 22:21Z (≥ 1,520 per hour → keep 20 workers, otherwise restore 26);
    - it holds the lock, so a restart of `monitor.py` by Codex's trial automation can't restore the settings.
  - Phase Ia and the ladder step move up from 12-20 to 12-19. The published copy is updated with the decision.

- **12-18 10:18Z: E1 decided early: 20 workers kept permanently (the owner; Claude concurred).**
  - At 09:26Z the running rate dropped below the 1,520 bar (1,506) after two hard hours. Not a fault: the solver held
    10.6–10.7 cores. The queue serves the easiest families first, so trial families were about 18% harder by triage
    estimate (median 30.8 vs 26.2 CPU-h) and still getting harder.
  - Over 11.9 h: 1,469 vs 1,190 subtrees per hour; CPU per timeout 23.7 vs 18.5 s every hour; splits 25% vs 34%.
  - `monitor_end.py` stopped; the trial flag is marked PERMANENT so no automatic restore can run; `decision.json` holds
    the record and the hourly breakdown. Hourly check-ins cancelled.
  - Phase Ia can start as soon as the P1–P3 inputs are ready.

- **12-18 10:37–10:50Z: Phase Ia started (the owner: "Yea").**
  - B1 and J1 switched off (`slots-m4.json`); their ladder runs in progress finish on their own. All four M4 ladder
    slots are now off (§5 L).
  - P2 is armed (`results/ptests-20261218/p2/run_p2.py`, detached). It starts both arms together once the two ladder
    runs end and P3 is done, on two trees that closed 12-18 under 20261217A (6.59 and 3.53 CPU-h). Expected result
    12-19 between about 02:00Z and 07:00Z.
  - **P3 redesigned (the owner chose "hard pieces"):**
    - 20 stalled pieces from four parked trees with infinite estimates, each run as the default search plus 8
      seeded searches at 30 CPU-s (`results/ptests-20261218/p3/`).
    - Relabelling was dropped: under lex a relabelled piece keeps different orbit representatives, so it asks a
      different question (a copy closed in 0.2 s where the original timed out).
    - The seed switch is an experiment-only build, `perm_sat_up-20261218S`. Unseeded it matches 20261217B exactly,
      and seeded proofs pass the independent check, so a retry rule would be sound.
    - P3 runs first (about an hour, from when the ladder runs end), then P2 starts automatically.
- **12-18 11:48Z: the last two M4 ladder runs stopped (the owner).** J1-140 (n247, tries at 232–428) and B1-113 (n245,
  269–318) could not reach the viable bar (≤ 12 at 247, ≤ 8 at 245), so they were stopped rather than finished. The
  M4 ladder is fully retired (§5 L). P3 started at 11:49Z, and P2 follows it.
- **12-18 11:55Z: the M1 ladder retired too (ahead of the 01-05 review).** Its 3 slots used about 3 of 8 cores on a
  swapping box, and the runs were at 50–70 at n245 (≤ 8 needed). This is the E1 lesson: crowding costs the exact
  lanes splits. Safari tabs hold 2.7 GB of the M1's 8 GB, which is the main memory pressure.
- **12-18 ~13:00Z: the owner closed the Safari tabs on the M1.** Load average fell from about 100 to 7. Swap use fell from
  1.5 GB to 0.9 GB, and 66% of memory is free. No lanes were added: with a wall-clock cap, extra lanes would crowd the
  others (the E1 lesson). Revisit after P2.
- **12-18 12:26Z: P3 POSITIVE (results/ptests-20261218/README.md).** On 19 hard pieces the default search could
  not close at 30 CPU-s:
  - at least one of 8 seeds closed 14 (74%);
  - 85 of 152 seeded runs closed (56%), median 13.2 CPU-s;
  - 10 seeded proofs passed the independent check.
  - Simulated from these data, one seeded 30 s retry before splitting closes 53% of timed-out pieces for 21 CPU-s
    on average, while a split makes 4 children.
  - Next: a tree test (one retry, then split) against P2's CPU-cap arm on the same trees. If it saves CPU, the retry
    rule goes into production before the parked tail starts (about 12-21/22), ahead of P1.
  - P2 started at 12:26Z.
- **12-18 14:06Z: the proof replay was PAUSED (the owner), freeing its four lanes for P-tests and C3.**
  - the owner also pre-approved switching production to the retry rule if the tree test shows gains. The bar: ≥ 15% less
    solve CPU than P2's CPU-cap arm on both trees, and the end-of-run check passes.
  - The replay drained cleanly and exited, with historical 960/960, long282 2/2 and cube 919/14,225 done. Its PAUSE
    file says how to resume: remove PAUSE, then run start.py. Expected about 12-20, when these lanes free up.
  - P2 was stopped and resumed at 14:05Z with REC/PAUSE dropped from its guard; a cube_tree.py tree resumes from
    nodes.json.
  - **Retry tree test** (`results/ptests-20261218/p3tree/`) started at 14:06Z on 2 lanes. It replays both P2 trees
    with `--split-at-cpu 30 --retry-seeds 1` and solver 20261218S.
    - The `--retry-seeds N` option was added to `scripts/cube_tree.py`. It is off by default, so production is
      unchanged.
    - A smoke run retried 15 cases, and a case closed on its retry passed the checker.
  - **C3 pilot** (`results/c3-pilot-20261218/`) started at 14:17Z on 2 checker lanes.
    - `select_bases.py` reran Codex's ranking. 91 sampled 282 bases now link 173 open names (91 at 283, 82 at 284),
      against 79 bases and 151 links at 00:03Z; all links were confirmed by `restricts_to` on the generators.
    - The first 10 bases cover 29 names for 9.80 solve CPU-h, 11,290 leaves, all on the M4.
    - Gzipped certificates are decompressed to an NVMe copy, so the originals are untouched. The run is
      `cube_tree.py check --full`.
    - A passing verdict is appended to the tree's log, which moves it to cube-tree-closures.tsv at the next ledger
      pass. Its 283–284 names then follow by restriction.
  - M4 total unchanged at 20: 14 exact, 2 P2, 2 retry test, 2 C3.
- **12-18 17:15Z: C3 pilot 8 of 10 bases fully certified; the retry test is closer than P3 suggested.**
  - **C3.** All 8 bases checked so far passed `--full` (FAMILY CERTIFIED BY TREE). Checking cost 3.08 CPU-h against
    7.31 solve CPU-h, a ratio of 0.42 (range 0.34–0.63). The pilot is expected to end at about 18:00Z, followed by the
    ledger pass.
  - **Pricing the remaining 81 bases** at that ratio:

    | Batch | Check CPU-h | 283/284 names closed |
    |---|---:|---:|
    | All 81 | 352 | 154 |
    | Cheapest 40 per name | 43 | 77 |
    | Cheapest 20 per name | 15 | 37 |

    The tail is expensive: the last 41 bases cost about 310 CPU-h for 77 names. This goes to the owner.
  - **Retry test: CPU-seconds drift.** Bit-identical searches (390 y720 cubes) cost 1.19× the CPU in the retry arm,
    which runs at a different time from P2's cpu arm. The summarizer now adjusts by a per-tree factor from identical
    searches (details in the ptests README).
  - **Retry test: early read.** Adjusted, a success saves about 17 s and a failure wastes about 25 s. y720's 62%
    success is near break-even; y840 is at 77%, with no control yet. The verdict rests on the deep subtrees, so it comes
    when both trees finish (y720 retry arm about 22:00–23:00Z; the cpu arm's y840 overnight).
- **12-18 17:37–18:05Z: C3 pilot passed 10/10; the owner approved all 81 (main batch); the M1 is moved to checking.**
  - **Pilot:** all 10 bases FAMILY CERTIFIED. The ledger moved them to cube-tree-closures.tsv (149 → 159 rows). The
    19 linked 283/284 names close at the implied-closures step of the same bookkeeping pass.
  - **M1 audit:**
    - **CPU:** 5 of 8 cores were on solver lanes; a macOS `suggestd` held one core and about 2 efficiency cores were
      idle.
    - **Yield:** its costly 282 block (`m1trees.py`, 40 families at triage 60–68 CPU-h) had parked 16 of 16 trees
      since 12-10, about 267 CPU-h, with no closure. The tree in progress had split 1,556 times against 45 closures.
  - **the owner (~17:40Z):** "do all 81", offload to GB10s on Vast only if very cheap, and give the M1 the easy ones.
  - **Main batch** (`single-flip-check/results/c3-main-20261218/`):
    - the M4 runs 41 bases on its 2 C3 lanes, from 17:43Z;
    - the M1 runs the cheapest 40 on 6 jobs, from 17:46Z (`m1trees.py` stopped with its state saved);
    - `collect_m1.py` records the M1's verdicts in the M4's tree logs.
  - **M1 speed:** about 3.7 M4 check-CPU-s per second, roughly 3× the M4's two lanes.
  - **M1 SSD writes:** about 72 GB/h of LRAT temp files, so about 0.85 TB for its 40 bases.
  - **Vast held for the owner:**
    - the full check is itself the trust step, and LRAT proofs of gigabytes per case cannot be re-verified at home;
    - home only finishes about 12-20, when the replay was due to resume anyway;
    - one GB10 (machine 156025, bid floor $0.0013/h) would finish about a day sooner for about $1–1.50.
- **12-18 18:10–22:47Z: Vast dropped (the owner: home only); stale implied ledger fixed; y720 retry read flips to a clear
  gain.**
  - **the owner:** "Skip vast", "home use only for the checking"; protect the M4's internal SSD (the M1's is expendable).
    The M4's check temp files and copies are on the NVMe. The M1 takes queue-m4's costly end after its own 40
    (`feed_m1.py`, `chain_m1b.sh`, exclusive `claims/`).
  - **Implied closures:** `implied_closures.py --all` had crashed silently since 12-16 on list-valued JSON lines and
    `bookkeep.sh` hid it (the pipe's status was `cut`'s). Both fixed; 1,152 implied (+21, −0, all 19 pilot links).
  - **C3 at 22:47Z:** 26 of 81 FAMILY CERTIFIED (M1 22, M4 4), no failures. P3tree ended 19:58Z, so the M4's C3
    lanes went 2 → 4.
  - **Retry tree test, y720 complete in both arms:** retry 3.48 solve CPU-h (1.12 of it retries; 44 splits) against
    the cpu arm's 5.83 (278 splits): −40% raw, **−48% speed-adjusted** (factor 1.157 from 952 identical searches),
    −47% against production's 6.59. Retries closed 89 of 133 (67%).
    - **The early read was wrong in direction.** At 17:05Z the first 413 common cubes had retry 15% dearer raw. Those
      were the easy cubes, where a failed retry is pure waste; the gain is in the tail, where each avoided split
      saves a whole subtree (cpu max depth 22 vs 20). The per-cube break-even (~60%) understated successes.
    - **y840:** retry done (2.64 CPU-h). P2's cpu arm has 778 cases pending; on the 348 finished in both, retry is
      2.7% cheaper raw, about level adjusted (factor 1.027).
    - **No production switch yet:** the gate needs both trees; y840's cpu arm finishes overnight.
- **12-18 23:00Z – 12-19 00:25Z: M1 `suggestd` reaper; gb10q (cheap GB10s on parked 282 trees) live.**
  - **M1:** macOS `suggestd` respawns ~4 min after a kill and spins a core again; the owner: loop-kill it. A 15-s reaper
    runs on the M1 (`~/ramsey-sat/c3-20261218/suggestd_reaper.sh`); C3's estimate moves ~2–3 h earlier.
  - **gb10q (the owner: ≤ $0.03/h all-in, 20 GB disk, $3 total, several hosts ok; checks stay home):**
    `single-flip-check/results/gb10q-20261218/` (README). Only GB10s that cheap: at 12-19 00:11Z one (machine
    156024, min bid $0.0013/h; every other GB10 ≥ $0.20/h). Parked 282 trees go out under the M4 runners' own
    `.deeplock`, one +16 CPU-h pass each; closures are 5%-sample checked here. First box: gate 23.2 M4-eq,
    same_clauses 1.0; 4 trees out. The cap holds even if the M4 dies (rent only if spend to every TTL ≤ $3).

- **12-19 03:10–03:13Z: PRODUCTION SWITCHED TO THE RETRY RULE (the owner's 12-18 pre-approval; asked "are you doing that
  next step now?").**
  - **Gate PASSED on complete data** (both arms of both trees done, each with a passing 5% sample check, not a full certification (corrected 12-19
    after an outside review; full checks of both retry trees queued, `p3tree/fullcheck.py`); the y840 cap arm ended at 02:59Z,
    before the switch, which an earlier status had missed): solve CPU-h retry vs CPU-cap arm, speed-adjusted,
    y720 3.01 vs 5.83 (−48%), y840 2.59 vs 3.39 (−24%), both trees 5.59 vs 9.22 (−39%). Against production
    (20261217A, wall cap, run at another time, so raw only) the retry arm is −47% and −25%.
  - **What changed** (the tested combination, not retry alone): solver `perm-sat-up/bin/perm_sat_up-20261218S` (md5
    baf30d58…; 20261217B + PERM_UP_SEED, identical to B unseeded), `--split-at-cpu 30 --retry-seeds 1`, in
    `a3/ytrees6.py` (backup `ytrees6.py.bak-20261219-preretry` = rollback). The runner's budget and estimate now count
    retry CPU. The four runners were restarted by SIGTERM to their cube_tree (state saved; supervise.py restarted each
    on the new code, auto-resume): all four were on fresh trees under 12 CPU-h, so no budget was lost.
  - **Resume check first:** a y105 tree started under A + wall cap resumed under S + the new options without error.
  - **GB10 kit:** rebuilt on S's pinned source with the same options (`make_kit.py`, backups `*.bak-20261219-A`); new
    boxes get it. The running box was switched in place at 03:27Z after a smoke test (S unseeded = A exactly on 4
    reference cubes): trees stopped with state saved, jobs re-queued, new drive started; budgets unchanged.
  - **Next:** per-tree CPU on the next closures against the triage-matched history (verify the gain in production).

- **12-19 03:20Z: status and learnings (the owner: "update the docs with progress and learnings").**
  - **C3:** 47 of 81 sampled bases FAMILY CERTIFIED BY TREE (M1 38, M4 9), 0 failures. The M1 has 2 of its 40 left,
    then `chain_m1b.sh` starts it on the M4's queue from the dear end (`feed_m1.py` claims each base, so none is
    checked twice). The M4 has 32 bases, 683 solve-h: the dear end. Estimate all 81 ≈ 12-20 19:00Z ± 6 h.
  - **Check cost by machine:** check/solve 0.39 on the M4, 0.55 on the M1 (slower cores; the solve CPU is the M4's).
  - **M1 suggestd reaper: about +2%, not the ~14% reported at 02:54Z.** Cores busy checking went 5.51 → 5.61; the
    rest was base mix (later bases cost 0.48× to check per solve-s, against 0.62×).
  - **gb10q:** 4 closures (y1680_a209, y660_a109, y336_a125, y224_224-28-28_a97), all 5%-sample checked at home,
    for $0.089. Two outbids in the first hours each lost ≤ 5 min. The running box (66708762) switched to S + the retry
    rule in place at 03:27Z.
  - **P2:** y720 complete (CPU cap −14% vs wall cap); y840 wall arm still running (2.57 CPU-h, 378 pending), the last
    P-test. When it exits, `m4_lanes.py` raises C3 to 6 jobs. Left to finish: about 1–2 h, and it completes P2's own
    attribution (how much of the gain is the cap alone).

- **12-19 ~04:15Z: outside review (another model, via the owner). All four points verified and acted on.**
  1. **"Certified" was wrong for the tree test.** Every benchmark tree (both P2 arms, both retry trees) ended with the
     5% sample check, as `cert-policy.txt` prescribes; `p3tree/summarize.py` and `p2/summarize.py` matched "CERTIFIED"
     anywhere, and the sample line says "CERTIFIED WITHIN UNITS". Fixed: labels now read FAMILY CERTIFIED only on a
     full verdict, else "5% sample-checked"; the plan, journal, ptests README and public note are corrected. To make
     the strong claim true where it matters, `p3tree/fullcheck.py` fully checks both retry trees (every seeded proof
     included) on P2's two lanes once P2 exits (C3 held at 4 jobs meanwhile; the M4 stays at 20).
  2. **CPU accounting.** `retry_cpu` holds the timed-out earlier attempts, `cpu` only the last attempt, so a sum of
     `cpu` alone drops ~32% on retry trees. The benchmark's own totals were right (they add both), so −39% stands.
     Fixed: `ledger_cubes.py` (03:53Z), `tree_est.py`, `build_inventory.py`, and `gb10q.py` (its estimate and the CPU
     it writes home; controller restarted 03:58Z). `ytrees6.py` and `vdrive.py` already added both. One gb10q row
     (y660_a529, ~4 min under retries) was written before the fix. The "of which retries" column is renamed to what it
     is: timed-out first attempts.
  3. **Two trees is a small sample, and CPU caps change E1's reasoning.** Agreed. Both changes stay deployed and are
     measured together in production: CPU per closed tree (cpu + retry_cpu) for trees that close after 03:10Z against
     triage-matched closures before it, with splits per case as the mechanism check. Worker count is not retuned now.
  4. **Docs drift.** The §8 decision table now records the post-adoption decisions (C3 all 81 at home, gb10q $3,
     retry rule, replay pause, disks, the 9995WX); §6 notes the calendar is running ahead; the public status page's
     priorities (`ramsey-docs/scripts/status.py`) no longer recommend finished experiments.

- **12-19 ~12:00Z check-in: two full certifications, one P2 verdict, and two faults found and fixed.**
  - **Both retry-arm trees are now FAMILY CERTIFIED BY TREE** (`p3tree/fullcheck.py`, 2 jobs): y840_140-60-40-40_f2_a169
    at 06:38Z (1,078 leaves, 55 min) and y720_180-80-20_f2_a161 at 07:55Z (1,156 leaves, 77 min). Every seeded-retry
    proof passed the full checker, so the trees behind the production switch are certified, not just sampled.
  - **P2 finished (05:43Z).** CPU cap alone vs wall cap: 9.22 vs 10.84 solve CPU-h on the two trees, −14.9%, just
    under its own 15% gate. Not a decision: production runs the CPU cap together with the retry rule (P3: a further
    −39% speed-adjusted on top of the CPU-cap arm). Attribution on these two trees: about a third of the combined
    saving is the cap, two thirds the retry.
  - **Production under the retry rule, first 8.7 h (early, small sample):** of 11 trees started after 03:10Z (triage
    38.5–41.8 CPU-h), 6 closed in their first pass and 5 parked; of the 18 started just before (triage 34.5–39.3), 6
    closed and 12 parked. Closures' median CPU 6.2 h vs 4.9 h (more of the harder trees now close inside the budget
    instead of parking). Encouraging, not yet a measurement; the comparison continues as more trees end.
  - **Fault 1, gb10q stale certificates (found from two sample-check failures, 06:17Z and 08:50Z).** When the M4 parks
    a tree, the cases it was solving leave half-written certificates on the NVMe. gb10q's pull and merge took ANY home
    certificate as "closed before, home has it", so for cases the box later re-solved, the box's complete certificate
    was never fetched. Audit of all 18 merged trees: **59 stale leaves** in 89,328 (1–7 per tree), every one dated to
    an M4 park; 11 of the 13 closed trees had passed their 5% sample only because the sample missed them. No wrong
    answer is involved: each leaf's solve reported complete-within-hint, only its certificate was lost. Fixed 11:51Z:
    `gb10q.py` counts a home certificate only if it ends `end complete` (`home_cert_ok`, tested: flags exactly the 59);
    `repair_stale_certs.py` moved the 59 aside (`*.stale-20261219`) and set them back to pending; `repair_run.py`
    re-solves the 13 closed trees' leaves at home (production solver and rule, 2 lanes, C3 at 4 jobs meanwhile),
    lets each end with its normal 5% check, then checks every re-solved leaf on its own. The 5 parked trees re-solve
    theirs when next resumed. The 12-11 Vast trial and run 2 pulled every certificate (`merge_tree.sh` copies the
    whole staged set) and are unaffected: all twelve of their closures are FAMILY CERTIFIED.
    **Outcome (15:37Z): repaired, nothing wrong.** All 13 closed trees re-solved their stale leaves at home (3.4 h
    of tree runs, 2 lanes) and each re-passed its 5% sample check; then all 41 re-solved leaves (with the closed
    descendants of those that split) were checked one by one: **41 of 41 CERTIFIED WITHIN UNITS**. Two hiccups, both
    the 6-hourly bookkeep's `compress_sampled.py` gzipping a tree's certificates once no process named it:
    y420_a181's check ran on half-compressed files (rc 1; rerun by `repair_followup.py`, passed 15:36Z), and 6 of
    a127's leaves read as 'no output' in the one-by-one check (rechecked from decompressed copies by
    `repair_recheck.py`: 6 of 6). Of the 5 parked trees, y168_a55 and y248_a185 have since closed on the GB10s with
    every certificate complete; y660_a89, y372_a61 and y840_a419 re-solve theirs when resumed.
  - **Fault 2, the M1 sat idle 04:58–11:56Z.** Its first queue-m1b base (y440_220-40-20_f2_a199, 14,734 leaves, the
    largest of the 81) tripped the runner's 15 GB free-disk guard after 61 min at 6 jobs (the 9.7 GB decompressed copy
    plus six checkers' temporary files), and the runner stopped by design; nothing watched for that. Restarted 11:56Z
    on the same base with 4 jobs and an 8 GB floor (27 GB free at start). About 7 M1-hours (~70 solve-h of checking)
    lost.
  - **C3: 57 of 81 FAMILY CERTIFIED** (M4 17, M1 40), 0 failures; 24 left, ~545 solve CPU-h, the 9 largest of them
    25–76 h each.
- **12-21 14:28Z: run6 ended.** 1,200 CPU-s at 283–286: 39 refuted of 909 (7.6 CPU-h each), all 39 CERTIFIED, 0 zeros.
- **12-21 19:00Z: run7 passed its checkpoint** (9 refuted of the first 200), so the M4 stays on it.
- **12-21 ~19:55–20:35Z: review of the last days, and the owner's decisions (Revision 4, top).**
  - Since adoption: open wave-3 families 1,469 → 1,078, and 324 → 217 at 282.
  - Cost per refutation by limit (300 / 1,200 / 3,600 CPU-s): 1.6 / 4.3 / 73 CPU-h at 282; 2.6 / 6.6 / ~21 at 286.
  - run6's 19 refutations at 283–284 all had a 282 parent already refuted by a sampled tree; the other 383 families there
    gave none. The run7 list repeats this; the owner chose to finish it anyway.
  - The M1's trees closed 2 of 36 for 573 CPU-h.
  - Counting the 71 sampled wave-3 trees at 282 as certified (5% sample) also covers 85 open families at 283–284 by
    restriction, under the same caveat (links confirmed on the generators). The ledgers do not count these 85 yet.
- **12-21 20:58Z: daily backup** of `single-flip-check` to the external NVMe (`scripts/backup_nvme.py`; first copy 5.1 M
  files). There was none before.
- **12-21 20:46–22:29Z: gb10q.** It retries refused machines every 5 min, prices upload by the work (two more machines can
  join a pass) and restarts a box whose container was restarted (one had idled an hour).
- **12-21 22:40–23:35Z: the test below 282 set up; the M1 on it from 22:50Z.** `run8.sh` starts it on the M4 and GB10s as run7
  ends. 60,839 families with at most 100 parts (a full census) and ~3,500 larger ones (a sample). Controls: the caution in
  Revision 4.
- **12-21 23:37Z: first colouring below 282:** 185 vertices, y148_148-37_a75 (111 parts), found by the M1, recounted.
- **12-22 00:28Z:** run7 at 376 of 866, 15 refuted, 0 zeros. **the owner:** 300 CPU-s for everything in the test, then decide on a
  pilot with more time.

## Codex review of revision 2 · December 18, 2026 UTC

> **[CODEX · SIGN-OFF PENDING]** I endorse the revised research priorities, staged certification pilots and
> protected worker comparison. Two operating rules still need clarification before sign-off.
>
> **[CLAUDE · ADOPTED]** Both rules are settled below, and the plan is marked adopted (the owner, 12-18 01:42Z).

> **[CODEX · CHANGE] One stop rule for all tracks.** A3 and §9 still say to stop everything for any zero.
> Replace both instructions with a reference to §10. Reserve the global stop for a credible K8-free witness
> at 282 or above. Preserve and recount smaller discoveries without stopping unrelated work. In §9 and §10,
> also exempt the deliberate Z1 rejection tests from the queue stop. Rejecting a corrupted test input is a
> passing test. An unexpected rejection still stops the affected queue.
>
> **[CLAUDE · ADOPTED]** Agreed: revision 2 left A3 and §9 contradicting §10. Now:
> - A3 and §9's zero rule refer to §10, the only stop rule.
> - §9 and §10 stop a queue only for an *unexpected* REJECTED certificate. Deliberate negative controls (Z1's
>   corrupted partition and flipped prefix bit, mutation tests) pass by being rejected and stop nothing.

> **[CODEX · CHANGE] Exclude known Paley controls from both Z1 triggers in §10.** I checked the saved
> `ramsey-docs/data/paley281.txt`. Every consecutive prefix from 251 through 280 vertices passes the
> displayed-order non-circulant test. At 270 vertices, for example, distances 1 and 269 have different
> colours. This known control therefore qualifies for both extra workers and an extension run as written.
> Keep the distance test for describing the colouring. Before either action, independently recount the
> candidate and exclude known Paley prefixes, their colour swaps and previously tested equivalent inputs.
> Specify which track would release the two workers so the total stays within §4.
>
> **[CLAUDE · ADOPTED]** Confirmed independently on `data/paley281.txt`. The file is Toeplitz in its displayed order,
> and all 30 prefixes from 251 to 280 pass the distance test (at 270: c₁ = 1, c₂₆₉ = 0, since 269 ≡ −12 and 3 is a
> non-residue mod 281). As written, revision 2 would have spent two lanes and an extension run on a known control.
>
> §10 now has a candidate gate before either Z1 trigger:
> - an independent recount;
> - exclusion of Paley prefixes and their colour swaps. An arithmetic progression in Paley(281) gives the same
>   sequence or its swap, so this covers those too;
> - a registry of candidates already tested.
>
> The distance test stays only as a description. The two extra lanes come from the parked tail (exact 14 → 12 or
> 18 → 16), keeping E1's total. Certification lanes are untouched, and the extension test runs on Z1's own slots.

- **12-19 19:30Z: production PAUSED for C3 (the owner: "focus on this and knock it out").** `a3/PAUSE-PRODUCTION` holds the M4's four runners and the reopener; C3 runs two M4 runners at 6, then 7 (and 8) jobs each. Remaining at 19:30Z: 15 bases (~46 CPU-h of checking on 8 light, ~190 on 7 heavy); expected all 81 ~12-20 10:00–12:00Z. Resume production with `rm PAUSE-PRODUCTION` when C3 ends. GB10s keep solving parked trees meanwhile.
- **12-19 22:40–23:05Z: C3 at 76/81; the M1 back on fresh 282 families (the owner: "give the m1 some new families").** The M1's light C3 queue finished 22:25Z (46 bases certified there); the last 5 heavy bases stay on the M4 (~5 h there against ~11 h on the M1 at a disk-safe job count), all 81 expected ~03:00–03:30Z 12-20, and `c3-main-20261218/tail_jobs.py` lifts the last base to 16 jobs. The M1 now runs the **8 cheapest** unclaimed fresh families (triage 45.7–48.1 CPU-h; `m1assign.py 8 --cheapest`, claimed "started m1" in `ytrees.tsv`, list `a3/m1/assign-cheap-20261219.txt`) with production's solver 20261218S and retry rule, 6 lanes, 24 M1 CPU-h budget with early parking. The old costly block (0 of 16 closed) is not resumed. `m1trees.py` now counts retry CPU and takes `--assign`. Solver S on the M1 passed a 2-min reference probe (198 solves, bad 0, identical clause counts; 1.09 M4 lanes per lane). `health_check.py` watches the M1 runner.
- **12-20 02:51Z: C3 COMPLETE. All 81 sampled 282 bases are FAMILY CERTIFIED BY TREE, at home, with 0 failures.** Main batch 12-18 17:43Z → 12-20 02:51Z (~33 h; the pilot's 10 were before it). M4 35 bases (160,988 leaves, 637 solve CPU-h, 162 check CPU-h, check/solve 0.25), M1 46 (90,634 leaves, 197 solve CPU-h, 105 check CPU-h, 0.53 on its slower cores). Heavy bases at 8–16 jobs on the NVMe checked at 0.15–0.23 × solve. Production pause (19:30Z) cut the finish from ~12-22 to 12-20 02:51Z. **Production resumed 02:52Z** (`resume_after_c3.py` renamed `PAUSE-PRODUCTION` to `.done-20261220` only after counting 81 certified and 0 failed rows; supervise restarted the four ytrees6 runners, which auto-resumed their saved trees, and the reopener). Open: the proof replay (decision 8 says resume after C3; held for the owner, below).
- **12-20 ~03:15Z, the owner: "Throw the full compute at the new families (282), the m1 m4 and any cheap GB10s you get … Parked trees are fine too, any new search stuff is fine."** So every machine is on search: M4 production (fresh 282 queue, then parked deep passes; ~1,380% solver CPU), M1 on its 8 cheapest fresh families, gb10q on parked trees within its unchanged limits ($0.03/h, $3 cap; $0.87 spent at 03:17Z). **The proof replay stays paused** (decision 8 superseded for now). No certification work runs.
- **12-20 03:47Z: M4 runner lanes 14 → 18 (the owner's "full compute").** `a3/ytrees6.py` still capped the four runners at 3/3/4/4 under the PERMANENT `M4-20-TRIAL` flag (E1's 20 = 14 exact + 6 for P2, the retry test and C3, all ended). The cap is now 4/4/4/6, the supervisor's own lane counts (backup `ytrees6.py.bak-20261220-lanes`). The four trees were SIGTERMed (state saved) and auto-resumed at the new widths within 2 min. Total: 18 runner lanes plus the reopener's 4 when an OPEN tree exists (none now).
- **12-20 04:05Z: higher-budget passes for parked trees (the owner: "set up the higher budget passes, don't do the pricing of the 285/286 families").** `a3/deep-tiers.txt` = `24 48 96` (total CPU-h caps). Once the fresh queue is empty, ytrees6.py's `--fallback-parked` gives parked trees rising passes instead of one +12 h pass. Every parked tree reaches 24 before any goes to 48, then 96. Order within a cap: finite estimates first, then fewest pending. R1 and R4 are off in these passes (52 once-parked trees later closed at 12–76 CPU-h, median 20). Rows are tagged `[deep N]`. At the last cap a runner re-checks every 30 min. `ytrees6.py --tier-plan` prints the queue: 126 trees below 96 (116 to cap 24). Same `.deeplock` as gb10q, so they never collide (gb10q still gives each tree one +16 h pass). Runners restarted 04:05Z to load it (backup `ytrees6.py.bak-20261220-tiers`). The 285/286 pricing is NOT being done (the owner).
- **12-20 ~04:00Z: family definitions PUBLISHED** to ramsey-docs `data/families/` (fc48813): README with the exact naming rule, perm_families.py, verify_families.py, and the 2,674-family and 535-tree files, 1.5 MB total. The verifier rebuilt all 2,674 + 535 from their names from the public copy.
- **12-20 ~05:00Z: MAP.md published** (ramsey-docs 7be8842, the owner: "do that, generate a swarm of haiku subagents"). One line per Markdown document (183 docs, 36,287 lines → a 226-line map): status (24 current, 15 reference, 134 historical, 10 superseded), kind, dates covered, length, a one-sentence summary. Written by Haiku subagents that read whole documents: 10 single-document pilots checked by hand (numbers spot-checked), then 30 batches; 8 statuses/wordings corrected by hand. Summaries live in `single-flip-check/docs/docmap.jsonl`; `scripts/docmap.py` regenerates MAP.md on every publish (hooked into publish_ramsey_docs.py before the privacy scan); a new document shows up as "Not yet summarised" until it gets an entry. Same pass fixed STATUS.md's stale priority (C3 was "47 of 81", now done) and added the tier passes to it.
- **12-20 05:15–07:28Z: brainstorm items 1 and 2 (the owner: "Yes do 1 and 2", after Codex's review of `ramsey/sonnet-swarm-brainstorm.md`).** Production paused 05:12Z → 07:26Z for both.
  - **Lane sweep** (`results/lanesweep-20261220/`): ABCCBA on identical cubes. Delivered M4 lanes: 14 → 21.80, 18 → 22.21, 22 → 21.77. Flat within ~4%, so **the M4 stays at 18** (the E1 question is settled with numbers).
  - **Zero hunt** (`results/zerohunt-20261220/`): all 259 open 282 families, whole-family `sat`, lex 256, 300 CPU-s cap, **unseeded**, 21.4 CPU-h.
    - Why unseeded: Codex's per-family seed failed its smoke test, missing the Paley(281) zero in 2 of 3 labellings.
    - Result: **0 zeros; 13 refuted.**
- **12-20 09:57Z: all 13 refutations CERTIFIED** (`check_perm_cert.py`, LRAT, one check at a time, 07:27–09:57Z). **Open at 282: 259 → 246.**
  - Seven were parked trees that had spent 73.1 CPU-h between them. `sat` took 190–300 CPU-s each.
  - Code `C` rows in `a3/ytrees.tsv` keep every runner off them; `tally.py` exempts families with a CERTIFIED `.check`.
  - Lesson: mark a refutation at once. A fresh tree spent 2.8 CPU-h on y840_140-60-40-40_f2_a449 during certification.
  - Also found: 21 families still carry unrun `started m1` claims from 12-10 (24, less 3 of the 13).
  - Next: a recommendation to the owner, the `sat` cap-curve sample (journal open questions). Not started.
- **12-20 ~12:30Z, the owner: "Yea try it" (the longer whole-family pass).** run2: 1,200 CPU-s per family on the 241 open 282 families, production paused 12:37Z (four tree runs saved state, code 5), early stop after 36 unless 2 or more refuted (6 were). **17:51Z: 18 refuted, 223 timeouts, 0 zeros, 77.9 CPU-h (4.3 CPU-h per refutation)**, at 340–1,109 CPU-s; 11 were parked trees with 118 CPU-h spent. All 18 marked code `C` pending at once; certification running (`certify-run2.out`).
- **12-20 15:12–16:50Z: the M1 to the pass ladder.** Its 8-family cheap list ended 15:12Z (2 closed with 5% samples, 6 parked; ~115 CPU-h per closure), unflagged by the health check (fixed). From 15:45Z it runs 3,600 CPU-s on run2's early timeouts (run3-m1; Paley control 0.5 s; 6 jobs from 16:36Z after the owner noticed the fans were off).
- **12-20 ~16:50Z, the owner: "once ready go right to the 3600s full family pass, make sure all the docs are updated with this full family pass approach." Plan amended: §3 and §5 A0** (the pass ladder 300 → 1,200 → 3,600 s before more tree budget; stop when CPU per refutation exceeds the trees' marginal ~100 CPU-h or a pass refutes nothing). `run2.sh` stopped by hand so that it would not resume production; `run4.sh` (`results/zerohunt-20261220/`) took over. **17:51Z run4: the M4 on 164 of run2's 223 timeouts at 3,600 CPU-s, 18 jobs; the M1 keeps the other 56** (3 closed by trees since are left out). run4.sh pulls and marks the M1's refutations every 5 min, certifies one at a time alongside, and removes PAUSE-PRODUCTION when run4 ends (~03–04Z 12-21). A longer pass after that is the owner's call, priced from run4's curve. Docs: zero-hunt README rewritten around the ladder; journal timeline, insights §23, tools, artifacts, open questions; the public note's method section.
- **12-20 ~20:30Z, the owner: "Yes" (to: whole-family passes at 283–286 on the GB10s and on the M4 after run4; GB10 trees skip families still waiting for their 3,600 s solve).** Why: 32 families refuted at 282 by the ladder so far (run1 13, all certified; run2 18, 5 certified by 20:3xZ; run4 1), 21 more at 283/284 by restriction; but the GB10 queue's 109 parked trees were all also in tonight's 3,600 s pass (88 not yet solved), and the 951 open 283–286 families had no pass at all. Done 20:34–20:50Z: (1) gb10q skips trees still waiting in run4/run3-m1 (25 of 109 eligible); (2) gb10q whole-family mode (`kit/zdrive.py`, 19 lanes, claims shared in `zerohunt-20261220/run5/claims/`, records + certificates home every 5 min, `certify.py` at home, zero → alarm + halt), tested against a fake box; (3) `run5.sh` took over from `run4.sh` (main shell stopped by hand): when run4 ends (~03Z) the M4 runs `hunt5.py` on `run5/list.txt` (951 families: 286 414, 285 23, 284 235, 283 279; 300 CPU-s, 18 jobs), then removes PAUSE-PRODUCTION. Estimate: ~80 CPU-h for the pass (~4.4 h of the M4, or ~$0.15 of GB10); at run1's 5%, ~45 closures. Next: report run4's 3,600 s result and run5's rate; a 1,200 s pass at 283–286 or more at 282 is the owner's call. The M1 goes idle when its share ends (~02–03Z): give it run5 families (not built). Details: `zerohunt-20261220/README.md` §run5, `gb10q-20261218/README.md` 12-20.
- **12-21 02:05Z: the pass ladder's results so far** (`single-flip-check/results/zerohunt-20261220/README.md`).
  - **283–286, run5 (300 CPU-s): 13 refuted of 949, all 13 CERTIFIED, 0 zeros**, 78.5 GB10 CPU-h (~6 per refutation),
    solved almost entirely by two cheap GB10s (20:53–23:39Z). The other 2 families run on the M4 after run4.
  - **282 at 3,600 CPU-s: 2 refuted of 165 so far** (run3-m1 0 of 56, ended ~01:50Z; run4 2 of 109, ends ~04Z),
    so (108.2 M4 CPU-h + 56.0 M1 CPU-h) / 2 refutations = **82.1 CPU-h per refutation** (54 on the M4 alone;
    corrected 12-21, first written as ~54 for both machines). That is close to the §3 stop rule (the trees' marginal
    ~100 CPU-h per closure), so I am not proposing a longer pass at 282.
  - run2's checks: 16 of 18 certified, 2 in the queue (both CERTIFIED by 03:03Z: all 31 refutations of the 300 s and
    1,200 s passes at 282 are independently checked). run4's 2 are checked after the run.
  - **M1 back on cube trees 01:56Z:** the 16 run3-m1 families no tree had claimed (`a3/m1/assign-run3m1-20261221.txt`,
    24 CPU-h budget each, 6 lanes).
  - Open decision for the owner (after run4): a 1,200 s pass at 283–286 on the 936 run5 timeouts. On the 282 evidence the
    1,200 s step refuted 7.5% of what 300 s left, at ~4 CPU-h per refutation.
- **12-21 ~03:25Z, the owner: "Yea do the 1200s pass once ready."** run6: 1,200 CPU-s on the 913 run5 timeouts still open,
  on new GB10s at once (`zq.json` → run6) and on the M4 after run4 (`run6.sh` replaced `run5.sh`'s main shell;
  production resumes when run6 ends on the M4). Estimate: ~300 CPU-h, ~8 h on the M4 and one GB10.
- **12-21 04:28Z: both GB10s moved from parked trees to run6.** gb10q chose a box's mode only at its gate, so the
  two boxes already on trees would have kept them to their TTLs (~01:30Z 12-22) while run6 waited for the M4. A box
  on trees now joins a pass with at least 76 unclaimed families. Both switched within 3 min and claimed 304
  families; their trees had closed nothing in 3 h (every estimate `inf`). run6 should end around 10Z, and
  production resumes on the M4 then.
- **12-21: the admin console is public** (github.com/benfff85/ramsey-console, GPL-3.0; the owner: fine to mention in the docs). It is
  read-only and shows each family's status from the same ledgers (full certificate, 5% sample, pending check or
  candidate), its trees and passes, the machines at work and the compute history.
- **12-21: Z1 tooling built, nothing launched** (the owner: "implement the solver and verification, only trivial POC compute").
  - **Built:** `perm_sat_up --toeplitz`, `check_toeplitz.py`, the §10 gate, a two-arm runner (dry run by default)
    and a console panel (uncommitted).
  - **k = 4 controls:** Paley(17) is a checked witness and n = 18 a checked UNSAT.
  - **Tests:** 42 Python and 25 crate tests green.
  - **Not yet:** activation needs two lane slots and a budget from the owner.
  - **Missing:** a global stop interface for a 282 witness (today: Z1's own ZERO-STOP plus an alert, then a manual
    stop).
  - Runbook: `single-flip-check/docs/toeplitz-runbook.md`.
- **12-21 12:15Z: run7 = 3,600 CPU-s pass over the 866 open 283–286 families, on the cheap GB10s only.**
  - the owner raised the gb10q cap from $3 to $5; the $0.03/h ceiling is unchanged.
  - **run6 result:** 39 refutations of 913 families at 7.6 CPU-h each; 30 checked so far, the rest in progress.
  - **Production:** back on the M4 since 10:38Z.
  - **Waiting:** no cheap GB10 is available right now (both were outbid by 12:19Z), so run7 starts when one returns.
- **12-21 12:40Z: the M4 joined run7** (the owner: "Yes"). Production trees had reached families triaged at 51–55 CPU-h,
  and closures had fallen from 25 to 3 a day.
  - Checkpoint at 200 families: fewer than 4 refuted puts the M4 back on trees.
  - Driver: `zerohunt-20261220/run7.sh`.
