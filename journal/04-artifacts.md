# Artifacts: records, important states, and how to verify them

All paths are relative to `single-flip-check/` unless they start with `~` or name an app repo. The seed format is in
[`00-README.md`](README.md). **Verify before trusting:** [`05-tools.md`](05-tools.md) §1 gives the counter commands.

## Records

| what | where | md5 | notes |
|---|---|---|---|
| Paley(281), K8-free (the R(8,8) ≥ 282 witness) | `results/paley281.txt`; regenerate with `paley_gen` | — | 0 mono K8, 5,979,680 mono K7 |
| **Best K282: 24,927 mono K8** | app DB `graph` id 5578937 (`ramsey-dev`; `GET /api/ramsey/graphs/5578937`) | — | Paley(281) + 1 core; approved into the DB 11-02 |
| Paley(281) + row-optimised vertex, 27,401 | `results/paley282_opt.txt` | — | the June construction seed |
| **K246** (c204 + 42 extras), K8-free | `results/repair/ladder-seeds/n246.txt` | 84dfa9f3… | 11-29 22:39Z, via the ∞ lift of n244 |
| K245 (two) | `ladder-seeds/n245.txt`, `n245-b.txt` | 39fd5563…, 904ccc57… | |
| K244 | `ladder-seeds/n244.txt`, `n244-u.txt` (= n246 − ∞ pair) | a17edacb…, fc1e786d… | |
| K243 seeds | `ladder-seeds/n243*.txt` (n243, -b … -n, -u*) | see `ls` | -u* = n244-u minus one red-heavy vertex |
| K221 / K234 symmetric zeros | `results/repair/gspace/sym/z17a.zero.txt`, `o3-10.zero.txt` | bb789496… (o3-10) | c204 + orbits of extras |

**Verification pack (12-07):** [`results/verification-pack/`](../ledgers/verification-pack.md) holds n246, n245, n245-b and the K247 14-state with md5s and four-counter
recounts from both machines (0, 0, 0 and 14 mono K8).

**Copies on the M1:** `~/ramsey-sat/results/repair/ladder-seeds/` mirrors the ladder seeds (checked by md5 for
n244/n244-u, 2026-12-01).

## Frontier states (2026-12-05; counts rechecked by clique_census)

| state | where | conflicts | status |
|---|---|---|---|
| rung 245, n244 lineage | `results/repair/dead/frontier/v245-9.txt` (md5 7bfec6c0; also `dead/bw/s9.txt`) | **9** (6 red + 3 blue) | viable, 0 rigid; plateau |
| rung 245 | `results/repair/dead/frontier/m1-I1-22-best.txt` | 10 | viable (M1 I1-22) |
| rung 245, n244-u | `results/repair/dead/frontier/v245-48.txt` | 48 | viable |
| **K247 lifted from the 9-state** | `results/repair/dead/frontier/k247-lift-best.txt` (md5 0a1ee768); the lift itself is `dead/bw/lift/s9.lift.txt` (44) | 44 → 22 → **14** | viable; the chain was flat for its last 11 rounds |

**The scratchpad** (`<scratchpad>`) is **ephemeral**: macOS deletes files unused for 3 days.
Copy anything that matters into `results/`.

## Guard data

- `results/repair/ladder-seeds/guard300-{n244-u,n244,n246}.txt`: rigid mono K7s among the extras (cheapest internal
  flip ≥ 300).
- `guard-*.txt`: the same at T = 1000.
- Format: `COLOUR v1 … v7` (0 = red, 1 = blue).

## Certificates and screens

- **Structured-family screens:** `results/{cayley-families,coset-families,perm-screen,primitive-families,cube-bulk,field-screen}/`.
  - Each `*.jsonl` record holds one family's status. A "complete" verdict counts only with a CERTIFIED check line.
  - Large chunk directories are gzipped after use.
- **Completion uniqueness of Paley(281) − v:** [`docs/2026-10-10-completion-uniqueness.md`](../experiments/paley-281/2026-10-10-completion-uniqueness.md), with its cube logs.

