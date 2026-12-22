# M4 lane sweep: 14, 18 and 22 lanes deliver the same work (2026-12-20)

> **Reference** · 2026-12-20 · [The solver and the machines](README.md) · [Home](../../README.md)
>
> **In short:** ABCCBA sweep on identical cubes: 14, 18 and 22 solver lanes deliver 21.8, 22.2 and 21.8 M4 lanes of work, flat within about 4%, so the M4 stays at 18.

**Question.** How many concurrent SAT lanes should the M4 run? On 12-20 the runners went from 14 to 18 lanes without
a measurement, and the reopener can add 4 more (22). Idea 6 of the Sonnet-swarm brainstorm
(`ramsey/sonnet-swarm-brainstorm.md`), approved by the owner with Codex's refinement: identical work, alternating order,
judged by completed work per wall hour across the machine.

**Answer: within noise, all three are the same.** The M4 is saturated by 14 lanes. 18 was 2% ahead on average and 22
was 2% behind, but both differences are smaller than the drift between the two 14-lane arms (8%). **Production stays
at 18**; the reopener's extra 4 lanes cost at most about 2%.

| arm | lanes | start (UTC) | solves | bad | delivered (ref. M4 lanes) | median CPU ratio | solver cores | background CPU % |
|---|---|---|---|---|---|---|---|---|
| 0 | 14 | 05:13:59 | 2,091 | 0 | 22.73 | 0.613 | 13.92 | 92 |
| 1 | 18 | 05:20:03 | 2,089 | 0 | 22.72 | 0.641 | 14.64 | 130 |
| 2 | 22 | 05:26:07 | 2,005 | 0 | 21.80 | 0.645 | 14.07 | 172 |
| 3 | 22 | 05:32:11 | 2,000 | 0 | 21.74 | 0.645 | 14.04 | 164 |
| 4 | 18 | 05:38:15 | 1,996 | 0 | 21.71 | 0.643 | 14.01 | 173 |
| 5 | 14 | 05:44:19 | 1,920 | 0 | 20.87 | 0.638 | 13.35 | 227 |

Means: 14 lanes 21.80, **18 lanes 22.21**, 22 lanes 21.77.

## Method
- `lanesweep.py BIN REFDIR OUTDIR 14,18,22,22,18,14 --secs 300 --warmup 60`, with solver `perm_sat_up-20261218S`.
- Work: the 16 reference cubes of `../vast-trial-20261211/probe-ref` (closed tree y105_105-105-35-35_f2_a16, M4 CPU
  0.5–15 s each), round-robin from a counter reset in every arm, so each arm solves the same sequence.
- **Delivered** = the summed reference CPU of solves that end inside the 300-s window, divided by 300 s. Counting
  completions in a steady state is unbiased.
- Production tree runners were paused for the sweep (`cube-tree/a3/PAUSE-PRODUCTION`, trees stopped with SIGTERM,
  state saved). The idle Docker fleet, the GB10 controller and one GB10 home sample check (2 jobs) kept running.
- **Validity:** 14,547 solves, 0 bad, and every cube gave the same clause count in every arm (identical work).

## Caveats
- **Background drift.** Background CPU rose from 92% to 227% during the sweep. The GB10 home check grew, and the
  driver's own threads scale with lanes. The second 14-lane arm, with the most background, was the lowest. ABCCBA
  cancels linear drift, not a step, so read the result as "flat within about 4%", not as a ranking.
- The reference cubes are shorter (0.5–15 s) than production cubes (up to 30 CPU-s plus a retry). Longer solves
  hold more memory, which could shift the knee. Nothing here suggests it is past 22.
- Since the CPU-time cap (`--split-at-cpu 30`), oversubscription no longer makes cubes split early, so the E1 trial's
  reason to prefer fewer lanes (wall-clock caps) no longer applies. Only hardware throughput matters, and that is flat.

Files: `run1/arms.tsv` (one row per arm), `run1/solves.jsonl` (every solve), `run1.out`.
