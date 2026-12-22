# Vast trial, 2026-12-11: cube trees on rented CPUs over SSH

> **Finished** · 2026-12-11 to 2026-12-12 · [The solver and the machines](README.md) · [Home](../../README.md)
>
> **In short:** Vast.ai SSH trial, $1.00 total: seven parked cube trees closed, each passing a 5% sample check at home. Per-lane speed, not benchmark score, decided value; big hosts are capped by memory channels.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

The owner's request: "run a trial for $1 or so … most bang for the $1, target $1 but max out at $2", SSH only.
**Total spend: $1.00. Seven parked wave-3 trees closed, each 5% sample-certified at home.**

## What ran
- Trees parked at the M4's 12 CPU-h budget (`B` in `a3/ytrees.tsv`) were resumed from their home `nodes.json`.
- **Solver:** each box built `perm-sat-up` natively from the same source (`bundle-scripts/setup.sh`).
- **Orchestrator:** a Linux copy of `cube_tree.py` (`bundle-scripts/cube_tree.py`): GNU `time` instead of BSD
  `time -l`, and `CUBE_TREE_NO_CHECK=1`, which skips the end-of-run certification.
- **Queue:** `drive.sh` resumed trees with the home runner's arguments (cap 30, k0 10, split 2, max-depth 40).
- **Coming home:**
  - `pull.sh` (rsync every 5 min) brought everything to `$RAMSEY_SCRATCH/vast-trial-20261211/`.
  - `merge_tree.sh` merged a finished tree (`--partial` for a stopped one): `nodes.json`, `out/`, `hint/`, certs and
    the log, plus a `V` or `B` line in `ytrees.tsv`.
  - `finish_tree.sh` = wait for a post-end pull, merge, check every leaf's hint and cert, then run the 5% sample check.
- **Trust:** only home checks count. The ledger counts a family only after the full `cube_tree.py check`.

## Boxes

| box | CPU | $/h (bid) | time | per-lane CPU vs M4 | outcome |
|---|---|---|---|---|---|
| 65213918 | Threadripper PRO 9995WX, 96C | 0.32 | 25 min | 0.96x | closed a43; outbid (RTX 3090 host) |
| 65218033 | 2x EPYC 7B12, 128C | 0.27 | 42 min | **6.15x** | progress only; stopped by us |
| 65223714 | Threadripper PRO 9985WX | 0.64 | ~1 min | — | outbid at once (RTX 5090 host) |
| 65224239 | Ryzen 9 9900X, 12C (GTX 1650 host) | 0.095 | 5.1 h | 1.17x | closed 6 trees |

## Trees closed (all 5% sample-certified at home, seed 20261211)
- y336_168-112_f2_a43
- y248_248-31_f3_a61
- y1680_140-80-60_f2_a139
- y210_210-35-35_f2_a41
- y224_224-56_f2_a209
- y660_220-60_f2_a131
- y224_224-28-28_f2_a209

Advanced and merged home as partial: y360_180-60-40_f2_a199, y210_210-70_f2_a169, y336_168-112_f2_a281.

## Lessons
- **Per-lane speed decides value, and Cinebench does not predict it.** Benchmark the reference tree
  (`ytree10-y105_105-105-35-35_f2_a16`, compared by `compare_val.py`) on a few lanes before committing. Since the
  trial: `probe.sh` (below).
  - Single-socket Zen 4/5 is about 1x the M4.
  - A loaded dual-socket Zen 2 box was 6x slower, and its wall-capped cubes over-split.
- **Correctness:** reference verdicts were identical on every box.
  - 1,022/1,024 clause counts match the M4; the two Zen 5 boxes match each other exactly.
- **Bandwidth is billed** (box 4: $0.0156/GB up). Upload was 17% of that box's bill (7.6 GB billed, after rsync -z,
  of 26 GB of certificates) and disk 12%.
- **Home finding: the M4's 30 s cap is wall time.**
  - Oversubscribed M4 lanes give a timed-out cube only about 12 s of CPU (median); a Vast lane gives 30 s.
  - That is why these trees ballooned into budget deferrals.
  - Proposed: a CPU-time cap in perm_sat_up.
- **Ops:**
  - Container `--ssh` mode forces tmux: create `/root/.no_auto_tmux` at boot.
  - Some hosts lack SFTP: upload with `ssh … 'cat > f' < f`.
  - Use the `ssh_host`/`ssh_port` proxy when the direct port is firewalled.
  - Pull every 5 min.

`vssh`/`vscp`/`pull.sh` read the host and port from the session scratchpad's `hostport` file; update the paths to
reuse them.

