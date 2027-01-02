# Tools: what each does, and how to trust it

[Journal](README.md) · [The solver and the machines](../experiments/solver-and-machines/README.md) · [Known traps](../docs/known-traps.md)

**What is in use now (2026-12-22):**

| Job | Program |
|---|---|
| Solve a family or a case | `perm_sat_up-20261218S` ([the solver](../experiments/solver-and-machines/solver.md)) |
| Whole-family passes | `results/zerohunt-20261220/hunt5.py`, checked by `certify.py` there |
| The test below 282 | `results/below282-20261221/census.py`, and `check_zeros.py` for every colouring it finds |
| Case trees (paused) | `scripts/cube_tree.py`, driven by `results/cube-tree/a3/ytrees6.py` |
| Check a proof | `scripts/check_perm_cert.py` (whole families) and `scripts/check_perm_cert_cube.py` (cases), then `lrat-check` |
| Rented machines | `results/gb10q-20261218/gb10q.py` |
| Watch everything | `results/health_check.py`, hourly |
| Recount a published colouring | [`count_k8.py`](../scripts/count_k8.py), the only one here that is public |

Everything else below is older or for special cases. All paths are in the private working folder.

Build from `single-flip-check/` with `cargo build --release --bin <name>`. While ladders run, use a separate
`CARGO_TARGET_DIR` (e.g. `target-guard`), and never copy over a binary that is running; give the new build a new
name.

## 1. Counting and verification (independent implementations)

| tool | use | output |
|---|---|---|
| `gspace/inf/lk F k [-c]` (C, in [`results/repair/`](../experiments/ladder-k246/repair-ladder.md)) | count mono K_k (`-c`) or list them | the count goes to **stderr** |
| `target/release/clique_census BITS n r s` (Rust) | a census from a bits file (line 2 of a seed, newlines stripped) | |
| `python3 scripts/repair_seed.py --check F r s` | a pure-Python recount | |
| `bin/repair-20261126bits F 8 8 --iters 1 --secs 0.1 --log-secs 1e9 --out X` | the repair engine's own build count | the start event's red and blue |

**A zero is claimed only when all four agree on 0.** The script `results/repair/gspace/sym/promote.sh` does this and
copies the zero into `ladder-seeds/` on both machines.

## 2. The repair engine: `src/bin/repair.rs` (the ladder's workhorse)

**Search:** `repair STATE r s --secs S | --iters N --seed X --out F`. It keeps exact incremental conflict lists with
per-edge counts, uses tabu + SA acceptance, and kicks after `--stall` iterations.

**Options:**

