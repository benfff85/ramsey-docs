# September 26 forced-core departure pilot

> **Finished** · 2026-09-26 · [September 2026: offline SAT around the 25,439 record](README.md) · [Home](../../README.md)
>
> **In short:** Two-hour local pilot forcing one core-edge departure: 9,537 solves, no improved incumbent. Best retained intermediate 25,904 versus verified 25,439; released repairs always undid departures.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

**CLOSED September 26, 09:29 EDT.** The original deadline was honored; all jobs stopped, the numeric launcher is disabled/unloaded (plist retained), and its heartbeat is deleted. No replacement is running. See closeout audit (local file `results/core-pilot-sep26-closeout.json`) and the top of the durable progress handoff. The active-configuration and supervision sections below describe the completed run, not authorization to restart it.

Final result: 9,537 completed solves, no improved incumbent; best retained experimental intermediate 25,904 versus verified baseline 25,439. Four protected repairs improved their parent, but all 2,928 released repairs undid the core departure. There were 1,789 complete control/departure pairs and 2,842 complete protected/released pairs; 289 unmatched/incomplete pair keys were excluded. Thirty interruptions comprise sixteen startup and fourteen deadline stops; zero timeouts or cleanup errors. Pins and result identities/hashes checked consistently. Finite local-window outcomes do not establish global impossibility.

The user authorized the proposed two-hour pilot and full use of the local computer's available CPU. It started September 26 at **07:16:29 EDT**, with the fixed deadline **09:16:29 EDT (1790428589)**. Do not extend that deadline or restart the expired week campaign. This is a new, bounded experiment, not a continuation of the old week budget.

## Active configuration

- Config: `results/core-pilot-sep26-config.json`; state/jobs: `results/core-pilot-sep26/`.
- LaunchAgent: `<launchd-label>.ramsey.core-pilot`; its plist is in the user's `Library/LaunchAgents/`. It retries recoverable stops every ten minutes. Terminal errors require inspection. The controller and solver snapshots are in `results/core-pilot-sep26-v2-artifacts/`, with SHA256 pins in the config.
- Sixteen nice-15 native CPU lanes on the 16-logical-core M4. There is no GPU implementation for this Z3 search. Production m1 and m4-max remain PAUSED on campaign 10.
- Same sampled caps as the previous run: **1 GiB/group, 12 GiB aggregate RSS, 12 GiB free-disk floor**, AC required. New pilot output cap **1 GiB**. Each job has 180 seconds including encoding, solve and native full recount. These are watchdogs, not kernel-enforced instantaneous caps.
- Sizes 32/48/64/48 by lane group. Pool holds at most 16 distinct core-change signatures with distinct protected edges, at most six retained repair steps. The retention ceiling is baseline + 2,048 cliques. No production graph is changed or promoted by the runner.

## Research question and four roles

Each group of four lanes has an ordinary-window control, a forced-departure treatment, a protected repair and a released repair. Control/departure pairs use exactly the same input, window and selected anchor edge; only the hard requirement to flip the anchor differs. Protected/released repair pairs share their saved parent, window and anchor; only protection differs. Pair keys and input hashes are saved in each `launch.json`. Completion order can cause unmatched pairs at the deadline; compare completed pairs explicitly, and report censored cases.

The departure solver minimizes total monochromatic K8 count while requiring one selected edge inside the original 281-vertex core to change. It saves equal/worse outputs as well as improvements. The result measures the **minimum endpoint cost in that constrained window**, not a global escape barrier or the maximum cost along an edge-by-edge path. Compact windows come from existing monochromatic cliques; repair windows overlap the protected edge and add a different local cluster and extension-row edges.

The controller retains eligible intermediates and uses them as repair parents. Protected repairs cannot reverse their anchor; released repairs can, measuring collapse back to the original structure. Exact labeled/core hashes remove repeated states from the retained pool. A changed red-degree multiset, checked against the seed and its complement, is a sufficient certificate of non-isomorphism to those reference graphs. The core and full graph must both pass that sufficient test for retention. Matching degree multisets are conservatively excluded, not declared isomorphic; different pool entries are not claimed pairwise non-isomorphic.

