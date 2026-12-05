# Orchestration scripts (durable copies, 2026-11-29)

Paths below are relative to `single-flip-check/results/repair/`; paths starting with `~` are on the M1.

These ran from the session scratchpad
(`<scratchpad>/`). macOS deletes /tmp files
unused for three days, and the scratchpad belongs to one session, so they are copied here. The processes running on
2026-11-29 still use the scratchpad copies. **Start new runs from these copies.**

**Before running from here:** nine scripts hardcode the scratchpad path for their state and helper files: `deepfin.py`,
`deepfin245.py`, `finisher*.py`, `steer.py`, `waitnew.py`, `twinconf.py`. Point them at this directory first.

## Keeping the ladders busy

| script | what it does |
|---|---|
| `slots.py RESULTS_REPAIR_DIR SPEC.json` | **The slot supervisor.**<br>• Keeps every slot in SPEC running `../../scripts/repair_ladder.py` on the slot's seed.<br>• Re-reads SPEC every 60 s. To repoint a slot, edit `seed`/`seed_base` atomically, then kill that slot's `repair_ladder.py` and its `repair` child; the supervisor restarts it within a minute.<br>• Ladders run in their own session, so killing the supervisor never kills a ladder. |
| `slots-m4.json` | The M4 spec: `common` ladder arguments plus `slots` (name, seed, secs, tries, seed_base, optional endgame, off). The supervisor reads the scratchpad copy; `../slots-m4.json` is the second copy. The M1's supervisor and spec are `~/ramsey-sat/results/repair/slots.py` and `slots-m1.json`. |
| `addgate.py` | One-off: adds `--polish-gate` to a spec's common arguments. |

## End-game schedulers and finishers

| script | what it does |
|---|---|
| `deepfin.py N THRESH M4JOBS M1JOBS DESC_SECS SINCE_EPOCH` | Deep descent (`risk-ab/repair-risk6 --risk-descend … --risk-hops`) on each new ladder low at rung N with ≤ THRESH conflicts. Takes the lowest first, one per chain, and at most M4JOBS / M1JOBS jobs at once. State lives in `risk-ab/deepfin*/`. |
| `deepfin245.py` | The same for rung 245 (state `risk-ab/deepfin245/`). Copy it for each new rung. |
| `finisher4.py N_MIN THRESH MAXJOBS SECS TOPV SINCE_EPOCH LEFTMAX WSJOBS CDLEFT` | Exact one-row rebuilds of low states: delete a vertex, then Kissat or WalkSAT on its row. It supersedes `finisher.py`–`finisher3.py` (kept for the record). It found K243. |
| `liftfin.py N THRESH LIM M4JOBS M1JOBS DESC_SECS SINCE_EPOCH` | Lifts every rung-N ladder low (≤ THRESH conflicts, one per chain) with the Mathon ∞ pair (`gspace/inf/infins.py`), then deep-descends lifted states with ≤ LIM conflicts. A zero is checked with the three counters before it prints `ZERO`; if a counter fails it prints `ZERO-UNVERIFIED`. State lives in `risk-ab/liftfin/`. |
| `deepfin247.py` | deepfin for rung 247 (state `risk-ab/deepfin247/`) |
| `fin3/` | Its helpers: `sls.c` (WalkSAT with one sign per clause, so only for single-signed CNFs; use `../gspace/sls2.c` otherwise), `build.py` (re-insert a row), `kparse.py`, `kjob.sh`, `fjob.sh`. |

## Watchers (start them with `run_in_background` so the session is notified)

| script | waits for |
|---|---|
| `waitnew.py MIN_N` | a new verified zero at n ≥ MIN_N in either machine's ladder logs |
| `watch15.sh` | hunt alerts: an uncertified or rejected certificate, or free disk under 10 GB |
| `watch246.sh` | a zero in the K246 descents, or every one of them ending |
| `resume-m1.sh` | the end of an M1 pause, then SIGCONT of the PIDs in `~/ramsey-sat/paused-20261129.pids` |

## Statistics and analysis

| script | output |
|---|---|
| `rungs.py`, `rungstat.py`, `rungsum.py` | per-rung and per-seed try counts, try-end quantiles, polish lows (`rs-m4.json`, `rs-m1.json` are saved outputs) |
| `tryend.py`, `seedage.py`, `seedyield.py` | fresh-try ends per seed, lows by seed age, and yield per seed |
| `zeros.py` | every verified zero in `ladder/*.log` |
| `twins.py`, `twinconf.py` | near-twin pairs, and their share of conflict slots |
| `steer.py` | the mono-K7 steering test (inconclusive) |
| `busy.sh`, `busy2.sh` | CPU-share probes at a given nice level |
| `huntleft.sh` | unclaimed hunt batches |

## The M1 (`ssh macbook-m1`)

- Its login shell is zsh, so send scripts with `ssh macbook-m1 'sh -s' <<'EOF'`.
- Build there in `~/ramsey-sat/repair-crate4`, with `repair.rs` copied to `src/main.rs`.
- **Pausing it:** SIGSTOP the supervisor, the ladders, every `repair` and `repair-risk6`, and `pchain.py`, and record
  their PIDs. Restart `deepfin*` with M1JOBS 0. SIGCONT the recorded PIDs later (`resume-m1.sh`).
  - The `repair` time limits count wall-clock time, so a try that was paused mid-run ends soon after it resumes.
