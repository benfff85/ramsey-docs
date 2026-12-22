# R(8,8) thirty-day plan history and progress log

> **Superseded** by [Plans, 2026](../plans/README.md) · 2026-11-11 to 2026-12-14 · [Working notes, 2026](README.md) · [Home](../../README.md)
>
> **In short:** Progress log of R(8,8) plans v2-v5: ladders and Mathon infinity pairs reached K246, a dead-basin guard was added, and 282 cube-tree closures ran; v5 replaced v4 on 12-06.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

**CURRENT PLAN (2026-12-05): v4, [`single-flip-check/docs/2026-12-05-plan-v4.md`](../plans/2026-12-05-plan-v4.md), 12-06 → 2027-01-04.** v3 is superseded (header note added).
- **Why:** the capacity analysis (11-30) says c204 + extras cannot reach 282, so ladders are a background record chase (stop rule 12-20).
- **Track N (primary):** D(A) is (8,8)-good iff every descendant of A's two-graph is (7,7)-good (journal [`03-insights.md`](../../journal/03-insights.md) §8). Build a native per-orbit descendant propagator (K7/I7 on 140 vertices). Gate 1 (12-10): it must FIND Mathon's 220 (d109i; the D-level encoding timed out at 2 h). Then settle d141, groups 5/7/9/11 of order 140 + ∞, d141i, and twisted families. N1b: the 2^24 Kronecker sub-family of d141 (χ47·χ3 off the axes).
- **12-06 status:** N1 was replaced by lex-leader symmetry breaking (`PERM_UP_LEX`, perm_sat_up `-20261206N`), and Gate 1's calibration PASSED: lex found Mathon's 220. 10 of the 11 order-140 groups + ∞ are closed (group 5 open); groups 2, 3, 9 and 11 are certified. Lex is NOT uniformly faster (d140i: 4,182 s plain, >4 h lex), so run key families both ways. N3 started early: `dcirc/dsemi.py` (R orbits of Z_N + ∞, tested, known answers inside); Z70×2+∞ and Z47×3 at 282 are running with `PERM_UP_LEX_MAX=256` (a 4,096 cap gives 5–8M lex clauses).
- **Track C2:** exact circulants. Calibrate on Z281 (recover Paley, enumerate all zeros), then multiplier sub-families 240–300 and full families 282–300.
- **the owner's open decisions:** share the note? Kuznetsov email. (M2: answered 2026-12-06, hold off; plan on the M4 and M1 only.)
- **M1: answered 2026-12-06** ("If the m1 isn't being utilized throw some work at it", then "Proceed with the recommendation").
  It was busy (8 ladder slots), so the split since 23:36Z is 3 lanes of the largest long282 families (282–286, 2 h lex each)
  beside 5 ladder slots (G2, I1 and F1 `"off"` in slots-m1.json). It runs from `~/ramsey-sat/lexkit/` (the M4's binary, md5
  f1ed03e0; controls in selftest/). The M4 mirrors its results to `results/long282/m1/`. Memory (8 GB) caps it at about 3 lanes.