Every completed proposal receives a full native clique recount, checks that immutable/protected edges were respected, and a check that the full-count delta agrees with the exact window objective. These checks share the native kernel. **25,439 on graph 3334326 remains the independently verified record.** Any lower proposal stops the portfolio for the independent primitive notebook oracle before promotion. Equal/worse pool members are experimental intermediates and do not update the verified baseline. Zero on 282 vertices is required for the target R(8,8) bound. Completed windows certify only their explicit local subspaces; timeouts, memory stops and finite failures establish no global impossibility result.

## Validation and initial observations

- All 20 focused Rust tests passed. New tests compare forced-window optima with independent exhaustive triangle enumeration, check preservation of a protected edge outside the window, and reject malformed constraints/duplicate free edges.
- 65 combined Python policy/controller/guardian tests passed, then the expanded 11-case policy suite passed (including two new pairing tests). The 16 external-solver status regressions also passed. Total current unique Python checks: 83. Existing unrelated full-Cargo-suite compilation problems were not changed.
- Initial production-size smoke: eight completed jobs, no timeout/interruption/error. Forced departures scored 26,108–26,192; a released repair returned to 25,439. The **new 26,108 graph** was independently checked using the unchanged notebook function cell: **13,007 red + 13,101 blue**, matching the native count. Evidence: `results/core-pilot-sep26-v2-artifacts/primitive-smoke-verification.json`. This was not a recount of the unchanged seed and is not an improved record.
- Final paired, sixteen-lane smoke: 20 completed jobs, ten matching input/window pairs, no error or timeout. Nine departures had best 26,031; the protected repair retained a core change while its paired released repair returned to 25,439. Smoke roots and their pinned versions are preserved separately.
- The first LaunchAgent execution stopped safely on a three-second process-RSS snapshot timeout, recording sixteen interrupted attempts and no cleanup errors. The initial plist's `ProcessType=Background` was removed; after reloading the same config and checkpoint, the run progressed normally with sixteen active slots. No deadline, resource guard, state identity or result was reset. `last_resource_check_error` remains as historical evidence; a fresh RUNNING timestamp distinguishes recovery from a current failure. Scheduling causation was not isolated in a separate controlled test.
- After recovery, 26 full jobs had completed, nine intermediates were retained and there was no candidate. A live host sample showed approximately 95% aggregate CPU busy. This is a utilization observation, not a measured search-quality gain. Host disk remained about 21 GiB free, AC attached and middleware/MySQL/Redis UP.

## Supervision and finish

The separate heartbeat `supervise-ramsey-core-departure-pilot` checks every thirty minutes and stays quiet while healthy. Prefer Terra for check-ins when configurable. Read state, real processes, pins, `assessment.json`, matched `launch.json` pairs and guardian results. Check saved `output/result.json` files even when a job was interrupted after producing output: a partial job is not a completed optimum, but an apparent lower count still needs candidate review.

For an independent recount, run the pinned `results/core-pilot-sep26-v2-artifacts/primitive_notebook_recount.py <proposal.edges> --expected <count>` inside a bounded owned process. Its functions are the unchanged notebook cell beginning `def bitstring_to_adjacency`; other notebook cells are never executed. Preserve the graph hash, both color counts and verification result. Do not repeat verification of an unchanged graph.

At **09:16:29 EDT**, confirm numeric jobs have stopped; audit count distributions, matched departure costs, protected-vs-released repair outcomes, retained novelty/depth and candidates. Keep timeouts separate. Save a concise closeout, disable/unload the numeric launcher preserving its plist, and delete the completed heartbeat. Do not launch a replacement or resume production automatically. The user is investigating disk usage; do not prune data or relax the disk safeguard.
