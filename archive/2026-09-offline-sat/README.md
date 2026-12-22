# September 2026: offline SAT around the 25,439 record

> **Finished** · 2026-09-09 to 2026-10-03 · [Home](../../README.md)
>
> **In short:** Four weeks of exact and heuristic repair searches around the best colouring of the time. About 180,000 solves, no improvement.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

**The question.** The fleet had reached 25,439 one-colour K8 (graph 3334326). Could solvers rebuild part of that colouring
and get lower, or escape from its Paley(281) core?

**The answer: no.** About 180,000 solves over four weeks found nothing below 25,439. OpenAI's Codex ran this programme.

| Dates | What was tried | Result |
|---|---|---|
| September 9–13 | **Boundary repair:** rebuild one or a few vertices completely with a SAT solver. Three back ends, with and without sharing clauses. Twelve lanes for 72 hours | 792 solver-hours in the long phase, and one new colouring, far worse (76,492) |
| September 11 | Two rows at once, guided by the count | No improvement on three vertex pairs |
| September 13 | Windows inside one row, and windows mixing row and core | 15 of 16 solved, no improvement. A bug that could report a failed solve as “no improvement” was found and fixed first |
| September 19–26 | The same windows (48 to 96 lines) for a week, on 4 and then 12 lanes | Several thousand windows, no candidate |
| September 26–27 | **Forced departure:** require a change inside the Paley core, then repair | 31,918 solves. Best 25,904. When repairs were free to, all 2,928 undid the change |
| September 27 – October 3 | Require one or two changed core lines to stay | About 138,000 solves. Best 26,434 |

**What it taught.** The Paley core pulls every nearby search back to itself. In October we found out why that is hopeless: no
K8-free colouring on 282 vertices contains Paley(281) minus a vertex ([how we know](../../experiments/paley-281/README.md)).

**Do not relaunch** small-window or boundary variants around a Paley-based colouring.

## Pages