## Built after the trial (12-11 afternoon)
- **`bundle-scripts/sat_probe.py` + `probe.sh`:** measures a box in about 3 minutes.
  - Every lane runs the 16 reference cubes in `probe-ref/` (M4 CPU 0.5-15 s each, from the closed tree
    `ytree10-y105_105-105-35-35_f2_a16`). Each solve's kernel CPU time is compared with the M4's.
  - Output: M4 lanes per box lane (`per_thread`), the box in M4 lanes (`m4eq`), $ per M4-lane-hour, `same_clauses`,
    and `bad`, which must be 0.
  - Rows go to `sat-factors.tsv`, which `vast-manager.py --sat` reads.
  - Tests on the M4: the self-test gives per_thread 1.01. An older solver build gave same_clauses 0.0 and bad 2. A fake
    solver's 234 timeouts and zeros out of 342 runs were counted exactly.
- **`bundle-scripts/hide_split_certs.py`:** `pull.sh` runs it on the box before each rsync.
  - It moves finished split cubes' certificates to `certs-split/`, which is not pulled; nothing is deleted. The home
    check reads only leaf certificates.
  - A split cube's cert stays while any child is pending or running (`--preload`).
  - Tested on a copy of y224_224-56_f2_a209: 140 of 143 moved, the 3 held back kept, no leaf moved.
- **`sat-factors.tsv`:** the three trial boxes (from their validation trees) and the M4 self-test.
- **`vprobe.sh OFFER BID NAME whole|slice` + `bundle-scripts/probe_box.sh`:** rent, build, probe, bring the result
  home, destroy on exit.
  - It first rebuilds the 32 KB bundle from the kit (`make_probe_bundle.sh`: solver source, setup, probe,
    `probe-ref/`), so the box never gets a stale probe.
  - It warns if `main.rs` is not the baseline's source (`probe-ref/ref.json` `source_md5`, checked by mutation).
  - It logs the raw instance states and gives up after 45 s parked.
- **Probe fixes before the first paid use:**
  - lanes from the cgroup v2 or v1 quota and the affinity set;
  - `--pin-smt` onto the idlest complete SMT cores;
  - the `mode`, `host_busy` and `steal` columns;
  - `setup.sh` now makes the `perm_sat_up` symlink.

## Paid probes, 12-11 13:09–13:19Z ($0.043 settled, the owner's "push and probe")
| box | per thread (M4 lanes) | box in M4 lanes | $/h bid | $ per M4-lane-hour | cost |
|---|---|---|---|---|---|
| EPYC 9654, 48-thread slice of a 1x RTX 5090 host, **pinned** | **0.486** | 22.3 | 0.284 | 0.0127 | $0.031 |
| same slice, unpinned (ignored by `--sat`) | 0.806 | 37.1 | 0.284 | 0.0077 | (same box) |
| Xeon E5-2686 v4, whole 72-thread host (1x RTX 2060) | **0.073** | 5.0 | 0.067 | 0.0134 | $0.012 (settled late; $0.007 at first) |

- Every solve closed (`bad` 0), and clause counts matched the M4 on all 16 cubes for both boxes.
- **The pinned/unpinned gap (1.66x) is SMT.** It is why slice rows must be pinned.
- **The E5 spread was wide** (8.6x–19x per cube), and the run predates the steal column, so its slowness is not
  explained yet. Either way it is not worth renting.
- **Ranking after the probes:** a whole-host dual Zen 4 9K84 enters at $0.0053 per M4-lane-hour (rank 3).
- **Best unmeasured bets:** a Xeon Gold 6542Y slice at $0.022/h and a Threadripper PRO 5975WX (Zen 3) at $0.075/h.
  They would lead the ranking at only 0.19 and 0.25 per thread.

## Follow-up probes, 12-11 17:01–17:04Z (the owner: "run those additional probes"): none ran, $0.00
- **Threadripper PRO 5975WX:** the $0.075/h whole-host offer was gone. What remained was on RTX 4090 servers at
  $0.48–5.28/h, so a probe would have cost 5–20x the 1–2 cents quoted. Skipped.