## Recorded oracles for kernel changes

- [`results/repair/dead/speed/`](../experiments/ladder-k246/repair-speedups.md):
  - `runs.sh`: six fixed runs;
  - `oracle.end` / `oracle.md5`;
  - the inputs `i1`–`i4`.
- Any rebuilt `repair` must reproduce both files byte for byte. The same runs reproduce on the M1 build.
- **2026-12-07, A3 and X2:**
  - `scripts/cube_tree.py` (md5 689975baa4250096ad2ebd5ae8728df7) and `scripts/test_cube_tree.py` (md5 33214b84704951d0e57a186ec2d2acb5): 17 tests, 4 slow.
  - `scripts/check_perm_cert_cube.py` with ties (md5 dfb2df76990103e66a2cca08414aa074); backup `.bak-20261207-preties`.
  - [`results/cube-tree/`](../experiments/wave-3/cube-trees.md):
    - `tfam/`, the test families: circulants t17–t106 and doubled ds/dd families;
    - `mini/`, the small calibration;
    - `cal-c282/`, the 282 calibration (A.jsonl, A.time, A.check, B/, C/; certificates on the NVMe `cube-tree/cal-c282/`);
    - `a3/`, the A3 runs.
  - On the M1: `~/ramsey-sat/lexkit/cubes/` (run-cube.sh, semi35x4i/), with `bin/perm_sat_up-20261207D` copied
    (md5 3b1314ce…, identical).
  - `results/x2-twisted/x2_twist_check.py` (md5 d228ba7ddd7d051031ea622beb6551bd) and `run8.log`, the 8-point brute force.
  - 2026-12-08:
    - [`results/ledger/implied-fixedpoint.tsv`](../ledgers/implied-fixedpoint.tsv) (84 rows, md5 fa35d7a398474049318e0abd0ce64c92) and `implied-fixedpoint-all.tsv` (602 rows, md5 ba5c6006f5ef66c9ed282603b83e8af6);
    - `scripts/implied_closures.py` (md5 16cbe51be12c19180374ec7d2506eb21);
    - `results/cube-tree/a3/basefam.py` (md5 424dcf90fb94fae10e943530ecdb58b3), with `basefam.tsv` and the 72 base family files `fam/*_a1.txt`;
    - `a3/ycontain.py` (md5 e1f1fb080795935b5a2391a74cb97ed8), with `y-certified-20261208.txt.gz` (175,621 certified y-names).
  - 2026-12-08 (afternoon):
    - `scripts/cube_tree.py` (md5 c440d8dc3cb4a4eaccf5db6aaf00e4a6; M1 identical) and `scripts/test_cube_tree.py` (c001e64ad37d2ffeb68e5ba6e69fd528);
    - `scripts/perm_families.py` (93e2a80d85100bca1f96a371c5999fa9) and `scripts/test_perm_families.py` (20ed2e654c74ffb81f5850f3b03e93b9);
    - `scripts/implied_closures.py` (a1503ed1a4ed37bf01db22fbdd9eb06a);
    - `results/cube-tree/a3/ytrees3.py` (f180ebbef3b9ffcd429400432835dc08), `results/cube-tree/a3/famx.py` (b8c41bd14bc30480567e704837a8293d) with `results/cube-tree/a3/famx/` (534 files) and `results/cube-tree/a3/famx.tsv`;
    - `results/cube-tree/a3/reopener.sh` (6c5e8fbff21c3eb49f1d649c565bb0e1), `results/cube-tree/a3/yreopen.sh` (20bbb269defcf061c90b9e2f6df4f755), `results/cube-tree/a3/yfresh.sh` (cb0a51a75f112cd550a8dd8c075820f2), `results/cube-tree/a3/tally.py` (35edff4dc5e559ccce92061ebb51f262);
    - the A/B data in `results/cube-tree/a3/capab/`.
  - 2026-12-09:
    - `scripts/cube_tree.py` (md5 8d731bb138dc33dfa38f9c8759d2ef15; round-robin `chunk_leaves`; M1 identical);
    - `scripts/implied_closures.py` (043645eea38b1a0193f87bdb4f86acbc);
    - `results/cube-tree/a3/ytrees5.py` (34bd97a5bb7e588618aa18216f2b6bba) and `results/cube-tree/a3/tally.py` (f4cafe50ddabed1a9e8ab70686a92188);
    - `results/cube-tree/a3/docsync.py` (f5e6449d80e1692e39c45e5187ad244a) and `results/cube-tree/a3/bookkeep.sh` (9fd645d0a08c4e2a7cf280ca51dbd970);
    - `results/cube-tree/a3/ytrees.tsv`, which holds the deferred (`B`) records; backup `ytrees.tsv.bak-20261209-0637`.
    - On the M1: `~/ramsey-sat/lexkit/cubes/chain-g282c.sh`.

