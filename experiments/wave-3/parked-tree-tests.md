# Parked-tail engine tests P1–P3, from December 18, 2026

> **Finished** · 2026-12-18 to 2026-12-19 · [Wave 3: the main search at 282–286](README.md) · [Home](../../README.md)
>
> **In short:** One retry with a new seed before splitting closed 74% of the hard pieces and cut whole-tree CPU by 48% and 24%, so it has been the rule since 2026-12-19. The test of better split choices (P1) has not been run.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

**Outcome.** P3, one retry with a new seed before splitting, worked and went into production on December 19. P2, a CPU-time limit instead of a
wall-clock one, gave a modest gain and went in with it. P1, a better choice of where to split, was never run.

These are the offline backtests of the [30-day plan](../../archive/plans/2026-12-18-30-day-plan.md), section 5 P. They run in
the two M4 slots freed from the ladder: B1 and J1 were switched off at 10:37 UTC on December 18
(`results/repair/orchestration/slots-m4.json`, backup `slots-m4.json.bak-20261218-ptests`). The ladder runs already in
progress were left to finish. The M4 stays at 20 workers: 14 exact search, 4 proof replay and 2 tests.

Order: P3 (about an hour), then P2, while P1's harness is built; then P1.

## P2: a CPU-time cap (`p2/`)

**Question.** Production's 30-second cap is elapsed time, so how much CPU a piece gets before it splits depends on load
(about 18.5 CPU-s at 26 workers, 23.7 at 20). Does a cap on process CPU close trees for less total CPU?

**Design.**
- **Trees.** Two that closed on December 18 under `perm_sat_up-20261217A` at the 20-worker load:
  - `y720_180-80-20_f2_a161`: 6.59 solve CPU-h in production, 431 splits;
  - `y840_140-60-40-40_f2_a169`: 3.53 CPU-h, 196 splits.