- **Xeon Gold 6542Y (offer 65016295, L4 host, listed min_bid $0.014):**
  - bids of $0.0175 and then $0.05 were accepted, but the instance came up `intended_status=stopped` (parked) from
    the first poll, while the host pre-pulled the image;
  - `vprobe.sh` now logs the raw state fields and gives up after 45 s parked;
  - both attempts cost $0.00.
  - **Retracted at 18:10Z:** this was not a parked bid. Vast shows `cur_state` = `intended_status` = `stopped`
    while an image loads, even on demand (run 2's first try, 18:05Z). Our old rule killed both instances while they
    loaded, so whether $0.014 wins is untested. The rule is fixed in the guard, `vprobe.sh` and the run launcher.

## Run 2, 12-11 from 18:06Z ($1 more, the owner: "a little more is ok if work is in-flight")
- **Box:** Ryzen 9 9900X, Virginia, offer 48942499, on demand at $0.128/h (min bid $0.117), 80 GB disk at
  $0.02/GB-month. Gate: 0.706 per thread, all correct.
- **Work:** the 14 parked trees, 3 at a time × 7 lanes. Tools in the session scratchpad `vast-run2/` (see the skill).
  - No new trees after 01:36Z (~$1.00); all stopped by 02:36Z (~$1.12); self-destruct at 02:51Z.
- **By 20:05Z, 4 closures** (a15, a169, a21, a199), each merged and 5% sample-certified, for ~$0.25.
  - y168_168-56-56_f2_a83 ended OPEN (225 cubes at depth 40) and went to the home reopener.
- **Bugs found and fixed:**
  - "stopped" while loading killed healthy boxes (guard and drivers);
  - `drive.sh` always logged exit 0;
  - `finish_tree.sh` matched pulls by time of day, which breaks across midnight;
  - remote starts could block (now bounded by `timeout 20`);
  - a launcher's destroy trap could fire on a healthy box.

## Dual-socket lane sweep, 12-11 22:40Z ($0.167; the owner: "don't write off dual socket hosts yet, our sample is small")
`vprobe.sh OFFER BID NAME scaling`: 120-s probes at 46, 96, 192 and all lanes, staggered starts, 20-s warm-up.

| lanes | dual 9654 (offer 48544090) per thread | box M4-eq | dual 7B12 (offer 60206123) per thread | box M4-eq |
|---|---|---|---|---|
| 46 | 0.823 | 37.9 | 0.629 | 28.9 |
| 96 | 0.556 | **53.3** | 0.500 | **48.0** |
| 192 | 0.125 | 24.0 | 0.139 | 26.7 |
| all | 0.057 | 21.1 | 0.103 | 25.3 |

- Both peak near 96 lanes and halve at full load, on Zen 4 + DDR5 and on Zen 2 + DDR4 alike. The cause, found
  12-12, is memory population (below).
- Box 2's 0.04 (no warm-up) was a little pessimistic, but the cliff is real.
- Run big hosts at ~96 lanes. (12-12: `--sat` now holds big hosts to a memory knee; see the last section.)

## Run 2 final (12-12 01:16Z)
- **$1.093 for 93 M4-core-hours:** box 1 $0.465 (49.2), box 3 $0.547 (43.8), box 2 $0.081 (failed gate).
- **5 closures**, sample-certified and in full certification: a15, a169, a21, a199 and a31.
- **1 OPEN tree** went to the reopener: y168 a83, now down to 52 open cubes.
- **3 trees advanced:** a281, a55 and a149. **5 never started.**
- **Big-memory test ($0.462):** a dual 9654 with 503 GB scaled to ~110 M4-eq at 192–368 lanes, against 21–24 for
  the same CPU with 126 GB. The cliff is memory population (`bigmem-sweep-20261212-dual9654-503g.txt`).

## Memory-aware ranking and a permanent machine table (12-12, $0.00; ramsey-mw PR #236)
The owner: "can you see the channels before renting? And can we persist the per machine scoring". No: Vast lists `cpu_ram`,
`mobo_name`, `machine_id` and `host_id`, never the memory layout. Same CPU, same board (T1DMGEP): 126 GB collapsed,
503 GB scaled. So RAM is the proxy, `node_check.sh` reads the truth after boot, and measured machines are kept.

- **The rule (four whole big hosts):** a host runs cleanly up to ~24 lanes per populated channel and collapses past
  it. Channels are estimated as RAM / 32 GB, capped at the CPU's. Throughput per channel is not constant (the 9995WX
  did 24 M4-eq per channel, the fed 9654 7), so the rule caps lanes, not throughput.
- **`vast-manager.py --sat`:** Run, GB/thr, Ch and Mem columns. LOW-RAM = the knee is below the core count. Rows of
  whole big hosts run past their knee are left out of the factors; a CPU seen only that way is `starved-only`.
- **`machine-scores.tsv`** (md5 `3653972f1b2b727299c2ae1dea59dc31`): measured curves by Vast `machine_id`, used in place of any estimate.
  Seven machines backfilled; the session record confirmed every trial mapping (trial box 2 was 68507, the starved
  7B12 later swept; trial box 4 was 160209).