## Rented-compute data

- **December 16, 2026.** The Ryzen 9 9900X and Threadripper PRO 9975WX probes added two rows to
  `sat-factors.tsv` (snapshot MD5 `bff01c5fcd8ba00151ba36c6a0440c7b`). The
  [comparison](02-approaches.md#december-16-compute-comparison) also uses one pass through the same
  16 inputs on each Mac. The public [sample ledger](../ledgers/cube-tree-sampled.tsv)
  identifies the local checker and its seed. The raw checkpoints and proof files remain private.

- **2026-12-16, 23:54 UTC.** Added the [GB10 CPU measurement](../experiments/solver-and-machines/rented-compute-benchmarks.md#gb10-cpu-benchmark)
  to `sat-factors.tsv` (snapshot MD5 `8d16ec2f9a26dab39ba8238d32fbb765`). The marketplace calls the CPU Cortex-A725.
  The reference set and solver source match the x86 tests. The local trial kit retains the raw probe output.

- **2026-12-17.** The [hour-long GB10 probe](../experiments/solver-and-machines/rented-compute-benchmarks.md#gb10-one-hour-cpu-test) adds a second
  host to the comparison. The private trial kit retains the per-solve trace, its SHA-256 digest and a
  replayable analysis. The updated `sat-factors.tsv` has snapshot MD5 `871ee5dff8e557fe639010deba065564`.

- **2026-12-17.** The [CUDA comparison](../experiments/solver-and-machines/rented-compute-benchmarks.md#gb10-cuda-benchmark) uses the public
  [graph with 24,927 monochromatic cliques](../data/k282-best-24927.txt). The private trial kit
  retains the CUDA kernels, Rust replay, checksums, timing records, per-solve traces, sensor samples
  and a dated [ARM inventory](../experiments/solver-and-machines/rented-compute-benchmarks.md#vast-arm-options). The benchmark used solved cases.
  It changed no search results or proof classifications.

### December 11–12 snapshots
- **`results/vast-trial-20261211/sat-factors.tsv`** (md5 5698fbcc56196efb34842ce977466498): one row per speed
  measurement (box, CPU, lanes, per_thread, bad, mode, steal, warm-up); read by `vast-manager.py --sat`.
  - `sat-factors-excluded.tsv` (cd277553fbab36698d311bc0ac1164b8) keeps the startup-biased 0.04 gate row on record.
- **12-12 04:0xZ:** `sat-factors.tsv` gained the 9K84 sweep (5 rows; md5 d0b18f2777fa6ccf1a0892ebf412770a); `machine-scores.tsv` has 8
  machines (md5 b733468988749805ebd4a45d9e1db193); `oracle_memaware.py` checks 8 machines and 3 mutations (1ab6c14e48d51bc5b1012b695608cd40).
- **12-12:** `sat-factors.tsv` now has 24 columns, adding `ram_gb` and `node_mb` (backfilled; md5 90b2a71254dd8f66084808f548a96e53; excluded
  file ba1e6f39cd61cd95c71970e90d11389a; `.bak-20261212` copies kept).
- **`machine-scores.tsv`** (md5 3653972f1b2b727299c2ae1dea59dc31 at creation): measured curves of exact Vast
  machines by `machine_id`, 7 rows on 12-12. `--sat` reads it before any estimate. `record_machine.py` adds rows,
  and replaced rows go to `machine-scores-history.tsv`.
- **`oracle_memaware.py`** (8fa79e6449d1af4553ad8e12fb510b4a) with **`oracle-offers.json`** (62ee42f9ce9d864dd5c3014ab7ab2d5c): the oracle for the memory rule, checking the
  estimates against the 7 measured machines.
- **`probe-ref/ref.json`** (00749d1865a2322469429a5246b0629c): the probe's 16 reference cubes and their M4 CPU times,
  with `source_md5` 9838e6279b7bca9f7eede2282aa42158, the main.rs of perm_sat_up-20261207D.
- **Market snapshots:** `$RAMSEY_SCRATCH/vast-market-snapshots/offers-<UTC>.json.gz`,
  one per `vast-manager.py` run from 12-11 23:37Z, ~1.6 MB each.
- **Staging** (everything pulled from the boxes): `$RAMSEY_SCRATCH/vast-trial-20261211/`
  and `.../vast-run2-20261211/` (`rt-box1-65321779/` = run 2's lost box 1).
- **Merged trees:** home tree dirs and logs; `ytrees.tsv` records them as `V` (solved on Vast, home certification
  pending), `2` (OPEN, for the reopener) or `B` (advanced and parked).
- **12-12: c282_1_5_m94's leaf certificates moved off the M1** (the owner's OK; the M1 was at 14 GB free).
  - The certified tree's 16,384 gzipped certificates (2.2 GB) are archived on the M4's NVMe at
    `$RAMSEY_SCRATCH/m1-archive/tree14-c282_1_5_m94-certs/`. Verified before the
    delete: 16,384 files, 2,200,288,696 bytes, md5 of the sorted concatenation f3921441b9f633a66543379525dcf92b.
  - The M1 keeps the tree itself (`~/ramsey-sat/lexkit/cubes/tree14-c282_1_5_m94/`).
  - Five stale temp folders from 12-09 in `lexkit/cert-tmp` (1.1 GB) were deleted too. The M1 now has 18 GB free.
- **12-19: solver `perm-sat-up/bin/perm_sat_up-20261218S`** (md5 baf30d588767988c467e3e256d1210bb), production since
  03:10Z. Source `results/ptests-20261218/p3/solver/` (src/main.rs md5 f7fad1c2769db93f3c297480fe7aee43, Cargo.lock
  ed7a326901abba65cd26a10cf7d31ad4). The GB10 build of the previous solver A was md5 1d6c54b924781a10dad688c3b060e5ce.
- **gb10q merged trees:** each merge backs up the home `nodes.json` and log as `.bak-<stamp>-pregb10q`, and writes a
  `[gb10q]` row to `a3/ytrees.tsv` (V = closed, sample check pending/passed; 2 = OPEN; B = advanced and parked).
  Staged box copies live on the NVMe at `ramsey-scratch.noindex/gb10q-20261218/<instance>/rt`.
- **gb10q cert repair (12-19):** stale certificates kept as `<certroot>/<leaf>/<family>.cert[.gz].stale-20261219`
  (59 files, 18 trees); each repaired tree's `nodes.json.bak-20261219-certrepair`; re-solved leaves carry
  `lost_cert_cpu` in nodes.json; `ytrees.tsv` rows tagged `[12-19 cert repair]`; logs `gb10q-20261218/repair_run.log`
  and `repair_check.log`.
- **Full certifications of the P3 retry trees:** verdicts in `ptests-20261218/p3tree/<tree>.full.log`.
- **12-20: wave-3 family definitions published** (ramsey-docs [`data/families/`](../data/families/README.md), the owner: "do 1-4 and include the generator
  files and script"). `perm_families.py` (md5 93e2a80d85100bca1f96a371c5999fa9), `wave3-282-286.txt.gz` (the 2,674
  index families with screen symmetries, from `perm-screen/wave3-symsub/parents-syms.txt`; gz md5
  8fb74da0ae66d5434850fbe0fa8777a0), `wave3-282-cube-trees.txt.gz` (the 535 `a3/famx/` files, sorted, extended lex
  symmetries; gz md5 90894003313e31697302beb0fb933992) and `verify_families.py` (rebuilds every line from its name with
  `mixed_family` / `mixed_syms`, and checks parts against the index: 2,674/2,674 and 535/535, ~9 min). Naming text fixed
  in `results/ledger/family_index.py` and the PRIMER (orbits not copies; N = lcm; the multiplier is in the group; dot
  numbering).
- **2026-12-20 zero hunt** ([`results/zerohunt-20261220/`](../experiments/wave-3/whole-family-passes.md), README):
  - `hunt.py` md5 70588f6b45c3ed7febd742c1ef577b48;
  - `open282.txt` (259 family lines) md5 d70fb6c0415236dd3152ae49ee5df3f8;
  - `run1/results.jsonl` (259 rows) md5 91ea29a1b88b47b995d4d659a057049c;
  - `run1/certified/*.txt.check`: 13 CERTIFIED;
  - certificates on the NVMe under `ramsey-scratch.noindex/zerohunt-20261220/run1/`.
  - the passes after run1 (12-20 afternoon; README sections run2, run3-m1 and run4): `run2/list-all.txt` (241 family
    lines, shuffle seed 20261220) md5 54e9eaeefba65b9147c6e7341abe0090; `run3-m1/list.txt` (the M1's 56) md5
    bf7c6088104baa8315e5158be80bc2e7; `run2.sh` 7783bc4116db913464a8bf29b9c57a84; `run4.sh`
    7af6c5cca8cb4cc28768d43ff78cf118; `mark_c.py` a2d0de7693e2b4556846f140dbf6d8d6; `pull_m1.py`
    1c802b87a8d14811ba973006f0902369; `mklist4.py` 9fe40ca6c74b9dc7e3387a52217c0c3e; `certify.py` (one attempt per
    family) 20a19e6b72fd24403996373c8751112d; `hunt.py` unchanged. Certificates of complete families: NVMe
    `ramsey-scratch.noindex/zerohunt-20261220/{run2,run3-m1,run4}/`.
- **2026-12-20 lane sweep** ([`results/lanesweep-20261220/`](../experiments/solver-and-machines/lane-sweep.md), README): `lanesweep.py` md5
  87dc02e6f740478011b17a73fea75f7c; `run1/arms.tsv` md5 aeed484d522973030ca063c5fe69596a; `run1/solves.jsonl`.
- **2026-12-20 run5 (283–286 pass) and gb10q whole-family mode:** `zerohunt-20261220/run5/list.txt` md5
  16ff14a92d23c94c24d2c097422941c2 (951 families); `mklist5.py` 1221cfa56dd9b86f89c23bd3a8733144;
  `hunt5.py` 0d9f08cfe88e5f11781d94d6f789b835; `run5.sh` 8373e5cc3c2646bd89e79f7f41610aa4;
  `certify.py` (per-directory lock) 5412fe3494f0cea0c0a05735981af77d; `zq.json` = {"dir": "run5", "cap": 300}.
  gb10q: `gb10q.py` c173c1944af2a154284febd79a1e098e, `kit/zdrive.py` 4165885acdd1fd7d411eb62997cf81ef,
  `kit.tgz` d7dd9773db562b780d5e0c089f5b51d3. `health_check.py` 0d3d25eda1550f106b34878547c3ea26.
- **2026-12-21 test below 282** ([`results/below282-20261221/`](../experiments/below-282.md)): `census.tsv` (48,839 families, M4), `census-m1.tsv` (12,000,
  M1), from `perm_families.py --mixed CAND 140 281 20 2` and `perm_orbits CAND 8 0`, shuffle seed 20261221;
  `../zerohunt-20261220/run8/families.tsv` (the sample, same seed). Zeros in `zeros.tsv`. Kept proofs on the NVMe under
  `ramsey-scratch.noindex/below282-20261221/`.