- **Arms.** Both replay each tree from scratch with production's options (`--k0 10 --split 2 --max-nodes 65536
  --max-depth 40`, empty prior, nice 5):
  - `wall`: the 30 s elapsed-time cap, as in production;
  - `cpu`: `--split-at-cpu 30`, a 30 s cap on process CPU. The split uses every clause at the cap, as in production.
- **Solver.** Both arms use `perm_sat_up-20261217B`, the only build with the CPU option. With the option off it matched
  20261217A byte for byte on Codex's regression cases. On this test's smoke run both arms gave identical clause
  counts on the first cubes.
- **Load.** The arms run concurrently, one lane each. The larger tree goes first, so any time one arm runs alone falls on
  the short tree. Production's own run of each tree is a third reference: the `wall` arm should come out close to it.
- **Gate (plan).** At least 15% less solve CPU over both trees, with both arms' 5% sample checks passing. If it passes,
  roll out at the next checkpoint boundary, M4 first. The M1 needs its own test because of its 10 s adaptive first
  attempts.
- **Expected run time.** Roughly 10 solve CPU-h per arm, so about 12–14 hours at one lane each under load.

**Files.**
- `run_p2.py` is the runner. It waits for the ladder runs to finish, then starts both arms.
  - Stops: a `STOP` file here, the a3 guards, proof-recovery ZERO/PAUSE, or any ZERO in an arm.
  - On a stop it terminates both arms; rerunning resumes them.
- `runner.log`, `wall.log` and `cpu.log` hold the logs.
- `summarize.py` prints the table and the gate.
- Certificates go to `$RAMSEY_SCRATCH/ptests-20261218/p2/`.
- These reruns add no new closures, and they live outside a3, so the ledgers and `compare.py` never count them.

## P3: do seeded restarts close stalled pieces? (`p3/`; the owner chose the hard-pieces version, 12-18)

**Question.** When a piece times out and splits, would a second attempt with a different random search have closed it?
If so, a retry-before-split rule could cut the split rate that keeps the parked trees from finishing.

**Pieces.** `select_pieces.py` takes 20 pieces, 5 from each of four trees parked with an infinite estimate since the trial
start: y252_252-28_f2_a71, y1680_140-80-60_f2_a71, y1680_140-80-60_f2_a421 and y420_140-105-35_f2_a239.
- Each timed out under 20261217A at 20 workers (about 23.7 CPU-s), and at least 2 of its 4 children timed out too.
- They are a seeded random choice from the deepest third. Most are at depth 10, where these trees stall.

**Attempts.** Each piece runs 9 times at the same 30 CPU-second cap (`PERM_UP_SPLIT_CPU=30`), with production's lex
settings:
- the control: the default deterministic search, as in production;
- 8 seeded searches (`PERM_UP_SEED=1..8`).
That is 180 attempts, at most 1.5 CPU-h, about an hour on two lanes.

**Solver `perm_sat_up-20261218S`** (`p3/solver/`): a copy of perm-sat-up's source with one switch added.
- `PERM_UP_SEED` turns on CaDiCaL's seeded random decisions and random variable shuffles. The formula, lex clauses and
  fixed edges are unchanged.
- Validated on a closing piece:
  - unseeded, it matched 20261217B exactly (41,279 clauses, 400,459 checks);
  - seeds 1–3 changed the search (31,974–53,229 clauses);
  - two seeded proofs passed `check_perm_cert_cube.py` (CERTIFIED WITHIN UNITS), so a seeded closure is a valid
    proof of the same case.

**Why not relabelling (the plan's design).** Under lex, a relabelled copy keeps a different representative of each
symmetry orbit, so a relabelled piece asks a different question. In the smoke test one copy closed in 0.2 s while the
original timed out. Relabelling remains valid for whole families.

**Screen.** Positive if seeds close at least 1 in 5 of the pieces the control cannot close at 30 CPU-s. Then a
retry-before-split rule gets a proper test on trees: it must save CPU after paying for the retries. Otherwise the pilot
ends as "no evidence for" restarts.

**Order and files.**
- P3 runs before P2: `p2/run_p2.py` waits while `p3/QUEUED` exists and P3's runner is alive.
- `run_p3.py` is the runner. Results go to `results.jsonl` and `summarize.py` prints the table.

**Result (12-18, 11:49–12:26Z, 180 attempts on 2 lanes): POSITIVE, well above the screen.**
- The control (production's deterministic search) closed 1 of 20 pieces at 30 CPU-s. That one closed in 24.4 s and
  had timed out in production at a 30 s wall cap, which is contention, not search.
- Of the other 19, at least one seed closed 14 (74%). Seeded runs closed 85 of 152 (56%), median 13.2 CPU-s.
- By tree:
  - y1680 a421: 38 of 40 seeded runs closed.
  - y1680 a71: 25 of 40.
  - y252: 22 of 40, all at 24–30 s, just under the cap.
  - y420 a239: 0 of 40, a genuinely hard tree.
- **Why the control looks so bad:** the pieces were chosen because the deterministic search had already failed on
  them, and it fails the same way again. A seed is a fresh draw. That is the heavy-tail pattern a retry exploits:
  after a timeout, a new seed closes about half the time.
- **Proofs:** 10 seeded closures across all three closing trees, from 0.6 s to 27 s, passed
  `check_perm_cert_cube.py`: CERTIFIED WITHIN UNITS, LRAT over 256 lex symmetries (`p3/certcheck/`).
- **Retry policies, simulated from the recorded closure times.** Each retry runs after the default 30 s timeout and
  before any split:

  | Retry policy | Hard pieces closed | Retry CPU per hard piece |
  |---|---:|---:|
  | 1 seed × 30 s | 10 of 19 (53%) | 21.4 s |
  | 2 seeds × 30 s | 11 of 19 (58%) | 35.6 s |
  | 1 seed × 15 s | 6 of 19 (32%) | 12.3 s |
  | 4 seeds × 10 s | 7 of 19 (37%) | 30.5 s |

  One full-length retry is the best value. A split makes 4 children, and each costs at least about 10 s
  (more than 40 s in all), before any of them splits again.
- **Next:** a tree test of "one seeded retry, then split" on the P2 trees. The control is P2's CPU-cap arm, run with
  the same cap and on the same trees.

## P3 tree test: one seeded retry, then split (`p3tree/`, 12-18 to 12-19)

Solver S with `--split-at-cpu 30 --retry-seeds 1`, 1 lane per tree, against P2's cpu arm. `summarize.py` is the gate
table; `matched.py` compares the arms on starting cubes that every arm has finished, so it can be read while they run.

- **CPU-seconds are not a fixed unit here (found 12-18 17:10Z).** 390 starting cubes of y720 closed first try in both
  arms with bit-identical searches (same checks and clauses), yet cost 1.19× the CPU in the retry arm (median per-cube
  ratio also 1.19). The cpu arm solved them 12:26–14:05Z; the retry arm from 14:06Z, with C3's checkers added and
  load average ~105. Arms that do not run at the same time cannot be compared on raw CPU, so `summarize.py` now
  divides each tree's retry CPU by that tree's factor and gates on the adjusted figure. The leftover bias is against
  the retry arm: a 30 CPU-s cap does less work on a slower machine.
- **Early read (y720, 17:10Z, adjusted).** Of 53 starting cubes that timed out, 33 closed on the retry and 20 split
  after it. On the 31 retried cubes that both arms have finished, the retry arm cost about 0.36 h against the cpu
  arm's 0.51 h. That is about 17 s saved per success, while each failed retry wastes about 25 s. Break-even is a
  success rate of about 60%, and y720 is at 62%. y840 is at 77% (48 of 62), but it has no control yet.
- **Why this is smaller than P3's result.** Most top-level timeouts in these trees have cheap subtrees (median 5
  nodes: one split and four quick children). The retry pays off only on the rare deep subtrees, which P3 had selected
  for. The verdict therefore depends on the tail, and that comes when the trees finish.
- **12-18 22:47Z: y720 complete in both arms, and the tail decided it.** Retry 3.48 solve CPU-h (1.12 retries,
  44 splits, 89 of 133 closed on retry) against cpu 5.83 (278 splits): −40% raw, −48% speed-adjusted (1.157 from 952
  identical searches), −47% against production (6.59). The early read above came from the easy cubes finished first.
  y840: retry done at 2.64; the cpu arm (P2) has 778 cases pending, level so far on 348 easy cubes. Gate waits for it.

### P3 in production (2026-12-19)

- **12-19 03:10Z: rolled out to production** (the owner's pre-approval). The y840 cap arm had already used 3.39 CPU-h
  against 2.59 (adjusted) for the whole retry tree. Correction: that arm had in fact finished at 02:59Z (3.39, 5% sample-checked),
  so the gate was read on complete data: −48% (y720) and −24% (y840) speed-adjusted, −39% for both. PASS.
  The M4 runners (`a3/ytrees6.py`) now run solver 20261218S with `--split-at-cpu 30 --retry-seeds 1`; the GB10 kit
  ([`results/gb10q-20261218/`](../solver-and-machines/gb10-queue.md)) builds the same. Rollback: `a3/ytrees6.py.bak-20261219-preretry`.

## P1: split choice (designed, never run)

Three splitting rules at an equal total CPU budget over 192 frontier pieces from three parked trees with infinite
estimates. The rules are: production's own-certificate rule, lookahead (`tools/CnC/march_cu`) and lex-relevant parts.

**State on 2026-12-22:** not run. It waits for the review after the test below 282.