- **`record_machine.py`** (md5 `f59991636055458cf887de1343fdf31e`): upserts a machine from a `vprobe.sh` result and `instance.json`. Whole
  rentals only; merges curves; a RAM change of >10% starts afresh; old rows go to `machine-scores-history.tsv`.
- **`node_check.sh HOST PORT [KNOWN_HOSTS]`** (md5 `653cf87dd777238325f7f1e2be13e4ae`): ~2 s over ssh, before setup. Exit 3 = STARVED or
  REMOTE (a node with CPUs and no memory). Tested on fake sysfs trees for the starved 7B12, the fed 9654, a 9900X,
  a CPU-less node and no sysfs.
- **`sat_probe.py`** (md5 `8a8231f2dbbbc88c8a43e55e6258e3fe`): two new columns, `ram_gb` and `node_mb`, from sysfs. Both tables are backfilled
  (`.bak-20261212` copies kept).
- **`vprobe.sh`:** saves `instance.json`, runs `node_check.sh` once SSH answers, and records the machine at the end.
- **Check, machine table off:** starved dual 9654 +7% (LOW-RAM), fed dual 9654 −2%, 9995WX exact, starved 7B12
  LOW-RAM and `starved-only`, 9900X +3% / −18% (a model-level spread). With the table on, all seven are exact.
  Mutations: no knee +106% on the starved 9654; no row filter −59% on the 7B12. Harness:
  `oracle_memaware.py` with the seven listings in `oracle-offers.json` (`conda activate vast-manager`).
- **Aside:** the two probed 9900X boxes differ 20% per thread. The 23 GB one likely has one stick (one channel);
  the 249 GB one two. That suggests the same effect on desktops (n = 2, and the methods differ).

## Dual 9K84 probe, 12-12 03:46–04:01Z ($0.23; the owner: "bid $1 and run 30 min or so on the 9k84 if it looks ok")
Offer 65383267, machine 153851: 2x EPYC 9K84, 251 GB, 1x RTX 3060, Vietnam. Bid $1.00 (min $0.933), `vprobe.sh` with
`NODE_GATE=1`, `scaling:96,192,288,all,192`. The ranker had estimated ~110 M4-eq at a 192-lane knee (8 channels).

- **Looked OK:** the node check, 33 s after boot, showed 2 nodes with 128.6 GB each. Verdict ok, suggest 192 lanes.
- **Result** (bad 0, steal 0, host_busy 0, same_clauses 1.0; build 1 min 18 s):

| lanes | per lane | M4-eq |
|---|---|---|
| 96 | 0.808 | 77.5 |
| 192 | 0.673 | 129.1 |
| 288 | 0.461 | **132.9** |
| 368 (all) | 0.311 | 114.6 |
| 192 (repeat) | 0.667 | 128.2 (0.7% from the first) |

- **The RAM estimate was 2x pessimistic here.** No collapse past 192 lanes; 86% of the best at full load. 251 GB was
  most likely 16 x 16 GB (16 channels, knee 384), not 8 x 32 GB. This is the harmless direction the estimate allows;
  the measurement corrected it and `machine-scores.tsv` now holds the machine (best 132.9 at 288 lanes).
- **Fix (ramsey-mw baca365, on develop):** the factor filter now judges a big host's collapse from its own lane sweep
  (< 70% of the sweep's best), and uses the RAM estimate only for a lone row. The 9K84 now prices at its own factor
  (0.311; estimate 114, measured 129–133). Oracle: 8 machines; mutations M2/M3 break it as they should.
- **Value:** at the $1 bid, $0.0076 per M4-core-hour at 288 lanes ($0.0070 at the min bid; $0.0130 on demand).
  That is level with a 9900X at its bid and behind the starved 7B12 at $0.212 ($0.0048), but it is 133 M4 lanes in
  one box.
- **First live run of the new kit paths:** `instance.json`, `node_check.sh`, and `record_machine.py` (machine 153851
  written by itself). `NODE_GATE` did not trigger.
- md5: sat-factors.tsv d0b18f2777fa6ccf1a0892ebf412770a, machine-scores.tsv b733468988749805ebd4a45d9e1db193, oracle_memaware.py 1ab6c14e48d51bc5b1012b695608cd40, vprobe.sh c1cbbcad0088c82758f537aa6b2c763c.

**12-12 11:39Z: run 2's five closures are all FULLY certified at home** (a15 4,990 leaves, a169 5,335, a21 6,457,
a199 6,808, a31 11,986). With the trial's seven (fully certified 12-12 00:48Z), every Vast closure is certified.
a83 (OPEN after run 2) was closed and certified at home by the `sat` reopen (12-12 09:38Z, 6,235 leaves).