- **12-05 quick nulls** ([`results/quick-checks/`](../../experiments/symmetry-screens/quick-checks.md)): Cayley sum graphs (0.74M–3.4M K8), and mono-K7 count as a capacity predictor (n246 has 7.1M K7 > P281's 6.0M).

Plan file: [`single-flip-check/docs/2026-11-11-thirty-day-plan.md`](../plans/2026-11-11-plan-v2.md) (v2, proposed to the owner 2026-11-11; check whether he approved or changed it before executing beyond Track 0). Probe scripts and data: [`single-flip-check/results/plan-probes-20261111/`](../../experiments/symmetry-screens/plan-probes-2026-11-11.md).

Measured 2026-11-11, all new:
- Seed softness (forbidden cliques created per edge flip): Paley(281) 784 for every edge; Mathon 220 colouring 126 for all but one; Cremer's seed K342 (8,10) and a K8-free circulant of order 170 are soft (10-14 edge classes flip for free, medians 6-41). Rigid islands vs soft families.
- Finder reach on plain circulants with known answers (Kuznetsov's counts: 5,177 K8-free at order 196, 1,453 at 203, 1 at 206, none 207-219, 130 at 220): perm_sat_multi finds a zero at 150 (1.6 s) and 170 (27 s), times out at 186/203/206; orbit_count_tabu finds zeros at 170, not at 196. A screen timeout is a real blind spot.
- Never screened: plain circulants of order 282-300 (m 141-150) and circulant classes with 100 < m <= 150; transitive non-Cayley groups (primitive actions on 285, 286, 297, 300 points found in GAP's library).
- Dead: (8,9) K328 cut to 282 (30.6M K8s); ladder from the 220 colouring.

Tracks: 0 finish sym-sub; 1 known-answer benchmark + `cyclic_ladder`; 2 solver (perm_sat_st, phase hints from tabu, lazy symmetry via cadical-sys external propagator), gate 2026-11-24; 3 island hunting (primitive groups, coset actions, theorem "no automorphism of prime order p >= 149"); 4 `repair` engine (Cremer algorithm 1) with controls before any R(8,8) run; 5 theorem-1 second pass + write-up.

Progress 2026-11-11 (day 1), all in `single-flip-check/`:
- Sym-sub run 1 fired its first ZEROS line (M1 batch b0692): both are Paley(281) AT ORDER 281, not a 282 witness. Parent `c281_1_53_m70` contains Paley and had timed out 4 times (to 300 s); sub-families found it in 0.04 s. Verified; write-up [`results/cayley-families/sym-sub/paley281-control-20261111/`](../../experiments/symmetry-screens/paley-control.md). M1 watcher is now `.tmp/watchers/wait-m1-symsub3.sh` (skips that one line). Run-1 parents by order: 28,421 of 29,003 are order 288.
- Track 3a DONE: primitive groups of degree 282-400 (`scripts/gap_primitive_families.g`, [`results/primitive-families/README.md`](../../experiments/symmetry-screens/primitive-groups.md)): 448 families, 445 CERTIFIED 0 zeros, 3 timeouts = known affine Cayley timeouts; all 142 non-affine closed. Degree-281 control found Paley in exactly the 9 of 12 families predicted.
- Track 3b: `scripts/gap_coset_families.g` (groups of order n*s, s=2..7, core-free H, symmetries from Aut(G)_H); 4,304 families with m <= 100 for n=282-300 except 288 ([`results/coset-families/`](../../experiments/symmetry-screens/coset-families.md)); m <= 60 screen launched 06:21Z (watcher `.tmp/watchers/wait-coset-m60.sh`). At degree 282 every coset family has m >= 71. Order 288 (225k groups) not exported.
- `scripts/gap_almost_simple_families.g`: transitive actions of almost simple groups (e.g. PSL(2,19) on 285 cosets of A4); export for degree 282-400 running in [`results/almost-simple-families/`](../../experiments/symmetry-screens/almost-simple-groups.md).
- Track 2c built: `perm-sat-up/` (separate crate, cadical-sys 0.8, external propagator, clique checks on partial assignments; 7 unit tests, mutation-tested; same args/cert format as perm_sat). Paley-ladder calibration: clauses needed grow about x1.27-1.31 per part (m=10: 88, 14: 472, 20: 1,648, 28: 11,378), so the m=70 needle needs ~1e8-1e9 clauses: no constant-factor lever cracks it. PERM_UP_SHRINK=0 is 3x faster than shrink on at m=28.
- `perm_families.with_syms` passes names starting with `g` through (test added).
- **perm_sat_up benchmark 06:25-06:34Z (12 order-288 families drawn from t300c, same load, best config `PERM_UP_SHRINK=0 PERM_UP_IMAGES=none`, binary `perm-sat-up/target-b/release/perm-sat-up`): about 10x faster than perm_sat_multi K=4.** Fast set 18.5/14.3/39.3/23.4 s -> 3.4/1.3/1.2/7.2 s; mid (recorded 114-147 s) -> 2.8-13.6 s; slow (recorded 241-300 s) -> 17-33 s; first of 8 timeouts still a timeout at 300 s. Certificates pass check_perm_cert.py. Profile on a hard family: 74% CaDiCaL propagate. The m=70 Paley needle is NOT cracked (300 s, and perm_sat K=1 at 1,800 s: 2,449 iterations, no zero).
- **0 of 8 of the 300 s timeouts convert with perm_sat_up; do NOT rerun the 29k parents with it.** But on sub-families (batch b0370) it used 2.8x less time and completed 46 of 65 timeouts, so from 2026-11-11 16:40Z the M4's remaining 252 sym-sub batches (b0387-b0626 + the M1's unstarted b0714-b0725) run with `perm-sat-up/bin/perm_sat_up-20261111b` (md5 ece1a1e0..., pinned copy; never run jobs from perm-sat-up/target), claim dir `run1/claims-up`, logs run-symsub-m4c/m4d.log, watcher `.tmp/watchers/wait-m4-symsub-up2.sh`. First chain refused on a race at 12:06Z and the M4 sat idle 4.5 h.
- M1 is OUT: macOS update staging took its disk to 7-8 GB; its runner/reaper were stopped; b0627-b0713 copied back and merged (md5 + regen check 87/87). Tally at 11:20Z: 12,052 covered, 6,767 partial, 10,183 pending, 14,206 sub-family timeouts (rerun those with perm_sat_up later).
- **Track 3d result, no computation (results/automorphism-theorem/README.md, scripts/automorphism_cases.py, 10 tests): a K8-free K282 colouring has no automorphism of prime order 97 or 149-241 and no module of size 28-247**, from DS1.18 Table Ib bounds (needs R(5,8) <= 193). Primes 251-281 reduce to (6,7)/(6,8)/(7,7)/(7,8) circulants with 125-140 parts: time out. perm_sat_up takes k = "s,t"; checker scripts/check_perm_cert_st.py (6 tests).
- Coset m <= 60: 1,920 of 1,962 certified, 0 zeros (42 time out at 300 s); m 61-100 (2,342) running via results/coset-families/run-up.sh, mostly timing out. Almost simple: all 213 groups, 382 families, 379 certified, 0 zeros.
- Docs brought up to date 2026-11-11 19:25Z (screen doc, plan progress log, READMEs in results/{coset,almost-simple,primitive}-families, automorphism-theorem, perm-sat-up). Tally then: 14,083 covered, 7,016 partial, 7,903 pending; new-solver runners do ~20 batches/h. the owner's decisions that day: campaign 17 RETIRED (stage 7047915 INACTIVE), 554 MB dirs deleted, no Vast spend ([[no-vast-spend]]). Still open for the owner: emailing Kuznetsov, sharing the write-up. Campaigns 10 and 3 still have ACTIVE stages (left alone).

Track 4 (repair engine, `single-flip-check/src/bin/repair.rs`, [`results/repair/README.md`](../../experiments/ladder-k246/repair-ladder.md)), as of 2026-11-22 ~04:30Z: controls pass; vertex ladders from the 202 colourings reached **K242** 2026-11-22 ~04:25Z (K241 ~22:31Z; K240 ~20:07Z; K239 at ~14:23Z) (three counters, not Paley; `results/repair/ladder-seeds/n239.txt`; K238 at ~13:46Z, K239 13 min after the drift/descent/rebuild end-game went into the ladder). Rungs 234-237 were won by re-polish + exact descent (`repair --descend`: per conflict, CaDiCaL on its edges + one whole row). At 238 polishes left deep states (6-8 conflicts, every conflict-edge flip creates 23+ K8s, small exact windows UNSAT in seconds) unchanged; **drift** (`repair --drift N`: N random free flips keeping the conflict set, 20k-100k, then repair) took 6 -> 4 -> 2 and descent 2 -> 0 (584 s). Also: a state whose conflicts all pass through one vertex can be finished by deleting it and `--extend-sat` (SAT in 104 s on a prepared 237). `repair --rebuild S` (exact whole-row rebuild of each conflict vertex) took the same 2-state to 0 in one row (875 s): second K238 `ladder-seeds/n238-b.txt`. `repair_ladder.py --polish-drift N --rebuild-max C` added (10 tests). Second K239 `ladder-seeds/n239-b.txt` (~17:12Z, other lineage). **Rung 240 (2026-11-21 ~15:00-19:20Z): all 5 ladders stopped, 80 tries, best 22 (vs 12 at 239), end-game never ran because --polish-max was 20; start conflicts don't predict end (rho 0.26), so --pick is no lever.** Added `--endgame STATE` (12 ladder tests); from ~19:25Z L39-L42 (M4) + m1-L43 polish the lowest 240 states with --polish-max 40 --polish-tries 12. **K240 at ~20:07Z** (`ladder-seeds/n240.txt`, three counters, red degree 70-176): L41's endgame of a 22-state, drift polishes 22->18->17->14->3, descent 3->0 in 19 s. **Second K240 ~22:26Z** (`ladder-seeds/n240-b.txt`, md5 3951943f, other lineage n239, red degree 76-179, 1,711 edges from n240): m1-L46 copy try 11 -> polish/sweep chain -> descent 2->0. From ~22:30Z 11 ladders at 241 (n240: L41, L48-L52, m1-L47; n240-b: L53, m1-L46, m1-L54, m1-L55). SAT steps (descend/rebuild) are ~80% CaDiCaL propagate: solver-bound. **K241 ~22:31Z** (`ladder-seeds/n241.txt`, md5 00eab3d3, three counters, red degree 74-185; L41: 900 s try 29 -> polishes 23/11/6 -> sweep 5 -> polish 1 -> descent 0). From ~22:36Z L41, L56-L61, m1-L62 climb at 242 from n241; L53, m1-L46, m1-L54, m1-L55 stay at 241 on n240-b. **K242 2026-11-22 ~04:25Z** (`ladder-seeds/n242.txt`, md5 6d69ece3, three counters, red degree 69-179; L64, a --polish-max 60 ladder: 1,800 s try 28 -> 9 drift polishes + sweeps/rebuilds -> 0); **second K241** same minute (`ladder-seeds/n241-b.txt`, md5 7cd4d10c, m1-L54, 2,019 edges from n241). Rung 242: ~6 h, 98 tries; 900 s tries as good as 1,800 s. In-ladder rebuilds: 6 runs, 0 improved, 5.8 h (sweeps: 33 runs, 6 to zero in 6.2 h; polishes 246, 4 to zero in 40 h), so from ~04:35Z new ladders run --rebuild-max 0: L78-L83, m1-L86, m1-L87 at 243 (n242) with L64; L84, L85, m1-L88, m1-L89 at 242 (n241-b) with m1-L54; all --polish-max 60; m1-L90, m1-L91 added at 243 ~05:07Z. Rung 243 from n242 is HARD (100 tries by 09:00Z, best 54, medians ~165 vs ~95 at 242; best chains 34, 40); 12 of 16 ladders stopped unnoticed (cores idle ~2 h), so from 09:08Z a slot supervisor (results/repair/slots.py + slots-m4.json; M1 slots-m1.json; waiter = scratchpad waitnew.py on zeros.py) keeps 14 M4 + 6 M1 slots busy: 243 from n242 (incl. end-games), 242 sibling K242s from n241, 242 from n241-b (incl. end-games). Lesson: always run ladders under the supervisor. **K7 softening (09:15Z):** n242 has 6.86M mono K7 vs 6.30M (n240, n241) and its 243 tries are ~70% worse; copy-try start = colour-c K7s through the copied vertex. results/repair/soften/ (scratch crate) walks K8-free-keeping flips that lower mono K7: n242 -27% (n242-s), n241 -23% (n241-s), n241-b -18% (n241-b-s), ~20 s each, three counters 0. A/B running: C1-C3 (243, n242-s), D1-D2 (242, n241-s), E2-E3 (242, n241-b-s) vs the original seeds. **Softening A/B NULL (12:30Z):** starts ~20% lower but try ends identical (243: n242-s med 167 vs 164; 242 mixed); K7 count is not what makes 243 hard; all slots back on unsoftened seeds. Rung curve (try-end median): 234-236 ~20-28, 237-241 ~58-92, 242 105, 243 166; no try ends at 0 since 233, every win is an end-game. **Polish patience (12:36Z):** best 243 state = 9 (ladder-seeds/st243-9-H1.txt, md5 4d4453a1) came on the LAST polish allowed by --polish-tries 12 while still falling; repair_ladder.py --polish-patience K added (tests pass, both machines); all new ladders --polish-tries 60 --polish-patience 6; C1-4/C2-4/C3-3 (M4) + H2-2 (M1) run end-games on the 9-state. **243 trap (14:40Z):** the 9/8-states all hold the SAME 8 blue K8s through {44,137,224,242} (242 = copy of 224); breaking cost +177 (15-29), core edges 62k-120k; polish, crossover+freeze (new repair --cross/--patch/--freeze, bin/repair-20261122mut), exact descent and targeted free-flip prep (scratchpad preptarget/) all null -> list a state's conflicts (scratchpad listk/) before end-game spend. 242 rescues: D3-1's 8 (soft, break cost +3) and D2-2's 12 were cut by the old cap; end-games D1-3/D3-2 (8) and D2-3 (12) from 14:53Z. **Rebalanced 14:53Z:** hunt filler fill-lanes7.sh (disk floor 12 GB; df ignores purgeable), hunt-lanes 4 (refine + 3 lanes cay301d); M4 ladder slots 14 -> 8. **Second K242 2026-11-22 ~19:17Z** (`ladder-seeds/n242-b.txt`, md5 5027d746, three counters, red degree 73-175, 1,304 edges from n242; same K241 parent n241, so not an independent lineage): D3-2's 8-state end-game stalled at 4 (patience ended it) and its NEXT fresh copy try (vertex 7 blue, 17 at 1,800 s) polished 10 -> 2 -> 1 -> sweep 0 in ~1.7 h. From 19:24Z C4/D4 off, J1 (900 s) + J2 (1,800 s) + D3-2 climb at 243 from n242-b; the rescues D1-3 (8 -> 2) and D2-3 (12-state -> 1) keep running. M1 paused by the owner 18:19Z -> 06:19Z 11-23 (SIGSTOP; ~/ramsey-sat/results/repair/resume-m1.sh by a wall-clock waiter). **Third K242 2026-11-23 ~04:38Z** (`ladder-seeds/n242-c.txt`, md5 750a5636, three counters, red degree 71-179; 1,310 from n242, 1,400 from n242-b; child of n241): D2-3's 12-state end-game stalled at 1, then fresh try 4 (copy 179 blue, 44 at 900 s) polished 33 -> 16 -> 13 -> 7 -> 6 -> 2 -> 1 -> 0 on its 13th polish (the old 12-polish cap would have cut it). Lesson: at 242 the wins are long polish chains on FRESH tries (patience 6, cap 60); rescue end-games of old cap-cut states all stalled (4, 1, 2). At 243, n242-b tries end lower (22, 23) than any of ~100 from n242 (44). From 04:42Z M4 243 slots: A2 (n242), J1, J2, D3 (n242-b), J3, D2 (n242-c); 242: E1, E3 (n241-b). Nulls 05:05Z: --descend 60 leaves stuck 2-states at 2 (3-5x slower); 1,800 s tries match/beat 900 s per core-hour at <=40 (keep the mix). In zsh, pass shared ladder options as an array ("${COMMON[@]}"), not $COMMON (not word-split: every ladder exits). Lesson: at 240 the polish chain does the work; never cap --polish-max below the tries' floor. extend rows are no better than copies at 240. **repair SPEED-UP 2026-11-21 ~21:05Z (both machines): per-edge memo of created() with exact invalidation + rollback of undone trials, and capped deltas in prepare/eject (only the minimum is needed) = 3.6-6.2x CPU on real 241 states, bit-identical outputs; 4-word rows were a NULL (1%); GPU judged a poor fit (sequential walk, tiny early-exit counts).** Pinned bin/repair-20261121memo (M4 md5 1044ff95), M1 bin/repair-m1-20261121memo. Never cargo build into target/ while ladders run (it swaps the live binary): use CARGO_TARGET_DIR=target-memo, then cp + mv.

**K243 2026-11-25 23:48Z** (`ladder-seeds/n243.txt`, md5 a28e1ac2, three counters 0, red degree 73-177; copied to M1). Route: J1-4 (M4, n242-b, 900 s try, copy of 194 blue, 25) polished to a **2-state** (2 blue K8s sharing the blue K7 {15,64,80,137,197,221,242}; cheapest single flip +147, so locked); deleting each of the 7 shared vertices gives a K8-free K242, and `repair --extend 1 --extend-sat 14400` on each: **del64 SAT in 11,455 s** (3.22M clauses), the other 6 timed out at 4 h. The new row differs from 64's old row on 58/242 edges (no local move finds that); it is blue to the rest of the blue K6 core {15,64,80,137,197,224} (present in EVERY seed, inherited from the c202 origin), so the K6 survives. Lesson: on a state whose conflicts share vertices, delete-and-extend-sat IS the exact row rebuild and needs HOURS at n~243 (K238 needed 104 s); the vertex choice matters (1 of 7). Automated: scratchpad finisher.py 244 6 4 14400 (both machines' ladder logs, states <=6 conflicts at n>=244, common vertices, 4 jobs x 4 h, three-counter verify, exits on ZERO). From 23:51Z: M4 A1 A2 B1 D2 D3 E1 E3 J3 + all 6 M1 slots climb to 244 from n243; J1 J2 stay on n242-b (second K243); direct exact extension of n243 (scratchpad k243/, 12 h). Specs backed up *.bak-20261125a. **2026-11-26:** direct extend-sat of n243 TIMEOUT at 12 h. Rung 244 after 15 h: 343 tries, min try end 23, median ~200, lows 12-15, and their conflicts concentrate on 1-3 vertices (mostly the blue core + vertex 242), so G-v is a different K8-free K243 whose v-row nearly fits. finisher.py replaced by scratchpad finisher2.py (any vertex, jobs only if <=4 conflicts would be left, SAT result re-queued as a new state = exact one-row-at-a-time descent, rung-first priority, 6 jobs x 4 h, M4 rung>=243 + M1 rung>=244). Hunt lanes -> 1. SAT A/B on the del64 CNF (scratchpad kis/: Kissat default/--sat vs CaDiCaL CLI; crate CaDiCaL = 11,455 s) to decide whether the finisher should use Kissat. **2026-11-26 15:05-15:50Z, 8 exploration agents (README 'Exploration agents'):** (1) repair 1.55-2.1x faster (count/enumerate on a renumbered u64/u128 common neighbourhood + skip enumerate when memo exact 0), byte-identical incl. memo counters, DEPLOYED both machines (M4 bin/repair-20261126bits md5 52f1ff2f -> target/release/repair; M1 repair-crate3 -> bin/repair-m1-20261126bits md5 880bf836). (2) one-row extension CNFs: WalkSAT-SKC (scratchpad fin3/sls, noise 0.2) solves del64 in ~15 s vs crate CaDiCaL 11,455 s; Kissat --sat 686 CPU-s, CaDiCaL CLI 1,079 CPU-s; WalkSAT is incomplete (stalls ~65 on isolated-solution instances). finisher3.py = ws (fjob.sh, 2x150 s) then cd (kjob.sh, kissat --sat 4 h), 3 ws + 6 cd slots, restart-safe (adopts jobs), THRESH 30 LEFTMAX 4. (3) seed quality dominates (5-10x); new seeds n243-b (D2-15 minus 209, md5 0e39ebc4) and n243-c (A2-16 minus 235, md5 565112f9) on A1/B1/J1/J2 + M1 F1/F2; rung cost x5-6.5 per rung (244 est 4-12 days); patience 6 cuts improving chains. NULLS: softening by K7 count HURTS extendability (lopsided core vertices are what rows use); exact single-row swaps never break the blue core; joint two-row rebuild (scratchpad agents/two-row) times out on J2-10's 2-state; Paley(281) locally rigid (non-Paley extensions only after >=120 random deletions; Paley-16+flip K265 is Paley-derived); lit scan: nothing beyond Paley, (8,9) K328 already dead (30.6M K8 at 282). **2026-11-26 19:30Z:** all 4 h CaDiCaL 244 tests (finisher2's 6 + A2-16 del235/del242) TIMEOUT; rung-244 lows 12 (M1 G2-12, all red, spread) / 13 (D2-13, blue core); WalkSAT best is NOT a solvability signal (planted known-SAT p0/p200 stall at 65-67), finisher3 restarted with 1 ws slot; Kissat --sat calibration on planted p0/p200 (scratchpad kcal/, 4 h) decides the cd time limit; repair_ladder.py --polish-gate G:T + --polish-deep D:K added (tests 18/18 both machines, .bak-20261126b), specs carry 5:30 and 15:10 (replay: 5:30 = -10% core-h, keeps every chain <=5); breaking the blue core by one flip costs 14.6k-133k red K8s (not a cheap lever). **22:05Z:** Kissat --sat calibration: planted p0 SAT 5,630 s, p200 SAT 9,683 s (row 2 bits from planted, so not unique) on the loaded M4, so the 4 h cd limit is a real test (SECS kept 14,400). finisher4 (scratchpad, from 21:00Z) = finisher3 + one state per chain (chain's current lowest) + Kissat only for rows leaving <=2 (CDLEFT 2): queue 328 -> 76 ws + 40 cd; WalkSAT stays (it solves many-solution rows like del64 in seconds, only isolated rows stall). **2026-11-27 ~05:20Z:** Kissat stage at 244 is 0/18 (2–4 CPU-h each), so those rows are probably UNSAT. Rung 244 is ~2x harder than 243 (p10 18–19 vs 10–15; best 12); no seed stands out the way n242-b did. The extend-1000 proxy is NULL as a seed screen (it ranks the 242 seeds opposite to their yield). 11 new K243 seeds n243-d..n (G−v of full-coverage 244 states, three counters 0) go through `results/repair/rotate.py`, one chain each (M4 A1/B1/J3, M1 F1/F2/I1/I2), then back to n243. M1 now runs 8 slots; finisher4 MAXJOBS 6→4; hunt-lanes 1→3, adding a g288big lane (4,081 batches). The scratchpad loses files unused for 3 days to the nightly tmp_cleaner, see [[reference_tmp_cleaner]].

**2026-11-27 ~13:20Z:** new K243 seed n243-i (G−v of a full-coverage 244 state) gave the best rung-244 state yet, 9 conflicts (prev 12), in its first chain; M4 D3/E3 and M1 G2/H2 moved to n243-i, M4 E1 to n243-d. No more power cuts after 11-26 20:07Z.

**2026-11-28 ~19:40Z:** Cremer risk chains built in repair.rs (`--risk-every/--risk-scan/--risk-deep`, build target-riskchain, binaries in results/repair/risk-ab/). `--risk-deep` (risk chains alternating with 30 free drift flips) drove a 239-cost target to 0 → first rung-244 state at **8** (risk-ab/st244-8-riskdeep-{a,b,c}.txt, three counters 8). Drift 5 stalls. The 8 left are the locked core ({44,79,136,242,243}, 243 = copy of 136); **~20:15Z: the core BROKE**: deep chains (300 s, drift 30) took core edge 6–79 (in 4 conflicts, cost 1.8–2.2k) to 0 → **4 conflicts** (risk-ab/st244-4-riskdeep-{a,b,c}.txt, three counters 4). Soft states also descend (13→10, 11→10). `--risk-descend` (chained, `--risk-retries`) now running on the 4-states.
**~21:20Z: 3 conflicts** — retried chained descent (6 retries, 4×120 s targets, drift 10) took soft state A1-16 10→3 (all blue; risk-ab/st244-3-riskdeep-a.txt, md5 187b3802, three counters 3); the 4-states stalled (targets cost 1–5k vs through ≤2). Descents from the 3-state running on both machines (risk-ab/desc3/, M1 risk-desc/m1-d3-c). deepfin (scratchpad deepfin.py) auto-descends every ladder chain low.
**~23:25Z: 2 conflicts** — the ladder itself (A1-18 try 10 polish20 + exact sweep) reached a 244 state with 2 vertex-disjoint red K8s (risk-ab/st244-2-ladder-A1-18.txt, md5 2dce3482, three counters 2); hop runs (`--risk-hops`, new 2026-11-28), spray, 128-windows on it. Research 05–07 (results/research-2026-11-28/): Cremer end-game = pool+short repairs from mutated states; G-space idea: D=(A Ā;Ā A) is (8,8)-good iff A has no induced 8-set = 2 disjoint cliques or complete bipartite → A on 141 vertices gives R(8,8)≥283; D(Paley(109)+∞)=220 verified K8-free (results/repair/gspace/).
**2026-11-29 00:54Z: 1 CONFLICT at 244** — M1 hop run (`--risk-hops`) from the 2-state reached a single red K8 {7,71,168,187,201,209,228,229} (risk-ab/st244-1-m1h2.txt, md5 a60777a1, three counters 1); sweep/windows/spray/hops/8 one-row rebuilds on it (risk-ab/one/). Also 00:27–00:33Z: disk hit 6 GB free → 2 transient lrat-check rejections (b1226, g288/big b1089), both recertified; gzipped ~26 GB of old subs/CNF text.
**2026-11-29 01:29Z (verified 15:13Z): K244 FOUND** — first K8-free K244: M1 hop run m1-h1b (`repair-risk6 --risk-descend --risk-hops 60 --risk-hop-max 10 --risk-deep 200 --risk-targets 6 --risk-drift 30`) from the 1-state; ladder-seeds/n244.txt md5 a17edacb, three counters 0. Path: ladder 2-state (A1-18 polish20 sweep) → hops 2→1 → 1→0. Rung 245 started 15:14Z (M4 A2,B1,D2,D3,J1,J2,J3; M1 F2,G1,G2,H1,I1 on n244; slots .bak-20261129); deepfin.py (244, 1+1) + deepfin245.py (245, THRESH 20, 2+1), both now repair-risk6 with hops. M1 lost charge 11-29 (monitor-powered USB-C stops charging when the display sleeps) — now on wall power.
**Why:** every diagonal record but R(5,5) is algebraic; soft (8,8) families end near 206, so a 282 witness is most likely a third rigid island, which only exact methods find. See [[project_frozen_paley_core]].
**How to apply:** no compute on Paley+row or campaign 17; no R(8,8) claim from a new search tool until its known-answer controls pass; treat screen timeouts as unscreened.

**2026-11-29 21:17Z: K245 FOUND, via the Mathon ∞ pair (not the twin ladder)** — ladder-seeds/n245.txt md5 39fd5563, four counters 0 (repair recount, clique_census, repair_seed.py, gspace/inf/lk).
- **Key structural fact:** every ladder K240–K244 contains an EXACT c202 = Mathon double of Paley(101) (101 anti-twin pairs, scrambled labels). All 42 ladder rungs only added "extra" vertices, and the ladder never touched the core.
- **Method:** the ∞0/∞1 rows (Mathon's ∞ G-point) are the only 2 K7-free rows over the core. gspace/inf/infins.py solves ∞'s A-row by SAT, then the ∞–extras edges by exact ILP → K_{n+2}.
- **Result:** n244 + ∞ − 207 = a 25-state; risk-descend took it 25→0 in 792 s. K243s + ∞ give 20–36 at K245; n244 + ∞ gives K246 at 37.
- **Why it's soft:** twin copies carry ~69k core K7s; ∞ carries 0.
- **Next:** ∞-class twins (≤5 per class, triangle-free among themselves) for more soft rungs, and an ∞ lift of every new c202-core zero.

**2026-11-29: plan v3 written** — [`single-flip-check/docs/2026-11-29-plan-v3.md`](../plans/2026-11-29-plan-v3.md), 2026-11-29 → 2027-01-09. It replaces v2's last 11 days.
- **Tracks:**
  - A: core plus extras — automate the ∞ lift, K246/K247 by lifts, symmetric extras on c204 under subgroups of PSL(2,101) solved exactly with perm-sat-up, orbit-tied repair, the G-space ladder;
  - B: a cheaper twin ladder — frozen core, breakout weights;
  - C: the hunt on 2 lanes;
  - D: verification pack and a K245 note (sharing is the owner's call).
- **Gates:** 12-06 (K246?), 12-13 (first symmetric screen), 12-27 (frontier by method), 01-09 (note and plan v4).
- **Odds:** K246 60%, K250 12%, K282 under 1%.
- **Docs rationalized the same day:**
  - new index `single-flip-check/docs/README.md`;
  - [`results/repair/README.md`](../../experiments/ladder-k246/repair-ladder.md) rewritten as a short current page, with the old 125 KB notebook moved verbatim to [`HISTORY-2026-11.md`](../../experiments/ladder-k246/notebook-2026-11.md);
  - scratchpad orchestration copied to `results/repair/orchestration/` (with a README);
  - "superseded/closed" banners on stale docs;
  - the ramsey-pilot-tools skill updated.

**2026-11-29 22:39Z: K246 FOUND** — `ladder-seeds/n246.txt` md5 84dfa9f3, four counters 0. It is n244 + Mathon ∞ pair (ILP, 37) → `repair-risk6 --risk-descend` (seed 24612) → 0 in 4,463 s, 27 steps, 2 hops. Exact c204 core + 42 extras. Plan v3 Gate A (12-06, 'K246?') was met on day 1. K247 routes: lift a c202-core K245 from the n244 rung-245 ladders, or the twin ladder on n246.

**2026-11-30 ~01:00–01:40Z: A3 symmetric extras on c204** ([`single-flip-check/results/repair/gspace/sym/`](../../experiments/ladder-k246/symmetric-extras.md), README there). Own labelled c204 = D(Paley(101)+∞) (K6 2,472,480, K7 0 = the ladder core); PSL(2,101) elements lifted to checked automorphisms; perm_sat_up families with the core fixed by hint (GOTCHA: macOS `wc -l` pads spaces → PERM_UP_HINT_FIX silently 0; strip them). Calibration (c202 + 2 fixed points of the order-50 multipliers, k=7) returns exactly Mathon's ∞ pair. One BIG orbit is hopeless (orbit of 50/51: best 8,002/5,769 K8 after 600 s). Small orbits work: K221 = c204 + one orbit of 17 (tabu to 5, then perm_sat_up from its phases = zero, four counters 0). **Orbit ladder** (`oladder.py`: +1 orbit per rung, copy-and-complement start = no K8 with exactly two extras, C engine `symc.c` exact incremental K8 tabu, then perm_sat_up SAT finish from the best state's phases when ≤150): order 3 (x→−1/(x+1)) reached K228 in ~6 min; order 5 (x→95x) K224 then stalls at K229 (best 1,240); order 17 rung 2 starts at 7k–13.6k (too coarse). `promote.sh` = four counters + copy to ladder-seeds on both machines.
**2026-11-30 02:00–03:15Z: doubled circulants by perm_sat_up with TIES** (`perm-sat-up/bin/perm_sat_up-20261130t`, md5 d6620d5c, `PERM_UP_TIES` lines `u v x y t`, 12 tests; certificates don't record ties yet). Results in [`single-flip-check/results/repair/gspace/dcirc/README.md`](../../experiments/doubled-families/doubled-circulants.md): Z101+∞ k=7 complete in 187 s, only zero c204; multiplier-symmetric screen (dscreen.py) N=110..141 ±∞ (220–284 vertices) ALL EMPTY (known answers: Mathon's 220 at Z109+∞ found); **full Z140+∞ at 282 (73 bits, no symmetry) complete-within-ties, 0 zeros, 4,182 s** = no two-graph on 141 points with a point-fixing cyclic automorphism of order 140 has a K8-free double. Local search in S-space useless (never finds Mathon's zero). G-space orbit ladder (gfam/goladder/gsym) stuck at K216: paired extras much tighter. M4 GPU fleet idle (m4-max PAUSED on retired campaign 17); the owner asked about AI/ML/GPU/NPU 11-30 ~03:05Z → answered: ANE useless (Core ML inference only), GPU poor fit for SAT/repair (search-quality bound), ML precedent = AlphaEvolve 2026 (9 small off-diagonal cells, arXiv 2603.09172) and PatternBoost; proposed: grow n246→282 to see if the ladder structure beats 24,927 at 282 (then seed the GPU fleet, needs the owner's approval) — running in results/repair/grow282/.
**2026-11-30 03:40–12:00Z: main route = lift + descend chains.** liftfin (THRESH 30, LIM 60) lifts rung-245 ladder lows (n244-u lineage, lift cost +25..+47, varies by state); deep descents (repair-risk6 --risk-descend) of lifted K247 states: 63→32 (stuck), 57→26, 53→25; rung-245 A2-33 30→12 (all blue). `results/repair/risk-ab/dchain.sh WAITPID CUR TAG SEED0` chains 2 h descent rounds from the best (stops on zero w/ four counters or 2 stale rounds); `orchestration/watch.py` = glob poller for monitors (zsh doesn't word-split $VAR — quote globs). 13 slots moved to n244-u 04:10Z (backups *.bak-20261130-route). Doubled Cayley+∞ at 282 (dcay.py, all 11 groups of order 140 via GAP regreps): 7 closed 0 zeros, 4 timeouts (uncertified: ties). Breakout weights (symcw.c): 3× win on orbit families (o3 ladder K234), NO transfer to plain ladder states (2–3× worse than repair). GPU fleet idle; ladder-structure K282 extension far above 24,927 (grow282: 2,874 at 251).
**2026-11-30 16:30Z KEY OBSTACLE: a blue K7 among old extras.** n244-u (= n246 − ∞, also in n244/n246 labels) contains a blue K7 of EXTRAS {44, 79, 136, 242, 223, 196, 235} (K8-free, but every new extra must be red to ≥1 of them, and their blue K6 subsets close blue K8s through almost any new row). Every stuck state hits it: lifted K247 descents plateau at 23 (22 blue + 1 red, on 244/44/242/79/136/223), the rung-245 best 12-state (A2-33, all blue through {44, 242, 244}, all extras). This is the old "blue core" of the 243/244 traps. Deep descent can't remove it (part of the seed). Exact one-row rebuilds of the 12-state (G−v for v in {244, 242, 44}, Kissat 4 h, risk-ab/row245/) running; next lever = G−v seeds deleting a K7 vertex (but copies of K7 members re-form it).

**2026-11-30 20:35Z — THE DEAD BASIN (supersedes the 16:30Z K7 note): every rung-245 state below ~100 conflicts can never reach 0.**

The extras of n244-u (c202 core + 42) are polarised:
- 7 **red-heavy** CL = {15, 44, 79, 136, 223, 230, 242}, red to 154–170 of 202 core vertices. Core vertices are 121 ± 2.
- About 15 blue-heavy, red to 47–98; the rest balanced.

Red-heavy rows must be pairwise **blue**: their red neighbourhoods share 4k–116k red K6s. So CL is a blue K7, and the red-heavy capacity is **7, now full**. This is the old "blue core" (a K6 since the c202 origin) completed at K244. Adding a red-heavy vertex to it was the ladder's cheap rung move, and that move is gone.

Any vertex blue to all of CL closes a blue K8 that costs at least ~4,000 to break:
- CL edges cost 4k–116k each;
- x's edges to CL cost 17k–98k each.

Descents love that basin: one rigid conflict for dozens of easy ones.

**Census** (`viab.py`, in the scratchpad and `results/repair/orchestration/`):
- rung 245: M4 603 dead (min 19) vs 112 viable (best **104**); M1 356 dead vs 47 viable (best 173);
- J1 rung 247: best viable 150.

All the "frontier" states were dead: the 12-state, I2-17 (vertex 6 was pushed blue to all of CL), the K247 lifts at 23/31, and the Kissat row inputs. Their finishers were stopped (deepfin245/247, liftfin, chains).

**Fix under test:** `repair --guard S --guard-colour c` (src/bin/repair.rs, 36/36 tests, `risk-ab/repair-guard` md5 46abc6aa).
- S's edges are frozen, and no vertex may lose its last non-c edge into S.
- It covers search, kicks, prepare, eject, risk_step and drift, but NOT `--risk-descend`/`--descend`/`--rebuild`.
- Guarded vs unguarded A/B on 6 copy-starts × 900 s runs in the scratchpad `k7b/ab.sh`.

**How to apply:** before finishing or lifting any ladder state, run `viab.py`. A dead state is worthless whatever its count.

**2026-11-30 22:30Z: guarded ladders deployed on both machines** (details in [`results/repair/dead/README.md`](../../experiments/ladder-k246/dead-basin.md)).
- **A/B 1:** the CL-only guard was not enough; 2 of 6 runs fell into the blue-heavy class's rigid red K7s.
- **The fix:** `--guard-file` listing every rigid mono K7 among the extras (from `guardsets.py`), at T = 300 because
  rigidity drifts.
- **Polish chains on viable states:** frontier 104 → 53 in an hour. The guard-vs-none difference is not significant.
  The win is polishing VIABLE states: the old `--polish-max 60` only ever polished dead ones.
- **Slots:** both slots.py copies take per-slot `repair` / `repair_bin`. Common polish options: max 150, gate 10:60,
  deep 30:10.
- **Binaries:** M4 `risk-ab/repair-guard2`, M1 `bin/repair-m1-20261130guard`. Without a guard both are byte-identical
  to production.
- **Stopped:** finishers, J2/J3, K247 chains.
- **Gate:** if guarded polishing stalls around 40–60, n244-u is saturated at rung 245, and the seed or the
  construction must change (plan v4).

**2026-11-30 23:35Z: c204 + extras is near its ceiling (K246).**
- The guarded frontier plateaus near 49 (about −1 per 600 s round).
- **Extras of K246:** about 20 COPIES of core vertices (core row within distance 0–6), 7 red-heavy, about 14
  blue-heavy, plus the ∞ pair.
- **Why:** c204 has no mono K7, so every K8 holds two or more extras.
  - Generic new two-graph points pairwise share red AND blue K6s, so they are incompatible (0/12).
  - Copies share none, but each colour's copied set is about 6 at most: every core edge lies in ~1,656 mono K6s.
- **Nulls:**
  - point-like one-row SAT (planted calibration timed out at 30 min);
  - Mathon doubles D(P(137)+∞) and D(P(149)+∞): 1.93M and 1.65M mono K8 (D(P(101)+∞) = 0 K7 calibration);
  - bicirculant and other prescribed-automorphism families were already screened (Oct–Nov).
- **For 282 this construction is out** (about 78 extras needed vs caps around 35–40).
- **Plan v4 must use a different construction.**

**2026-12-01 00:05Z: doubled local search is NULL.**
- `repair --double 1`: binary `risk-ab/repair-double`, TDD.
- It solves k = 5 on 36 vertices at once, but at k = 6 on 76 vertices it stalls near 1,700, although the Mathon double
  D(P37+∞) has 0. Plain search there reaches 386.
- **Lesson:** at the edge of Ramsey territory, the good colourings are structured and local search (plain or
  restricted) does not find them from scratch. Use exhaustive structured screens (perm_sat_up, Track C) for "big
  step" ideas, not local search.
- Calibration zeros (Mathon doubles), from `results/repair/dead/mathon/dpaley.py`:
  - K5-free: P13, P17;
  - K6-free: P29, P37;
  - K7-free: P73, P89, P101.

**2026-12-01 05:10Z:** `repair_ladder.py --avoid FILE` (the guard-file format) bars copy starts that would complete a
listed set (a member, joined in the set's colour). This closes the guard's gap.
- E1-36 had copied CL member 242 with a blue join (the cheaper start), so it was dead from the start and was
  polished for 1.5 h.
- Deployed per slot (slots.py field `"ladder"`) on both machines.
- Frontier plateau: 48 (`results/repair/dead/frontier/v245-48.txt`).
- symcw breakout: no move on the 48-state (too slow to judge). B2 inside repair.rs is still untested.
- M1 paused 02:49–04:49Z on request, then resumed.

**2026-12-02/04:**
- **Guarded ladders reached a viable rung-245 state of 10** (M1 I1-22, n244 lineage, 0 rigid conflicts;
  `results/repair/dead/frontier/m1-I1-22-best.txt`). E1-38 is at 25; J1 rung 247 at 61.
- **M4:** was 27% idle. Added K1/K2 slots and a chain on the 10-state.
- **repair.rs speedups:** a `Local::row` branch-free compress (Hacker's Delight 7-4) and a per-vertex guard index.
  - Verified with brute-force tests and a six-run recorded oracle (`results/repair/dead/speed/runs.sh`):
    byte-identical on the M4 and M1 builds, and the mutation tests fail as they should.
  - 1.09–1.22×. Deployed as `repair-guard3` / `bin/repair-m1-20261204fast`.
- **Lesson:** both mutants reported *better* counts (48 → 45, 394 → 277). A wrong kernel looks like progress, so
  always run the oracle.

**2026-12-05: compute rebalanced toward the 283 goal.**
- **Exact windows** (`repair --window`, up to 120 vertices, 7,140 free edges) are UNSAT for the K245 9-state and the
  K247 18-state. Low counts here are NOT near-solutions.
- **Breakout weights (B2):** null on all plateaus.
- **Near-miss mining, first look:** f343_e171's best member has 7.67M K8.
- **New allocation:**
  - hunt-lanes.txt 0 → 4 (8 jobs on g288big, 863 batches; a zero means R(8,8) ≥ 289);
  - M4 ladder slots down to A2/B1/K1/J1; the M1 keeps 8.
- **Field families:** f343_e171 CERTIFIED empty; the other 5 are running on perm_sat_up (4 h each).
- **K247 frontier:** 18 (viable, `results/repair/dead/frontier/k247-lift-best.txt`).

**Plan v5 (2026-12-06 23:48Z, [`single-flip-check/docs/2026-12-07-plan-v5.md`](../plans/2026-12-07-plan-v5.md))** replaced v4 after one day. Lex-leader symmetry breaking (`PERM_UP_LEX`) answered v4's gates early: Paley(281) in a 70-part circulant family in 190 s; Mathon's 220 in d109i; z290_h4_0 (73 parts, |H| = 4) closed in 3.3 h. Full circulant families at 282+ are out of reach. v5's tracks:
- **A** (primary): the 282–286 core, through a depth ladder (2 h → 8 h → 24 h → lex-aware cubes), 282 first.
- **S**: a week-1 solver A/B in CPU seconds (`PERM_UP_CONFIG=unsat`, `LEX_MAX` 64/1,024, `LEX_LEN` 16).
- **B**: first passes of the 287–300 backlog.
- **X**: SL(2,q) homogeneous spaces at 288/320/336/360, and twisted doubled families.
- **L**: the ladder, background at nice 15.
- **D**: the certified ledger, then the note.
- **E**: operations.
Gates fall on 12-08, 12-10, 12-14, 12-20, 12-27 and 01-04. Wave 3's 282–286 families were split into [`results/perm-screen/wave3-lex-282/`](../../experiments/wave-3/first-pass-30s.md), which runs first.

**12-07: isomorphic copies (read before queueing any family run).** `single-flip-check/scripts/fam_iso.py` showed the
48 long282 families were only 14 new classes (34 copies of circulant or other long282 families; add.py's partition
check missed them). Every new queue must be deduplicated by isomorphism first: `results/long282/add2.py`, and
`scripts/dedupe_batches.py` for lex-rerun batches (running on the 288 backlog). Labelling alone moves solve times up to
3.2×, so Track S must average over relabelled copies. Also measured: the M4 runs ~0.45 core per job (35 jobs / 16
cores) and nice levels barely matter on macOS, so priorities are set by lane counts (lex lane cap cut 9 → 5 on 12-07).
The 8 h tier (A2) runs in results/long282/t8h/ (z282_h4_p95 first). The M1 fleet was stopped 12-07 for memory.

**12-07 evening: cubes beat depth, so A3 started early (read before any depth run).** On c282_1_135_m71, a fixed
6-part split (`single-flip-check/scripts/cube_tree.py`) cost 0.37× the CPU of one whole run, certification included,
and all arms were CERTIFIED ([`results/cube-tree/README.md`](../../experiments/wave-3/cube-trees.md)). Small circulants agree (0.56–0.65×).
- **What works:** fixed splits of 6–8 parts, chosen by clause frequency in an earlier certificate (`--prior`).
- **What does not:** adaptive re-splitting from a short cap (1.2–1.5×, every capped case is wasted) and 2-part
  shallow splits (one case carries everything).
- **Doubled families:** use `--ties`, and splits skip tie classes.
- **Trees from 18:15Z:**
  - the M4 runs d141 (plain) and semi47x3 (lex) via `results/cube-tree/a3/run.sh NAME LANES`;
  - the M1 runs semi35x4i via `~/ramsey-sat/lexkit/cubes/run-cube.sh`;
  - rerunning the same command resumes a tree.
- **Gate 3 recounted:** 2 of 13 8 h runs closed (15%). So new depth work at 282 goes to cubes, and the 24 h runs
  already started finish their caps.
- **X2 was closed by a theorem:** no twisted doubled families exist at 282–286 ([`results/x2-twisted/`](../../experiments/doubled-families/twisted-doubles.md)); only 288 can
  twist.
- **The M1 runs M4-built perm_sat_up binaries unchanged** (identical md5).

**12-07 23:18Z: GATE 5 = YES. d141 (Z141 doubled, 282) CERTIFIED BY CUBE TREE.** It took 9.74 CPU-h, after 38 h of
whole runs left it open. semi142 (284) and semi142i (286) closed too, in under 0.5 CPU-h each.
- **The rule now:** cubes for every open 282 family, each priced first by a two-phase sample (`a3/samplef.sh`,
  `samplef-reopen.sh`; the tree via `a3/treef.sh`).
- **The 24 h whole runs were stopped (all open). Don't restart whole-run depth tiers.**
- **Costs at depth 14:**
  - z282_h4_p95: about 446 CPU-h;
  - c282_1_5_m94: about 95 (M1 tree running);
  - g282_s2_6_1_m94: about 211;
  - doubled families with 210+ free bits: 240 CPU-h or more each, so deferred;
  - wave-3 y-families: 8 to over 132 CPU-h each (`a3/triage.tsv`).

**12-08 05Z:** 8 cube-tree closures ([`results/ledger/cube-tree-closures.tsv`](../../ledgers/cube-tree-closures.tsv), regenerate with `scripts/ledger_cubes.py`).
Every one-orbit cyclic doubled family at 282–286 is closed, and all 11 groups of order 140 + ∞.
- **Wave-3 282 families:** `a3/triage.sh` prices them, and `a3/ytrees.py` runs depth-10 trees cheapest first.
- **Triage underestimates hard corners**, so keep the re-split on.

**12-08 (the owner's decision): keep every core on closures.** Near-miss mining (a 282 colouring under 24,000 mono K8, the
record being 24,927) is plan v5 X4: backlog, low priority, a small budget, spare cores only. Don't invest much time in
it.

**12-08 08:31Z: Gate 2 decided, keep the base solver settings** (`PERM_UP_LEX=1`, `LEX_MAX=256`, no `LEX_LEN`, default
config).
- len16 ran at 0.85× the base's CPU and lost 1 pair; unsat ran at 1.12× and lost 9, including the Paley control.
- The combined arm was cancelled unrun.
- Lasting lesson: labelling moves a lex run's CPU by up to 6.4×, so any solver A/B needs several labellings.
- Cube-tree closures: 13 at 08:13Z (7 of them wave-3 282 families, via `a3/ytrees.py` depth-10 trees).
- z282_h4_p95 is on track (about 350–450 CPU-h).

**12-08 ~09Z, two structural levers (0 CPU), worth remembering in any later screen.**
- **Restriction:** a family whose last d vertices are fixed by every generator restricts onto the family with d fewer
  fixed points, and K8-freeness survives. So a closure at n closes its `_f` siblings at n+1, n+2, …
  `scripts/implied_closures.py --all` (line-checked, brute-force tested) closed 602 open families at 283–300,
  ledger in [`results/ledger/implied-fixedpoint-all.tsv`](../../ledgers/implied-fixedpoint-all.tsv). Rerun it after closures.
- **Base families:** each wave-3 slice `y{N}_{sizes}_f{f}_a{a}` lies inside the pure Z_N family `..._a1`, which the
  generator never built. The 1,906 open wave-3 families at 282–286 lie on 135 bases (the 72 at 282 cover 1,473).
  `a3/basefam.py` built them; `triage-base.sh` and `reopen-base.sh` price them. The rule: run the base instead of its
  members when it is cheaper than their sum.

**12-08 09:50Z, the re-split cap matters more than depth:**
- **The finding:** in the wave-3 member trees (depth 10), 73% of the CPU went to cases that hit the 3,600 s wall cap,
  whose re-split children then closed in about 2 s.
  - a91 at cap 120: 0.29 against 5.69 CPU-h (19.5×), the same leaves, CERTIFIED.
  - z282-like uniformly hard cubes FRAGMENT at a low cap (cap 30: no root done after 1,059 s, against 2,066 s for the
    same 10 cubes in the sample), so they keep 3,600.
- **Rule:** use a low cap where case costs are heavy-tailed. `a3/ytrees2.py LANES DEPTH MAXEST CAP [--reverse MINLEFT]`;
  `yresume2.sh` rewrites the pending caps of a stopped tree.
- **Gotcha:** `cube_tree.py --max-nodes` defaults to 4,096 < 16,384, so depth-14 trees cannot re-split. Pass
  `"--max-nodes 65536"` as treef.sh's 6th argument.

**12-08 14:19Z, two more levers, and the cost of the hard tail:**
- **Missing lex symmetries.** Shifting one copy relative to the others is often a genuine symmetry of wave-3 members.
  - `perm_families.mixed_syms(relative=True)` adds it (opt-in; tests include an end-to-end brute-force lex check).
  - a85: 48 → 1,344 symmetries.
- **Best member-tree configuration:** extended syms, lex-max 256 (using all is WORSE), cap 30, `--max-depth 30`
  (`a3/ytrees3.py` on `a3/famx/`). It measured 3.0× cheaper than cap 120 with the old syms on a85's hard cubes.
- **The lower-bound members are genuinely hard:** a85 projects to about 25 CPU-h even with the new configuration.
  The 412 such families exceed the plan's budget, so they go easiest first.
- **Base families fragment** at both caps (stopped, resumable); a retry with relative syms is untested.
- **The general rule:** A/B cap, symmetries and lex limit on the SAME hard cubes before scaling. Three A/Bs today
  each moved the cost by 2–20×.

**12-09 06:37Z: member runners are `a3/ytrees5.py` (cap 30, famx syms, `--max-depth 40`, `--budget 12` CPU-h per
family).**
- Past the budget a tree is paused with state saved and marked `B` (deferred) in `ytrees.tsv`; `tally.py` lists
  DEFERRED separately.
- **Deferred, needing a later pass** (resume each on its OWN famx file, not fam/): y660 a131, y210 a139, y360 a199,
  y440 a351 and a85 (59 CPU-h saved).
- **Dead ends A/B'd:** split 3 is a wash, cap growth 2 is worse, lex over all symmetries is worse, and base Z_N
  families fragment.
- **Certification costs about the same as the solve for expensive trees** (M1 c282: about 20 h on 5 lanes).

**12-10 optimization review (the owner: "think creatively...").** Details in the plan log at 04:2x–06:2xZ and journal §20–21.
- **Track B un-stalled:** 5 of 5 lanes; caylex has 3; `wave3-lex-287` is pruned by restriction (509 closed, 1,384
  deferred, 6,537 to run).
- **CaDiCaL `sat` config** (never in Gate 2):
  - refuted y168_a83's stuck depth-40 cubes in 13 s;
  - found Paley(281) in 0.2–0.6 s where default missed it on one labelling;
  - but default was faster on five circulant zero controls, so the two are COMPLEMENTARY;
  - and it is worse for closures (easy cubes 1.3× slower; whole families 0 vs 4 of 40 closed at 30 s).
- **Hence:**
  - `reopener2.sh` (two default reopens, then a `sat` reopen);
  - a [`results/zerosweep/`](../../experiments/wave-3/zero-sweep.md) `sat` sweep of open families. All 1,756 open wave-3 282–286 families are running; six
    282-level hard families were probed for 900 s each with 0 zeros.
- **Certification of z282-class leaves costs about their solve,** so z282's certification is about 325 CPU-h.
  Proofs-during-solve (FRAT or LRAT) are worth it only for expensive-leaf trees; prototype in week 2.
- **Wave-3 282 projection:** lower-bound families cost about 0.31× their triage estimate, so the first pass fits the
  month (about 12-20).
- **The M1 joins wave 3 after g282** (`m1trees.py`); the 283–286 long282 classes move to the final phase.

**12-11 relevance review (the owner: "a new lower bound is our goal; are we doing relevant work?").**
- **Compute:** about 63% on 282 searches, about 18% on the ladder (it cannot reach 282; the owner keeps it to 12-20), about
  15% on Track B at 287–300, and certification on top of the trees.
- **the owner's decisions:**
  - the ladder stays until 12-20;
  - EXPENSIVE trees get a 5% sample certification now and the full one later (`cube_tree.py check --sample-frac`,
    3a9f02ac);
  - X4 near-miss pilot approved, but I CANCELLED it on finding the Nov calibration failure: `orbit_count_tabu` cannot
    find Paley in families containing it, so the count landscape has no funnel to a needle.
- **NEVER re-propose near-miss counting as a guide to zeros.** Zeros are isolated, and only complete search (cube
  trees) finds them.
- **12-12 20:21Z: the owner moved ALL certification to the 5% sample.** `scripts/cert-policy.txt` (`sample 0.05`, on the M4
  and the M1) is followed by `cube_tree.py check` unless it is given `--full`. Sample-only trees go to
  [`results/ledger/cube-tree-sampled.tsv`](../../ledgers/cube-tree-sampled.tsv) and are shown as "5% sample only", never as certified closures. Full
  certification later = `check --full`. The M1's g282 tree was restarted under the new code (20:33Z).
- **12-12: sample-certified trees keep all their certificates gzipped** (compress_sampled.py in bookkeep; gunzip
  before `check --full`; the check refuses .gz). Dropping split certificates is still the owner's call.
- **[`docs/PRIMER.md`](../../docs/PRIMER.md)** = the plain-language guide (terms, flow, waves, tracks, names).
- **[`results/ledger/family-index.tsv`](../../ledgers/family-index.tsv)** = one row per family with the name decoded and its certification level,
  rebuilt by bookkeep. Point the owner to these when a name or status is unclear.
- **M1 job chain (12-13):** `w3/m1trees.py` (the M1's wave-3 runner) waits only while `chain-g282c.sh` runs.
  Stopping g282 ended that chain and started m1trees early (10 lanes + ladder on 8 GB → heavy swap).
  `w3/after-g282.sh` (nohup) now relaunches m1trees after g282's `treef.sh` exits and gzips g282's certificates.
  **Check what waits on a job before stopping it.**
- **M4 tree runners = `a3/ytrees6.py` since 12-13 20:42Z** (not ytrees5). Four lower-bound runners:
  4/4/4/6 lanes, `--lb --nth 0..3`, `--budget 12`, logs `a3/ytrees6b{,1,2,3}.out`.
  - **R1 early park:** park once pending × 0.8 × mean closed-piece CPU exceeds the budget left. Backtest on 182
    trees: 0 of 132 within-budget closures lost, 136 CPU-h saved.
  - One extension when the estimate is ≤ 3 CPU-h; `--resume D1,D2` comes first.
  - **R4:** a resumed or extended tree is parked again if its estimate stays infinite (5 checks after 1 CPU-h).
    Added after a41's estimate went from 6.7 to infinite one depth later.
  - **To restart after a reboot or a stop:** pass each interrupted tree's dir with `--resume` (a fresh runner skips
    any family already in ytrees.tsv). `--dry` shows the plan.
  - **Rank parked trees with `a3/tree_est.py`:** the frontier split rate decides, not the pending share (9% pending
    was infinite, 18% was 2.4 h). The deferred pass started 12-13 with the 8 finite-estimate trees.
  - **First deferred pass, done 12-14 00:58Z:** 8 resumes gave 6 closures and 2 R4 re-parks, 27.4 CPU-h (about
    4.6 per closure, against about 11 for a fresh tree). Afterwards only 2 parked trees had finite estimates
    (96 and 201 h).
  - **Keep the frontier estimate.** `a3/est_backtest.py`: at the 12 CPU-h cut its median error is 1.22×; a
    linear depth trend gave 1.88× and blew up when the fitted trend rose.
  - "Infinite" means expensive (13–26 h more), not impossible.
  - Untested: a trend clamped to non-increasing split rates.
- **12-14 decision (the owner): keep all four M4 runners on the 282 queue** even at diminishing returns.
  - The yield data: closures cost 10 → 18 → 29 CPU-h as triage rises, and 272 of the 289 left are at ≥ 20.
  - He chose this over splitting to 287–300 second passes (about 10–30× more closures per CPU-h).
  - **282 is the frontier; don't re-propose before weeks 3–4 (12-21+)** unless something changes, e.g. the queue
    runs dry.