| option | what it does |
|---|---|
| `--prep-every K` | Cremer global preparation |
| `--eject-every K` | ejection chains |
| `--risk-every K` | risk chains |
| `--drift N` | N free flips before the search (they leave the conflict set unchanged) |
| `--flip-first u,v --freeze F` | flip one edge first and hold it for F iterations (also measures one edge's cost) |
| `--risk-descend T …` | deep descent with hops (`repair-risk6` builds) |
| `--extend K --extend-sat S` | one-row extension by search or CaDiCaL |
| `--guard-file F` | never complete a listed rigid set into a K8 (2026-11-30) |
| `--double 1` | moves flip one point pair of a double D(G) (2026-12-01) |
| `--breakout B` | breakout weights (2026-12-04) |

**Trust:**
- `cargo test --release --bin repair`: 44 tests (Dec 2026), many against brute force.
- The recorded-oracle check `results/repair/dead/speed/runs.sh` must reproduce byte for byte after any kernel change.

**Current binaries:**

| binary | what it is |
|---|---|
| M4 `results/repair/risk-ab/repair-guard3` | guard + double + speedups |
| M4 `results/repair/risk-ab/repair-bw` | + breakout |
| M1 `~/ramsey-sat/bin/repair-m1-20261204fast` | built from the same source in `~/ramsey-sat/repair-crate5` |

## 3. The ladder

- **`scripts/repair_ladder.py SEED r s OUTDIR …`** (20 tests in `scripts/test_repair_ladder.py`): copy-start tries,
  polishes (patience, gate, deep), sweeps, rebuilds, and `--avoid FILE`. Options after `--` go to every try and
  polish.
- **`results/repair/orchestration/slots.py RESULTS SPEC`:** the supervisor. Spec fields per slot: `seed`, `secs`,
  `tries`, `seed_base`, `off`, `repair` (extra repair options), `repair_bin`, `ladder` (extra ladder options).
  - Specs: `results/repair/slots-m4.json` and `~/ramsey-sat/results/repair/slots-m1.json`.
- **M1 pause/resume:** SIGSTOP the PIDs and record them, then resume later with `orchestration/resume-m1c.sh`. The
  repair time limits are wall-clock, so a paused try ends early after resuming.

## 4. Diagnostics (2026-11-30+; `results/repair/dead/`)

| tool | what it does |
|---|---|
| `viab.py F` | dead or ok against the n244-lineage cluster CL |
| `rigid.py F` | each conflict's cheapest net break cost (rigid ≥ 1,000; uses the C `k8lib.so`) |
| `guardsets.py SEED T OUT` | the rigid K7s among a seed's extras, written as a guard file |
| `newprof.py`, `viabscan.py` | censuses of ladder logs: dead or viable, and the new vertex's profile |
| `copystart.py SEED V JOIN OUT` | the ladder's copy start |

## 5. Lifts and constructions

- **`gspace/inf/infins.py STATE PREFIX 60` + `make246.py`:** the Mathon ∞-pair lift of a c202-core state, by exact
  ILP; `lk` counts the lifted state.
- **[`gspace/sym/`](../experiments/ladder-k246/symmetric-extras.md):** `sym.py` (builders for c202/c204, Möbius lifts of PSL(2,101) and families), plus `symc`,
  `symcw`, `oladder.py`, `gfam.py` and `phasehint.py`.
- **`dead/mathon/dpaley.py Q OUT`:** Mathon doubles D(P(Q)+∞). **`dead/dbl/rdouble.py`:** random doubles.
- **`paley_gen`, `cyclotomic_wide`, `construction_search`** (`src/bin/`): Paley and cyclotomic generators.
  - **Bug:** the old 288-bit matrix was corrupt above 288 vertices.
  - **Fix:** use `cyclotomic_wide` (512-bit).

## 6. Exact family screens

- **`perm-sat-up/`** (crate): `perm_sat_up FAMILY k 0 CERTDIR SECS`, a lazy-clause SAT with IPASIR-UP.
  - **Environment variables:** `PERM_UP_HINT`, `PERM_UP_HINT_FIX`, `PERM_UP_TIES`, and **`PERM_UP_LEX=1`**
    (2026-12-06). `PERM_UP_LEX` adds lex-leader clauses for the family's `| syms` section and the colour swap, so
    the search keeps one member per symmetry orbit. A complete run keeps the status `complete` and its JSON says
    `"lex": true`, from binary -20261206M on (-20261206L labelled them `complete-within-lex` instead).
  - **Binaries:**
    - `perm-sat-up/bin/perm_sat_up-20261112h` (the hunt);
    - `-20261130t` (ties);
    - `-20261206M` (lex, md5 31d1256e…, built in `target-lex/`). The first lex build was `-20261206L`.
    - **`-20261206N`** (md5 f1ed03e0…, in use in early December; **production has run `-20261218S` since 12-19**, see §6 and [`results/ptests-20261218/`](../experiments/wave-3/parked-tree-tests.md)): adds the caps `PERM_UP_LEX_MAX` (group elements; use 256
      for big groups, since 4,096 elements gave 7.9M lex clauses) and `PERM_UP_LEX_LEN`. It labels a complete run
      with ties `complete-within-ties`; scripts must accept both that and `complete`.
  - **Writing families with symmetries:**
    - `results/repair/gspace/dcirc/dcirc.py symfamily PREFIX N INF` (multipliers and the ∞ swap);
    - `dcay.py symfamily PREFIX REGREPS INDEX` (Aut(Γ) by brute force, no GAP needed);
    - `results/circ-exact/circfam.py N…` (full circulants with multipliers);
    - `results/repair/gspace/dcirc/dsemi.py symfamily PREFIX N R INF` (12-06): R orbits of Z_N, plus ∞;
    - `results/repair/gspace/dcirc/dbicay.py symfamily PREFIX GROUP R INF` (12-06): any group on R orbits, plus ∞.
      It generalises `dsemi.py` and `dcay.py` and builds Cn, Dn, Qn and their products in Python, with no GAP.
      `test_dbicay.py` has 6 tests; a mutation harness caught 10 of 10 mutations.
  - **Queues (stop on a zero after four counters; certify each closure):**
    - `semi/queue.sh` for `dsemi.py` families;
    - `bicay/biqueue.sh` for `dbicay.py` families;
    - `lex/certq.sh GROUP…` for certificate reruns of the order-140 groups.
- **`results/perm-screen/run-sat.sh CAND JOBS OUT MAXSEC`:** chunking plus certificate checking. Set
  `PERM_SAT_BIN=…` to choose the solver.
- **`scripts/check_perm_cert.py FAMILIES CERT k [TIES]`:** independent certificate checks. **Only CERTIFIED
  counts as screened.**
  - Since 12-06 it handles ties (the optional TIES file) and lex runs: a `lex E C` certificate line makes it rebuild
    the lex-leader clauses with `scripts/lexleader.py`.
  - `scripts/test_lexleader.py` checks those clauses exhaustively on 60 random small groups, and catches 3
    mutations.
  - Corrupted lex certificates are REJECTED.
- **Hunt lanes:** `results/cayley-families/run-batches.sh`, `results/cube-bulk/refine-queue.sh`, and
  `results/coset-families/fill-lanes7.sh` (reads `results/hunt-lanes.txt`; 0 stops new lanes, but running lanes
  continue).
- **Lex lanes (12-06):** `results/coset-families/fill-lanes8.sh` reads `results/hunt-queue-lex.txt` ("DIR MAXSEC TAG
  MAXLANES").
  - It starts `run-batches.sh` lanes with `perm_sat_up-20261206N`, `PERM_UP_LEX=1` and `PERM_UP_LEX_MAX=256`, while
    the total of run-batches lanes of any kind is below `results/hunt-lanes-lex.txt` (raised 2 → 7 at 15:18Z so lex
    lanes replace g288big's as they finish).
  - Any directory of `bNNNN.txt` batches with `name n | gens | syms` lines can be queued. Link each
    `bNNNN.jsonl.chunks` onto the NVMe first: the certificates are written there.
  - Builders: `coset-families/rerun900-lex/build.py`, `coset-families/g288/big/lexrerun/build.py`,
    `cayley-families/lexrerun/build.py` and `perm-screen/wave3-lex/build.py`. Each has a README.
- **Lex soundness, checked (12-06):** `check_perm_cert.py` regenerates the group from the family's syms section in the
  solver's order and cap (`lexleader.group_like_perm_sat_up`). It fails if any element splits a part or moves the
  ties.
  - So the lex clauses come only from verified symmetries: a vertex permutation that maps parts to parts maps members
    to members and keeps K8-freeness.
  - A wrong syms section is rejected, never trusted.
- **Single-family lex queues:** `results/recall-circulants/mult/lex4/` and `pass5/` (`job.sh` + `run.sh`, a zero stops
  the queue), and `results/circ-exact/cq.sh`.
- **[`results/long282/`](../experiments/wave-3/long-runs.md):** one 2 h lex run per open family at 282–286.
  - `add.py` queues a finished lex batch's timeouts and drops duplicates by edge partition.
  - `run.sh` runs `families.txt`; `run2.sh LANES LIST` runs only a list.
  - A family with a non-empty `out/NAME.jsonl` is skipped, so a placeholder there hands it to another machine.
  - **`add2.py` (12-07) replaces `add.py`:** it drops a family that is isomorphic to any known one (circulant pass 4/5
    families, `fam/`, earlier in the same call). `add.py` missed 34 of 48 copies.
  - `t8h/` is the 8 h tier: `job.sh NAME FAMFILE` and `run.sh LANES LIST` (plan v5 A2).
- **Lex cubes (12-07, [`results/cubes-lex/`](../experiments/wave-3/lex-aware-splitting.md)):** `perm_sat_up-20261207C` with `PERM_UP_LEX_CUBE=1` runs one case of
  a full split with the lex clauses (PERM_UP_HINT + PERM_UP_HINT_FIX fix the case's parts). `check_perm_cert_cube.py`
  rebuilds the lex clauses, and `check_cubes.py` certifies the family by its cases. Splits on the largest parts are
  unbalanced: split adaptively.
- **Isomorphism of families (12-07, `scripts/`):**
  - `fam_iso.py inv FAM...` prints a label-free invariant: parts refined by triangle statistics.
  - `fam_iso.py iso A B` gives ISOMORPHIC (with a vertex map checked on every edge), NOT ISOMORPHIC or UNDECIDED.
    The search is bounded (50,000 steps, then 30 refinements), and UNDECIDED never merges.
  - `fam_classes.py MAPDIR FAM...` groups families into classes.
  - `dedupe_batches.py OUT WORKERS BATCH...` does the same for whole lex-rerun batch files in parallel, at about 0.2
    CPU-s per family.
  - `test_fam_iso.py` checks relabelled copies, the edge check and a corrupted map.
- **The M1 (12-06): `~/ramsey-sat/lexkit/`.**
  - It holds the M4's `perm_sat_up-20261206N` (generic Apple silicon, so the same binary and md5 run on the M1), the
    current checker scripts, and `tools -> ../tools` for `lrat-check`.
  - The original `long282/run-m1.sh LANES LIST` and `job-m1.sh` required 15 GB free and removed working
    certificates after checking. A zero stopped the queue for an M4 recount.
  - On 15 December 2026 UTC the M4 [replayed both M1 closures from the eight-hour tier](../experiments/wave-3/long-runs.md).
    Both passed fresh full LRAT checks. The archive retains both replay certificates with SHA-256 hashes.
  - Run it from zsh with `( nohup … & )`: zsh's BG_NICE adds 5 to the nice level of background jobs.
  - Controls before use: `lexkit/selftest/` (z287_h10_2 must close with 2,337 clauses and CERTIFY; the lex
    z281_h10_2 must give Paley(281)).

## 7. Older pilots (Jun–Oct; `src/bin/`)

- `rowopt_pilot.rs`: row re-optimisation.
- `joint_pilot.rs`: two-vertex joint re-optimisation.
- `wmaxsat_pilot.rs`: windowed complete MaxSAT via z3.
- `clique_census.rs`, `pair_coupling.rs`, `campaign1_ordering_backtest.rs`.
- `kernel_equiv_replay.rs`, `hoist_equiv_replay.rs`: fleet kernel oracles.

## 8. Operational notes

- **Long runs on macOS:** launch with `( nohup … & )`, so the process is reparented to PID 1 and survives IDE
  restarts.
- **The M4 sleep trap:** if it looks slow, check `pmset -g systemstate` (DarkWake).
- **Disk floor 30 GB:** proof certificates from long runs can be large. The M1's disk is small (~16 GB free).

## 9. Quick checks

- `results/quick-checks/sumgraph.py KIND p c0 OUT` writes Paley (`paley`), Cayley sum (`sum`) or punctured sum
  (`sumstar`) colourings of GF(p) as bit strings for `clique_census`. Results and the dated list of quick checks are
  in [`results/quick-checks/README.md`](../experiments/symmetry-screens/quick-checks.md).
- `results/twograph/tgcheck.c` (plan v4 Track N): counts the (k−1)-cliques and cocliques of a circulant two-graph's
  descendant, which gives mono K_k of the double as 2·N·c0/k. Validated against clique_census by
  `results/twograph/val/oracle.sh N K SEED`. The `kron` mode brute-forces the Kronecker sub-family of d141.
- **`scripts/cube_tree.py`** (2026-12-07), lex-aware cube trees for one family.
  - **`run`:** first split K0, re-split past a cap, `--prior CERT` (split parts by clause frequency), `--ties`,
    `--plain`, `--preload`. Resumable from `nodes.json`. Exit codes: 3 = ZERO, 2 = OPEN at a limit.
  - **`check`:** every leaf goes through check_perm_cert_cube.py, and the leaves' units must partition the colourings.
  - **Wrappers:** `results/cube-tree/a3/run.sh NAME LANES` (M4) and `~/ramsey-sat/lexkit/cubes/run-cube.sh NAME LANES`
    (M1).
  - **Lesson:** mutation-test Python with `-B`. A same-size mutant written in the same second reuses the stale `.pyc`.
- **Runner scripts (rule, 12-07):** wrap the body of every new sh runner in `{ ... }`. sh reads a script lazily, at
  the byte offset after the current command, so an edit while a run is blocked inside it is read as shifted text.
  - This broke d141-plain's end line on 12-06 and nearly truncated a sample log on 12-07.
  - A brace group is parsed whole before it runs.
  - Python's `open(p, 'w')` rewrites the same inode, so a running shell sees the change. `sed -i ''` writes a new
    inode, which a running shell does not see.
- **`results/cube-tree/a3/triage.sh LIST`** (2026-12-07): prices each family with a 10-cube depth-14 sample, rows
  in `a3/triage.tsv`. **`a3/ytrees.py LANES DEPTH MAXEST`**: cheapest-first depth-10 trees, verdicts in
  `a3/ytrees.tsv`, stops on a zero.
- **`scripts/ledger_cubes.py`** (2026-12-08): writes [`results/ledger/cube-tree-closures.tsv`](../ledgers/cube-tree-closures.tsv) from the tree logs; a row
  only for a log ending in FAMILY CERTIFIED BY TREE. It reads the part count from the tree's append-only `run.log`,
  because a resumed tree truncates its stdout log.
- **`scripts/implied_closures.py OUT [--all]`** (2026-12-08): closures by restriction.
  - It accepts a pair only if A's generators fix A's last d vertices and restrict exactly to B's generators, read from
    the real family lines (A's batch input, B's input beside its `.check`, or `cube-tree/a3/fam/`).
  - Tests: `scripts/test_implied_closures.py` (8, including a k = 4 brute-force oracle over 7 small families).
    3 mutants are caught.
- **`results/cube-tree/a3/basefam.py`** (2026-12-08): writes the pure Z_N base family of each open wave-3 282 family
  to `fam/y{N}_{sizes}_f{f}_a1.txt`, with mixed_syms for lex, and the list to `basefam.tsv`.
  - It checks every member from its file: its first generator is the base's translation, and every member part is a
    union of base parts. Mutation: wrong bases give "generator differs" or "part split".
- **`a3/triage-base.sh LIST`** (triage.sh writing `triage-base.tsv`), **`a3/reopen-base.sh NAME LANES CAP`** (phase 2
  for a base sample) and **`a3/ycontain.py`** (containment between slices).
- **`a3/ytreesr.py LANES DEPTH MAXEST MINLEFT`**: ytrees.py from the expensive end. It shares `ytrees.tsv` and writes
  to `ytree{D}r-NAME`.
- **`a3/ytrees2.py LANES DEPTH MAXEST CAP [--reverse MINLEFT | --lb]`** (2026-12-08 09:5xZ): the member-tree runner
  with the re-split cap as a parameter, and `--max-nodes 65536`. `--lb` takes the lower-bound families, lowest bound
  first. Tree directories are `ytree{D}-`, `ytree{D}r-` and `ytree{D}b-`. All modes share `ytrees.tsv` (claims and
  verdicts).
- **`a3/yresume2.sh NAME DEPTH LANES SUFFIX CAP`:** rewrites the pending cases' cap of a STOPPED tree, then resumes
  it and records the end.
- **`a3/capab/run.sh NAME CAP LANES`** (rerun a finished member tree at another cap) and **`capab/z282sub.sh`** (a
  mini-tree whose roots are sampled cubes of known CPU): the cap A/B harnesses.
- **`a3/tally.py`:** one-screen status (cube-tree and implied closures; wave 3 at 282–286 by n: certified, tree,
  implied, open; the member queues). Run it after `scripts/ledger_cubes.py` and `scripts/implied_closures.py --all`.
- **`scripts/cube_tree.py`** (12-08 11:5xZ, md5 c440d8dc…, on both machines): the leaf check uses auto chunks
  (`check_chunk_size`: about 4 per job, between 25 and 200 leaves; `--chunk N` still forces a size). Before, a
  1,000-leaf tree's check ended with one process working through 200 leaves alone.
- **`scripts/perm_families.py` `mixed_syms(..., relative=True)`** (12-08, opt-in): adds the smallest part-preserving
  shift of each later copy. **`a3/famx.py`** writes `famx/NAME.txt` (same name and generators, extended symmetries)
  for the open members. **`a3/ytrees3.py`** runs member trees on famx at cap 30 with `--max-depth 30`, into
  `ytree10x*`. **`a3/yfresh.sh`** reruns an already-claimed family fresh on famx. **`a3/capab/a85ab*.sh`** are the
  a85 A/B harnesses.
- **`results/cube-tree/a3/bookkeep.sh [--no-push]`** (12-08): one bookkeeping pass (`ledger_cubes.py`,
  `implied_closures.py --all`, `tally.py`, `docsync.py`, publish). **`docsync.py [--dry]`** rewrites the counts in the
  wave-3 README (`<!-- w3status -->` block), the ledger README (`<!-- ctstatus -->` block) and three sentences of the
  public note. It refuses unless each pattern matches once, and asserts no family appears twice in the cube-tree
  ledger.
- **Operational note (12-08): the `Monitor` run.log watcher is best-effort.** It did not deliver 2 of the 5 matching
  lines that day (a 15:59Z exit 2 and a 21:51Z exit 5), although its filter matches both. The cause was not found.
  **The reliable net is `results/cube-tree/a3/tally.py`'s NEEDS ATTENTION line,** which every `bookkeep.sh` pass
  prints: every family whose last `ytrees.tsv` result is not exit 0.
- **`scripts/cube_tree.py`** (12-09, md5 8d731bb1…, both machines): leaf-check chunks are dealt round-robin
  (`chunk_leaves`), so expensive late leaves do not pile into one final chunk.
- **`a3/ytrees5.py ... --budget CPU_H`** (12-09, production): member runner with a per-family CPU budget (pause past it
  with state saved, exit field `B`) and `--max-depth 40`. **`tally.py`** prints `DEFERRED at budget` separately.
  Reminder: shell loops over multi-word items must use Python or `sh`; zsh does not word-split (12-09 incident).

## 10. Rented compute: the Vast.ai kit (2026-12-11; `../../results/vast-trial-20261211/`, README there)
- **Choosing a box:**
  - **`ramsey-mw/docker/vast-ai/vast-manager.py --sat`**: ranks offers by $ per M4-equivalent lane-hour from
    `sat-factors.tsv`. Merged into ramsey-mw develop: #234 (e72f571) and #235 (ac26e1f, snapshots).
  - It also saves a market snapshot on every run.
- **Measuring a box:**
  - **`bundle-scripts/sat_probe.py`**: every lane on 16 reference cubes, with staggered starts and a 20-s warm-up;
    prints per_thread, m4eq, bad, mode, steal and sys_share (the kernel's share of solve CPU, since 12-12).
    `probe_box.sh`'s `numa` mode runs the dual-socket diagnosis. `probe.sh` and `probe_box.sh` (a `scaling` mode sweeps 46,
    96, 192 and all lanes) wrap it.
  - **`vprobe.sh OFFER BID NAME whole|slice|scaling`** (fdbe5939…): rent, rebuild the bundle (`make_probe_bundle.sh`,
    which checks the solver source md5), probe, bring the result home, and always destroy.
- **ARM64 benchmark.** Check the architecture separately when comparing offers. A CPU absent from
  the ranking table can still be available. For the [GB10 test](../experiments/solver-and-machines/rented-compute-benchmarks.md#gb10-cpu-benchmark)
  we built the locked solver in a Linux ARM64 Rust container and ran only the reference probe.
  Record the actual CPU quota and the host architecture alongside the advertised processor name.
- **Sustained comparison.** For the [GB10 hour](../experiments/solver-and-machines/rented-compute-benchmarks.md#gb10-one-hour-cpu-test), the probe
  recorded the worker, case, start and end times, CPU time, solver status, clause count and exit code
  for each solve. We checked the trace digest, verified that all 19 workers covered the full window,
  and recomputed performance from the per-case M4 reference times.
- **[ARM market comparison](../experiments/solver-and-machines/rented-compute-benchmarks.md#vast-arm-options).** Search ARM64 separately, count
  distinct machines and record verification status. Price disk, downloads and proof uploads separately.
  Use actual charges for a completed test. A host's minimum bid can change before startup.
- **[GB10 CUDA test](../experiments/solver-and-machines/rented-compute-benchmarks.md#gb10-cuda-benchmark).** The ARM64 Rust container exposed the
  NVIDIA driver. We used the CUDA driver API and NVRTC 12.9 to compile the counting kernels on the host.
  Record device event times, elapsed time including copies and waits, and checked throughput under
  sustained load. Compare CPU-only windows with windows running the same solver alongside CUDA.
  Keep the input graph, order of requests, count of forced vertices and result checks fixed.
- **Running trees:**
  - **`make_run_bundle.sh QUEUE OUT`**: bundles the parked trees.
  - **`bundle-scripts/drive.sh`** (138ce79f…): runs C trees × L lanes, honours a STOP file, and records the real exit
    code since 12-11.
  - **`run2-20261211/`**: the run tools (launch, pull loop, finisher2, stopper2, outcome classifier, watch); README
    there.
- **Bringing results home:**
  - **`pull.sh`** (dadc8687…): rsync every 5 min, after `hide_split_certs.py` (dffdc9ed…) leaves split cubes'
    certificates on the box.
  - **`merge_tree.sh TREE [--partial|--open|--crashed]`** (29dee520…): merges a box's tree home as V, B, code 2 or
    recovered B.
  - **`finish_tree.sh TREE END-ISO`** (279ae1d0…): waits for a post-end pull (by epoch), merges, checks hints and
    certificates, then runs the 5% sample check.
  - **`a3/certq-run2-20261211.sh`** (c49044a8…): full certification of sample-passed trees, chained after the
    previous queue.
- **December 16 checkpoint handling.** The collector compares the original tree hash and saved assignments,
  requires proofs and hints for new closed leaves, checks the partition, and merges a stable copy.
  A partial tree returns to the parked queue. For a finished tree the M4 checks a seeded 5% sample,
  rounded up per family. The whole family enters the full tree ledger only after every leaf passes.
  The transfer step compares SHA-256 hashes before freeing space occupied by duplicate remote files.
  A checksum verifies transfer integrity. The proof checker establishes the result within the leaf's assignments.
- **Memory-aware ranking (12-12, ramsey-mw PR #236):**
  - `vast-manager.py --sat` holds whole hosts of 64+ threads to a knee of 24 lanes per estimated channel. It adds
    Run, GB/thr, Ch and Mem (LOW-RAM) columns, and uses a measured machine's own numbers from `machine-scores.tsv`.
  - **`node_check.sh HOST PORT [KNOWN_HOSTS]`** (653cf87d…): one ssh call, ~2 s, before setup. It reads the per-node
    memory from sysfs; exit 3 = STARVED or REMOTE.
  - **`record_machine.py RESULT INSTANCE_JSON`** (f5999163…): upserts a machine's measured curve. Whole rentals only;
    it merges curves and starts afresh if the RAM changed by >10%.
  - `vprobe.sh` (d8d1c33a…) saves `instance.json`, runs the node check and records the machine by itself.
- **Safety:** `.claude/skills/ramsey-vast-ai/vast-guard.sh` (ba366fa1…), every 60 s. It destroys `claude-*` instances
  that are past their TTL, stuck, or stopped after loading, and logs their state fields. An in-instance self-destruct
  backs it up.
- **Tree budgets (12-13):**
  - **`results/cube-tree/a3/ytrees6.py`** (9bc305d9…): `ytrees5.py` with:
    - R1 early park;
    - one extension when 3 CPU-h or less is estimated to be left;
    - R4: park again when the estimate that earned extra budget goes infinite;
    - `--resume D1,D2,...` and `--dry`. Production on the M4's four lower-bound runners
    from 20:42Z.
  - **`a3/tree_est.py DIR...`** (26eb56f4…): a tree's CPU used, pending pieces, frontier split rates and the
    branching-process estimate of the CPU left.
  - **`a3/park_backtest.py`** (df1ba8fd…): replays every `ytree10x*` tree and scores the early-park rules.
  - **`a3/est_backtest.py [--rank]`** (2e4d57b0…): replays closed trees to a cut, compares the frontier and
    depth-trend estimates with the true remainder, and ranks the parked trees by both.
- **`scripts/build_inventory.py [--out PATH]`** (cb8bbdf8…, 12-14): one SQLite database of every family in
  every screen.
  - **Sources:** the raw per-family JSONL records, every `.check` verdict line, the ledgers, the cube-tree states
    and the runner queue.
  - **Output:** `ramsey-scratch.noindex/inventory/ramsey-families.sqlite` on the NVMe.
    - The first build took 4 min and holds 4,580,674 families, 4.8M runs and 9.0M check lines (4.0 GB).
    - The [14–15 December audit](../ledgers/inventory-audit-2026-12-14.md) matched all 999
      completed names to evidence. Six field proofs and 960 multiplier replays passed individual LRAT checks.
      The other 33 names match certified inputs. Four rejected-only names remain a separate review.
  - **Use:** tables `families`, `runs`, `checks`, `trees`, `ledger_*` and `meta`; views `status_by_class` and
    `open_at`.
- **`results/gb10q-20261218/gb10q.py` (12-18/19): unattended cheap-box controller.** Watches the Vast market every
  5 min for GB10s under $0.03/h all-in; rents (label + in-instance TTL + `--cancel-unavail`, vast-guard as backstop),
  uploads `kit.tgz`, builds the solver natively, runs a 60-s speed gate, then feeds parked trees (`kit/vdrive.py`, CPU
  budget per tree). Pulls every 5 min; merges ended trees home (backups first; cert-less closed cases reset to
  pending), runs the 5% sample check, unlocks. On a lost box it crash-merges from the last pull. Commitment rule:
  spent + live boxes to TTL + a new box's 24 h ≤ $3. Stop cleanly with `touch STOP`. `make_kit.py` asserts the solver
  source md5s (since 12-19: solver S); `test_merge.sh` tests the merge paths on a scratch tree. Since 12-21 04:28Z a
  box on trees joins a pass that opens later (at least 76 unclaimed families): it stops its trees cleanly and
  starts zdrive (phase `tz`; `test_tz.py`, stubbed).
- **`--retry-seeds N` in `scripts/cube_tree.py` (12-18):** a case that times out is rerun up to N times with
  `PERM_UP_SEED=1..N` at the same cap before it splits; `retry_cpu` and `tries` are recorded per node and count toward
  budgets. Needs a solver with the seed switch (20261218S).
- **C3 helpers ([`results/c3-main-20261218/`](../experiments/wave-3/full-certification.md)):** `feed_m1.py` (keeps the M1 one base ahead on the M4's queue, with an
  exclusive claim), `chain_m1b.sh` (starts the M1's second queue only after a clean first), `m4_lanes.py` (raises the
  M4's check jobs as the P-tests free lanes).
- **gb10q repair tools (12-19, [`results/gb10q-20261218/`](../experiments/solver-and-machines/gb10-queue.md)):** `repair_stale_certs.py [--dry-run]` (finds closed leaves
  of every gb10q-merged tree whose home certificate does not end `end complete`, moves it aside and sets the leaf
  pending; run only with gb10q stopped) and `repair_run.py` (re-solves the closed trees' pending leaves at home with the
  production solver and rule, ends each with the normal 5% check, then checks each re-solved leaf alone).
  `gb10q.py`'s `home_cert_ok()` is the same completeness test, used by its pull and merge.
- **`scripts/vast_market_recorder.py` (12-19, the owner):** read-only Vast market recorder. Every 30 min it saves the WHOLE
  offer inventory twice (type ask = on-demand, type bid = interruptible), unfiltered and raw (all ~100 fields per offer,
  rented ones included), to `$RAMSEY_SCRATCH/vast-market-snapshots/recorder/YYYY-MM-DD/
  HHMMSSZ-{ask,bid}.json.gz`; ~3 MB a round, ~150 MB a day. Detached (not launchd: TCC blocks the NVMe), so restart it
  by hand after a reboot; `results/health_check.py` flags it down or stale.

### Publishing the documents (rebuilt 2026-12-22)

`python3 scripts/publish_ramsey_docs.py --push` builds the whole public repository in a staging folder, checks it, and only then replaces
the public copy.
- **The private folders keep their layout.** `scripts/docsite.py` maps each source to its public place, rewrites links whichever layout they were
  written for, turns quoted paths of published pages into links, and puts a status line under each title. Tests:
  `test_docsite.py`.
- **The registry** is `docs/docmap.jsonl`: one row per page with `src`, `public`, `title`, `status`, `covers` and a one-line `summary`. **A new
  README or dated doc without a row is published under `experiments/unfiled/` and reported:** add its row.
- **Hand-written public pages** live in [`docs/site/`](../README.md), laid out like the public repository: front page, results, topic pages, archive indexes, images.
- **Generated:** [`STATUS.md`](../STATUS.md) and its chart (by the public [`scripts/status.py`](../scripts/status.py), from the ledgers and [`ledgers/passes.tsv`](../ledgers/passes.tsv)), [`MAP.md`](../MAP.md), and the page
  lists on topic pages. `scripts/pass_table.py` writes `passes.tsv`: a colouring counts only after its recount.
  Tests: `test_pass_table.py`.
- **It refuses to publish** on a broken link or anchor, a count that disagrees with the ledgers, a hit in the privacy scan, or an
  unverified zero reported at 282 or more vertices.
- `--out DIR` builds and checks without touching the public copy. `--preview` updates it without a commit.

## zerohunt-20261220/hunt.py and certify.py (2026-12-20)

- `hunt.py LIST OUTDIR JOBS CPU_CAP SEED|none`: whole-family solves with `PERM_UP_CONFIG=sat`, lex 256 and a
  process-CPU cap (`PERM_UP_SPLIT_CPU`).
  - Results are keyed by (family, seed) and resumable. CPU comes from `os.wait4`. A timeout's certificate is deleted.
  - A zero prints `ZERO name`; it writes ZEROS.txt and alerts the desktop only for n ≥ 282.
  - Use `none` for the seed (see insights §23).
- `certify.py OUTDIR`: `zerosweep/certify.py` with this layout's paths. It runs `check_perm_cert.py LINEFILE CERT 8`
  per complete family into `OUTDIR/certified/`.
- Afterwards, append a code `C` row per CERTIFIED family to `a3/ytrees.tsv` so that no runner restarts it
  (`mark_c.py`, below, does this).
  - Since 12-20 17Z it makes one attempt per family: a `.check` that exists is skipped, CERTIFIED or not. A REJECTED
    or NOT-certified check is for a person; `mark_c.py final` turns it into an `R` row.
- `mark_c.py OUTDIR pending|final`: retires the cube trees of refuted families.
  - `pending` (run it while production is paused): a code `C` row "closed elsewhere ... certification PENDING
    (OUTDIR)" for each new complete family. It also empties any `runner-*.current` naming one, because
    `ytrees6 --auto-resume` restarts that tree without reading ytrees.tsv. `tally.py` shows pending rows under NEEDS
    ATTENTION until their `.check` is CERTIFIED.
  - `final` (after certify.py): a `C` "... CERTIFIED (path) FINAL" row, or an `R` "NOT certified ... restore the
    tree by hand" row. Run it twice and nothing changes.
- `run2.sh` (the 1,200 CPU-s pass) and `run4.sh` (the 3,600 CPU-s pass): brace-group drivers.
  - run4.sh waits for a running pass, then marks it pending, builds the next list (`mklist4.py`) and runs the
    pass with production paused. Every 5 min it pulls the M1's results and marks refutations pending; one
    certification at a time runs alongside. When the pass ends it removes PAUSE-PRODUCTION, finishes the
    certification and marks the verdicts FINAL, then keeps following the M1 until its share ends.
  - `mklist4.py`: every family the previous pass left open (timeout, no zeros), in its order, minus the M1's share
    and minus anything closed since (ytrees code 0, V or C, or implied by restriction).
- The M1 copy, `~/ramsey-sat/lexkit/zerohunt/hunt.py`, differs only in the solver and scratch paths. `pull_m1.py`
  copies the M1's results.jsonl home and the certificates of its complete families to the NVMe (temp name, then
  rename, size-checked). It raises the zero alarm for an M1 zero.
- **The whole-family pass ladder** (insights §23): 300 → 1,200 → 3,600 CPU-s, each pass only on the previous pass's
  timeouts. Before a pass: pause production (`touch a3/PAUSE-PRODUCTION`, SIGTERM the `cube_tree.py run`
  processes; they save state and exit 5). Check the Paley(281) control on any new machine (`smoke/controls.txt`:
  found in under 1 s).

## lanesweep-20261220/lanesweep.py (2026-12-20)

- `lanesweep.py BIN REFDIR OUTDIR LANES[,..] [--secs 300] [--warmup 60]`: throughput of N concurrent solver lanes on
  the 16 probe-ref cubes.
- Delivered = M4-reference CPU of the solves that end inside the window ÷ the window. Run the arms ABCCBA, with
  production paused.
- **Shared whole-family passes (12-20, [`results/zerohunt-20261220/`](../experiments/wave-3/whole-family-passes.md)):**
  - `hunt5.py LIST OUTDIR JOBS CAP none` is `hunt.py` plus claims: `OUTDIR/claims/NAME` is created with O_EXCL before a
    solve. It skips families others claimed and families now in the implied ledger, and finishes with a sweep for
    released families.
  - gb10q runs the GB10 side (`kit/zdrive.py`). `zq.json` names the pass the GB10s join.
  - To start a new pass: make its list, `mkdir PASS/claims`, point `zq.json` at it (gb10q reads it at every claim),
    and run `hunt5.py` on the M4.
  - `certify.py` holds an flock per OUTDIR, so several callers are safe.

## ramsey-console (2026-12-20; public github.com/benfff85/ramsey-console, GPL-3.0)

- A read-only admin console of the family search, run on the M4 behind the stack's nginx.
- `collector/collect.py` (standard-library Python) reads `results/`: the family index, `.check` verdicts, the tree
  ledgers, cube-tree nodes and logs, the zero-hunt passes and gb10q's state, plus `ps` and the M1 over ssh. It prints
  one JSON snapshot and never writes there.
- Statuses: closed (full certificate), solved (5% sample), refuted (proof check pending), zero (a candidate colouring;
  it outranks everything and puts a banner on every page). A missing or short family index makes the collector exit 2,
  and the site keeps its last snapshot.
- Spring Boot 4.1 on Java 27 stores a snapshot in SQLite every 5 min and serves a React 19 app that also reads well
  on a phone. The service runs an installed copy of the collector, so a repo edit changes nothing live until
  `ops/install.sh`.
- Tests: `collector/test_collect.py` (a synthetic results tree) and `mvn test` (a throwaway SQLite file).

## Z1 distance (Toeplitz) search — 2026-12-21, built, not launched

- `perm-sat-up --toeplitz INPUT K MAX_ZEROS CERT_DIR CPU_SECONDS` (`src/toeplitz.rs`): input `toeplitz-v1 NAME N K L`
  plus a prefix line. Refuses every `PERM_UP_*` except CONFIG and SPLIT_CPU. The certificate is created with
  `create_new` and holds R/B clique records, Z witnesses and `end complete|timeout|stopped`.
- `scripts/toeplitz_input.py` writes inputs; `paley281_prefix` reads `ramsey-docs/data/paley281.txt` and checks it
  against the QR rule before using it.
- `scripts/check_toeplitz.py INPUT CERT --name --n --k --length --base {0,17,281} [--result JSON]`:
  - `checked_witness` / `checked_unsat` / `unresolved` exit 0; REJECTED exits 1; a missing tool or scratch exits 3;
  - LRAT runs under `PERM_CERT_TMP` or the NVMe only.
- `scripts/toeplitz_gate.py`: `classify()` (control / duplicate / pending / eligible), a locked JSON registry,
  `preserve()` with SHA256SUMS, and `recount_k8` via `promote.sh --dry`. Production mode raises
  ProductionUnavailable.
- `scripts/run_toeplitz.py ARM [--budget-h H] [--live --bin B] [--resume] [--ack ID]`: dry run by default; writes
  `results/toeplitz/z1/attempts/*.json` plus `prefix.json` and `reach.json`; pause with `Z1-PAUSE`.
  Runbook: [`docs/toeplitz-runbook.md`](../experiments/toeplitz.md).
- Tests: `ZBIN=… ZTMP=… PERM_CERT_TMP=$ZTMP/proofs python3 -B -m unittest discover -s scripts -p 'test_*toeplitz*.py'`
  → 42 OK. Reports and console screenshots: `results/toeplitz/z1/tests/`.
- `scripts/backup_nvme.py [--if-due HOURS]` (12-21): the daily copy of `single-flip-check` to the external NVMe
  (`ramsey-backup.noindex/single-flip-check/`: `current/`, `versions/` for 7 days, `last-success.json`). Folder by folder,
  because `results/cube-tree` holds over 4 million small files. Skips Cargo builds, the venv and `__pycache__`.
  - Refuses to run when the drive is not mounted, has under 200 GB free, or key files are missing from the source.
  - Started by `a3/bookkeep.sh` (`--if-due 22`); `health_check.py` reports a last good copy over 36 h old.
  - Tests: `python3 -B -m unittest scripts/test_backup_nvme.py` (19). First copy 5.1 M files, 22.9 GB, 33 min; an
    update takes about 5 min.
- `scripts/nvme_squeeze.py run FOLDER… | finished | all | verify [FOLDER…] [--jobs N]` (2027-01-02): macOS's transparent file
  compression for finished proofs on the external NVMe. Same name, date and bytes for every reader, 2.4 times less room.
  - Replaces a proof only after its compressed copy was read back from the drive with the same SHA-256. Stops at the first
    difference (exit 3). Leaves alone anything that is running, unfinished, or changed in the last hour.
  - Keeps every proof's SHA-256 in `proof-hashes/` on the drive. `verify` compares them all again (16 min).
  - `finisher.py` calls it after each bookkeeping pass. To stop it between batches: `touch STOP-SQUEEZE` in the scratch folder.
  - Tests: `python3 -B scripts/test_nvme_squeeze.py` (20).
- **The test below 282** (12-21, [`results/below282-20261221/`](../experiments/below-282.md), README there):
  - `census.py LIST.tsv RESULTS.jsonl JOBS CPU_CAP`: rebuilds each family from its name, solves it with the pass settings,
    recounts any zero at once and keeps a random 5% of proofs. Resumable. `CENSUS_*` variables move it to the M1.
  - `check_zeros.py`: recounts every zero (edge orbits by flood fill, plain clique count) into `zeros.tsv`, then runs
    `check_sample.py` (the 5% proof check). `mklist.py`, and `mklist8.py` / `mklist9.py` in [`zerohunt-20261220/`](../experiments/wave-3/whole-family-passes.md), build the lists.
  - `zerohunt-20261220/run8.sh PID`: the M4's driver from run7's end. Tests: `test_census.py` (8).
- `gb10q.py` tests (12-21): `test_price.py`, `test_revive.py`, `test_below282.py`, `test_tz.py`, in [`results/gb10q-20261218/`](../experiments/solver-and-machines/gb10-queue.md).
- **`results/cube-tree/a3/m1import.py`** (12-23) brings trees the M1 parked to the M4, where the M4 and the GB10s resume them. `m1sync.sh` runs it at each bookkeeping pass. It copies
  the tree and the proofs of its closed cases, sets a case without a complete proof back to pending, and moves the M1's copy to `w3/imported/`. `--dry` lists what it would take.
  It sends the proofs with tar, because macOS's `rsync --files-from` stops at the first missing name.
- **To stop the M1's trees, stop both processes:** SIGTERM to `m1trees.py` leaves its `cube_tree.py` running.
