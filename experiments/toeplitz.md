# Z1 distance (Toeplitz) runbook

> **Live page** · 2026-12-21 · [Experiments by topic](README.md) · [Home](../README.md)
>
> **In short:** Colourings where the colour depends only on |i − j|. The solver, checker and runner are built and pass their k = 4 controls. No k = 8 run has been launched.

Written 2026-12-21 with the implementation. **Status: built and tested on k = 4 controls only. No k = 8 run has been
launched.** The owner (12-21): no compute beyond trivial proofs of concept until he allocates it. Plan:
`docs/superpowers/plans/2026-12-21-toeplitz.md`. Spec: [`30-day-plan-claude.md`](../PLAN.md) §4 Z1, §10 and the Z1 amendments.

## What it searches

In a distance colouring, edge {u, v} takes the colour of d = |u − v|. Distances d and n − d stay separate, so this is
a larger space than the circulants. There are two arms:

| arm | cases | cap per case | stops on |
|---|---|---|---|
| `prefix` | n = 282, k = 8, distances 1..L fixed to Paley(281)'s, L = 270, 260, …, 10 | 28,800 CPU-s | two consecutive full-cap timeouts, a witness, the budget, or L = 10 done |
| `reach` | k = 8, n = 200, 201, …, 282, nothing fixed | 3,600 CPU-s | two consecutive levels without a witness, a checked UNSAT (it covers every larger n), a witness at 282, the budget, or the end |

- **Overall budget H** (`--budget-h`, required): reach gets min(200, H) CPU-h and prefix gets the rest.
- **Charges:** retries are charged, and unknown CPU is charged at its cap. The last launch of an arm is cut to what
  that arm has left, and a timeout at a reduced cap is not a full timeout.
- **Coverage:** a checked UNSAT at L covers every longer Paley prefix at 282, including earlier timeouts. It says
  nothing about the whole distance family at 282.

## Files

| what | where |
|---|---|
| solver | `perm-sat-up` `--toeplitz` mode (README, "Distance input"). Build into a fresh `CARGO_TARGET_DIR` and copy the binary as `perm_sat_up-z1`. Never into `bin/` or over a running binary |
| input writer | `scripts/toeplitz_input.py` (Paley prefixes come from `ramsey-docs/data/paley281.txt`, preflighted against the QR rule) |
| checker | `scripts/check_toeplitz.py`, independent: it rebuilds the partition and prefix, refutes with CaDiCaL plus LRAT, and checks witnesses edge by edge |
| gate | `scripts/toeplitz_gate.py` (§10: Paley prefixes and their swaps are controls, a registry of reviewed sequences, the four-counter recount via `promote.sh --dry`) |
| runner | `scripts/run_toeplitz.py` (dry run by default) |
| records | `results/toeplitz/z1/`: `attempts/ID.json` (one per launch, never deleted), `prefix.json` and `reach.json` (status, heartbeat every 30 s), `registry.json`, `ZERO-STOP` and `Z1-PAUSE` when present |
| evidence | `$RAMSEY_SCRATCH/toeplitz-z1/ID/`: `input.txt`, `certs/NAME.cert`, `stdout.json`, `stderr.txt` and `gate/` for witnesses |
| tests | `scripts/test_*toeplitz*.py`. Logs and mutation reports are in `results/toeplitz/z1/tests/` |

## Dry run (always first)

```sh
cd single-flip-check
python3 -B scripts/run_toeplitz.py prefix --budget-h 300     # prints next step, summary, schedule; writes nothing
python3 -B scripts/run_toeplitz.py reach --budget-h 300
```

## Launch (only once the owner allocates the CPU)

```sh
mkdir -p $RAMSEY_SCRATCH/toeplitz-z1   # once, by hand: the runner never creates it
nohup python3 -B scripts/run_toeplitz.py prefix --budget-h H --live --bin PATH/perm_sat_up-z1 \
  > results/toeplitz/z1/prefix-runner.out 2>&1 &
```

- One job per arm: a second runner on the same arm exits with "another runner holds the prefix arm".
- Each arm is one lane. The two arms together are two lanes, which come out of the production lane count. That is a
  scheduling decision for the owner, not something the runner makes.
- The child gets a clean environment: PATH, `PERM_UP_CONFIG=sat`, `PERM_UP_SPLIT_CPU=cap` (equal to the positional
  cap, so the cap is CPU time) and MAX_ZEROS = 1.
- `--max-launches N` limits one invocation.

## Stop

- **Pause new launches:** `touch results/toeplitz/z1/Z1-PAUSE`. A running case continues to its cap.
- **Stop now:** `kill -TERM <runner pid>`. The runner stops the child and records the attempt as `interrupted`, with
  its CPU.
- **Guards it obeys but never clears:**
  - a3's `PAUSE-PRODUCTION`, `STOP-DISK` and `NVME-HUNG`;
  - Z1's own `Z1-PAUSE` and `ZERO-STOP`;
  - a missing scratch directory;
  - free space below 15 GB internal or 100 GB on the NVMe. It resumes at 25 / 150.
- A guard that trips mid-case stops the child as above.

## Resume

1. Run the dry run and read `next`.
2. A plain `--live` run does three things:
   - it checks any `pending` or `error` check first (only the checker runs);
   - it pauses on interruptions, errors, rejections and candidates;
   - it otherwise continues the ladder.
3. **`--resume`** relaunches an `interrupted` or `error` level with a fresh attempt ID, once per invocation. A second
   failure pauses again.