| Page | Dates | In short |
|---|---|---|
| [The baseline recounted: 25,439](2026-09-09-baseline-replay.md) | 2026‑09‑09 | Verifies campaign 10's retained record as 25,439 monochromatic K8s (graph 3334326) by independent recount. Fresh CaDiCaL and Z3 replays returned SAT, but neither improved it; no new bound found. |
| [Boundary repair: first pilot](2026-09-09-boundary-repair-pilot.md) | 2026‑09‑09 | First 840-edge boundary-repair pilot on 282 vertices with Z3: both 120-second seeds ended UNKNOWN against a 25,604 reference, since corrected to 25,439. Small anchors validated the tool; no new bound. |
| [The 72-hour campaign: design](2026-09-09-campaign-design.md) | 2026‑09‑09 | Design for a 72-hour, resource-guarded local campaign of resumable boundary-repair lanes, comparing clause sharing against controls from the 25,439 baseline. Production fleets stayed paused. |
| [Sharing clauses between rebuilt vertices](2026-09-09-clause-sharing.md) | 2026‑09‑09 | Prototype transports sampled clique clauses across interchangeable boundary vertices; exhaustive small-graph tests and a 282-vertex audit passed. Frozen replays gave 47,627 and 87,528 mono-K8 proposals, neither better. |
| [Boundary repair: three solver back ends](2026-09-09-solver-backends.md) | 2026‑09‑09 | Seven 120-second boundary-repair trials compared incremental Z3, fresh Z3 and fresh CaDiCaL, all UNKNOWN. None improved the 25,439 incumbent; changing the backend alone did not help. |
| [The 72-hour campaign: ledger to September 11](2026-09-11-campaign-ledger.md) | 2026‑09‑09<br>to 2026‑09‑11 | Ledger of the 12-lane boundary campaign through Sept 11: two six-hour epochs, no new proposals, no improvement over 25,439; sharing showed no benefit. |
| [The 72-hour campaign: check after five hours](2026-09-10-five-hour-check.md) | 2026‑09‑10 | Five-hour health check of twelve boundary SAT lanes: no improvement on 25,439; late clause growth came from re-harvesting, not new models. Led to six-hour epochs. |
| [The 72-hour campaign: closeout](2026-09-13-campaign-closeout.md) | 2026‑09‑10<br>to 2026‑09‑13 | Closeout of the 72-hour boundary campaign ending 2026-09-13: eleven six-hour epochs, no improvement, retained graph still 25,439 monochromatic K8s. Proposed MaxSAT fix and pilot await approval. |
| [Handoff log, September 10–30](2026-09-30-handoff-log.md) | 2026‑09‑10<br>to 2026‑09‑30 | Running handoff log, Sept 10-30, for the boundary campaign and its local successor searches. Audits kept the best at 25,439 with no candidate below it; latest entry is a 16-lane core-distance run. |
| [Two rows at once, with an objective](2026-09-11-joint-rows.md) | 2026‑09‑11 | Objective-driven joint-row heuristic on three vertex pairs of graph 3334326: no improvement over 25,439 at 30 s per case. Incomplete heuristic, not an exhaustive MaxSAT or lock proof. |
| [The 72-hour campaign: eleven six-hour epochs](2026-09-11-six-hour-epochs.md) | 2026‑09‑11<br>to 2026‑09‑13 | Eleven six-hour SAT epochs (792 solver-hours) on twelve lanes until the Sept 13 deadline: one worse proposal (76,492 cliques), zero improvements, best still 25,439; campaign closed. |
| [Mixed core-and-row windows](2026-09-13-mixed-windows.md) | 2026‑09‑13 | Eight mixed core-and-row SAT windows around graph 3334326 (25,439) all completed with zero improvement in 28 seconds. Negative for those windows only; not an impossibility result. |
| [Row windows, and a solver-status bug](2026-09-13-row-windows.md) | 2026‑09‑13 | Eight row-only SAT windows on graph 3334326: seven completed with no improvement, one timed out inconclusive with a cleanup warning. Also fixed a Z3 status check that could treat partial output as locked. |
| [The week-long window search: plan](2026-09-19-week-long-windows.md) (superseded) | 2026‑09‑19<br>to 2026‑09‑26 | Seven-day plan for four M4 Z3 lanes searching 48-96-edge core-and-row windows around graph 3334326 (25,439). Superseded by the twelve-lane continuation on Sept 23. |
| [The week-long window search: recovery](2026-09-20-week-long-recovery.md) (superseded) | 2026‑09‑19<br>to 2026‑09‑20 | Restarted the four-lane offline M4 window search at job 239 after a controller timeout stopped it. Audit: 119 completed delta-zero windows, no candidate; baseline stays 25,439 K8s. |
| [The week-long window search: twelve lanes](2026-09-23-twelve-lanes.md) | 2026‑09‑23<br>to 2026‑09‑26 | Raised the offline search from four to twelve Z3 lanes, continuing from job 4017. Ended at the September 26 deadline with no candidate; verified baseline remains 25,439 K8s. |
| [Forcing a step away from the Paley core](2026-09-26-core-departure.md) | 2026‑09‑26 | Two-hour local pilot forcing one core-edge departure: 9,537 solves, no improved incumbent. Best retained intermediate 25,904 versus verified 25,439; released repairs always undid departures. |
| [Targeted against random repair windows](2026-09-26-targeted-repair.md) | 2026‑09‑26 | Four-hour, sixteen-lane test of targeted versus control window repairs: 11,811 solves, 27 improvement events across ten distinct graphs; best intermediate 25,904, no candidate. |
| [Targeted repair with wider windows](2026-09-27-wider-windows.md) | 2026‑09‑26<br>to 2026‑09‑27 | Larger targeted repair windows (64-96 edges), closed September 27: 10,570 solves, 65 parent improvements giving nine distinct outputs; best retained 25,904, baseline 25,439 unchanged. |
| [Staying one or two edges from the core](2026-09-27-core-distance.md) | 2026‑09‑27<br>to 2026‑10‑03 | Matched min1 versus min2 core-distance search, closed 2026-10-03 with a null result. At the 24-hour review: 17 distinct improved multi-core outputs, best 26,434 versus verified 25,439. |