4. **Orphans.** A recorded `running` attempt whose PID and start time still match a live process pauses as
   `orphan-live`: never start a second child. If the process is gone, the attempt is closed as `interrupted`. The
   result is recovered from `stdout.json` if the solver finished; the CPU is unknown, it is charged at the cap, and
   the attempt is flagged `coverage: incomplete`.

## Candidates and the global stop

- **The gate.** A verified witness goes through it. Paley prefixes and their swaps (n ≤ 281), and the flagged k = 4
  controls, are `control`: no alert and no action. A sequence already reviewed is `duplicate`. Anything else is
  preserved under `gate/` with SHA256SUMS, then recounted by the four counters (`promote.sh GRAPH NAME --dry` on a
  copy; the copying path is never reached).
- **Gate results:**
  - `eligible` (checked, all four counters 0, new) gets `flag_private`. Unseeded n > 250 also gets
    `flag_two_slot_transfer`. n = 270–281 also gets `queue_extension_request`. These are operator handoffs: nothing is
    launched.
  - `pending` (a counter disagreed, or an earlier review never finished) is held.
  - Either way the arm pauses (`candidate-review`) until `run_toeplitz.py --ack ATTEMPT_ID`.
- **n ≥ 282.** Everything is preserved first. Then the gate writes `results/toeplitz/z1/ZERO-STOP` (Z1 stops) and
  sends the private alert (`~/Desktop/RAMSEY-ZERO-FOUND.txt` and a notification), reading "GLOBAL STOP REQUIRED".
  Only then do the counters run.
- **The global stop is a manual operator step.** There is no single stop interface to call today (a3 has only its
  disk, pause and hung guards). `toeplitz_gate` refuses `mode='production'` until one exists and a dry run proves the
  order. By hand: `touch results/cube-tree/a3/PAUSE-PRODUCTION`, stop run4/run5/run6 and the M1 lanes, then tell the owner.
  Nothing is public until it is verified (§10).
- **A rejected certificate** blocks its arm and alerts. Investigate before anything else counts. Only an explicit
  `--ack ATTEMPT_ID` followed by `--resume` relaunches that level. Nothing acknowledges a rejection automatically.

## Recovering evidence

- **Attempt files** are authoritative for outcomes and CPU. `private.evidence` names the NVMe directory, and
  `private.binary_sha256` names the solver.
- **Re-check any attempt by hand:**
  `python3 -B scripts/check_toeplitz.py EV/input.txt EV/certs/NAME.cert --name NAME --n N --k K --length L --base B --result EV/stdout.json`,
  where B is 281 for prefix and 0 for reach.
- **Witness graphs** are `gate/*/graph.txt` in the two-line format (n, then the upper triangle in row order).
- **Accounting:** solver CPU is the child's user + system time from `os.wait4`. Check CPU is the checker's own, kept
  in `check_cpu_s`. Neither is wall time.

## Controls run on 12-21 (all under a second)

- **Paley(17), the k = 4 witness:** unrestricted at n = 17, and with all 16 distances fixed (`1101000110001011`).
- **R(4,4) = 18, UNSAT at n = 18:** unrestricted, and with Paley(17)'s first 4 and 5 distances fixed.
- **Scope:** the restricted proof is refused when replayed as L = 0, at another L or against another base.
- **The runner end to end on k = 4, n = 16..19:** 16 and 17 are controls, 18 is a checked UNSAT, and the runner
  stops with `unsat-covers-above`.
- **The four counters** (`promote.sh --dry`) on n = 17: 0 for Paley(17), and 24,310 = C(17,8) for all red. The seed
  directory was untouched.

## Activation later (needs the owner's approval at each step)

1. Check current capacity and the guard paths: a3's guard files, the scratch mount, and free space.
2. Free two slots within the M4's active lane limit: one per arm, taken from production. No extra workers, no M1, no
   cloud.
3. Confirm the overall budget H. Reach gets min(200, H) CPU-h and prefix gets the rest. Review the 200 h reserve
   first: one sweep of reach is at most 83 CPU-h, and unused budget is never transferred.
4. Run the dry runs below, and test the console against the synthetic input (`collector/test_collect.py`).
5. Rebuild `perm_sat_up-z1` in a fresh directory, record its sha256, then start each arm with `--live`.
6. **The December 30 review compares:**
   - the smallest checked L, the next open L, and the highest verified and qualifying n;
   - CPU per arm against its budget;
   - unresolved evidence (pending checks, holds, rejections) and the remaining reserve.
   Nothing expands automatically.

**The next two dry-run cases** (`python3 -B scripts/run_toeplitz.py ARM --budget-h 300`):
- `prefix`, n = 282, k = 8, L = 270, 28,800 CPU-s;
- `reach`, n = 200, k = 8, L = 0, 3,600 CPU-s.

## Rollback

1. `touch results/toeplitz/z1/Z1-PAUSE`. Let the running case finish, or `kill -TERM` the runner, which records
   `interrupted` with its CPU.
2. Keep `results/toeplitz/z1/` and the NVMe evidence. Never delete attempt files: they hold the historical CPU and
   the checked bounds.
3. Reconcile: the dry run shows `next`, and the summary shows CPU and any unknown-CPU attempts.
4. Return the two slots to production.
5. The console needs no change. Its panel tolerates an older collector, and with the folder gone it serves the last
   complete read, marked stale. Delete `~/.ramsey-console/collector-cache/z1-*.json` to drop the panel.
