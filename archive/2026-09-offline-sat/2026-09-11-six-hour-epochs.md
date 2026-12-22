# Six-hour boundary assessment

> **Finished** · 2026-09-11 to 2026-09-13 · [September 2026: offline SAT around the 25,439 record](README.md) · [Home](../../README.md)
>
> **In short:** Eleven six-hour SAT epochs (792 solver-hours) on twelve lanes until the Sept 13 deadline: one worse proposal (76,492 cliques), zero improvements, best still 25,439; campaign closed.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

The first six-hour epoch (000011) completed in all twelve existing lanes. Every solver returned exit 0 / UNKNOWN in approximately 21,600 seconds; every guardian/controller record reports clean cleanup. All twelve lanes automatically resumed into epoch-000012. No improved candidate was found: best remains the independently verified 25,439.

| Treatment | Lanes | New SAT proposals during epoch 000011 | Improved graphs | Outcome |
|---|---:|---:|---:|---|
| Sampled clauses only | 6 | 0 | 0 | All UNKNOWN |
| Boundary clause sharing | 6 | 0 | 0 | All UNKNOWN |

The cumulative model counters match their values at the start of the epoch. All clause additions came from the initial re-harvest of the saved best, before the long solve. Nearly the entire six-hour budget in each lane was spent solving. This is 72 solver-hours of allocated wall budget across twelve concurrent lanes, **not a measurement of 72 CPU-hours**. It shows no benefit from this longer-budget intervention on these checkpoint instances. It neither proves the fixed-core problems impossible nor rules out different solvers or budgets. There is still no established clause-sharing benefit.

The main campaign remains healthy: around 4.5 GiB research RSS, 762 MiB output, 54 GiB free disk and 50% memory-pressure free percentage at the first post-epoch check. AC is attached; middleware/MySQL/Redis are UP; both production fleets remain PAUSED on campaign 10. The original deadline and all main-campaign settings are unchanged.

## Bounded larger-boundary spike

Following the user's authorization to pursue local research leads, test the existing pinned CLI with B={0,1,2,281} and B={0,1,2,3,4,281}. These contain the earlier {0,1,281} boundary, relax additional fixed-core edges and have 1,118 and 1,671 free-edge variables respectively. Clause sharing is OFF: the current sharing implementation is restricted to three boundary vertices. The standalone CLI already supports these larger off-mode boundaries; no source changes or builds are needed.

Each run starts from the same immutable graph 3334326, seed 42, harvest 1,000 and a 300-second requested budget, with a 330-second outer limit, 2 GiB group RSS cap, 4 GiB combined probe RSS cap, AC guard, 20 GiB free-disk floor and 512 MiB probe-output cap. Two temporary low-priority solver groups use the existing tested guardians and parent lifelines. The main twelve-lane experiment is left untouched. This is an exploratory feasibility spike, not a same-seed controlled throughput comparison or proof of efficacy.

Config: `results/boundary-wider-spike-sep11-config.json`. Artifacts: `results/boundary-wider-spike-sep11/{boundary4,boundary6}/` (immutable launch, guardian result and controller records, log and trial outputs). The orchestration is throwaway; no new persistent service or modified scheduler is being introduced. At this entry the two bounded probes have started; their result is not yet known. Any improved graph must receive the independent primitive-notebook recount before promotion.

### Independent raw-graph clause check during the spike

A separate throwaway JavaScript audit reconstructed variable numbering directly from the input's upper-triangular bits and boundary membership, not from Rust's exported mapping. Every literal had to imply the same forbidden color, every decoded clique had exactly eight vertices, every free edge had to appear exactly once with the correct sign, and every fixed edge had to have that forbidden color. DIMACS variable and clause totals were also checked.

The B4 checkpoint snapshot passed all 72,000 clauses (36,359 color-0 / 35,641 color-1; 66,451 one-boundary, 5,427 two-boundary and 122 three-boundary cliques). Snapshot SHA256: `570209c79acdc8899bc09ea1a78bd2313f1cf28db22e7157593bbf843e3525e4`.

The B6 checkpoint snapshot passed all 105,000 clauses (53,063 color-0 / 51,937 color-1; 91,763 one-boundary, 12,684 two-boundary, 546 three-boundary, six four-boundary and one five-boundary cliques). Snapshot SHA256: `f5bb4d9b3a5483a23ddbe5497a9e0cf26809e23fed724cc2ee0567a45281e872`.

These were live atomic snapshots and later checkpoints may contain additional clauses. The audit validates their encoding, not search efficacy or full clique-count agreement for every intermediate proposal. No improvement or witness was found at this point.

### Completed spike results

Both probes completed normally and their guardians exited cleanly:

| Boundary | SAT proposals | Final clauses | Elapsed seconds | Best | Status |
|---|---:|---:|---:|---:|---|
| Four vertices | 73 | 74,000 | 300.017 | 25,439 | UNKNOWN |
| Six vertices | 107 | 108,000 | 300.025 | 25,439 | UNKNOWN |

Both `best.edges` files are byte-for-byte identical to the independently notebook-verified seed, so no new graph requires promotion or a repeat baseline recount. A second independent raw-bit audit checked **every final clause** after the probes stopped, including all clauses added after the earlier snapshots. Both passed. Final `learned.cnf` hashes:

- B4: `94f7c9ce5c33757f57ba87c06c2ed7db0486bee2a0cb4071cf69a5b60287290f`.
- B6: `08889bd5c93f77836ffbcf38124d1f14ef639a97aab05ba708db4e282f98ece3`.

The probe artifacts total about 14 MiB. No probe solvers remained afterward; the original twelve-lane campaign remained RUNNING without errors. Wider reconstruction generated proposals in these samples but did not establish a quality benefit. This does not justify claiming a new basin or expanding the long-running portfolio solely on model count.

The follow-up objective-driven comparison on the **current** incumbent is now complete; see [`2026-09-11-joint-objective-spike.md`](2026-09-11-joint-rows.md). The existing joint-row heuristic explicitly seeks fewer violations instead of requiring every harvested constraint to become simultaneously satisfied. Its tiny brute-force anchor passed, but none of three selected pairs improved graph 3334326 within 30 seconds per mutual-edge-color case. This is not an exhaustive MaxSAT result, and earlier null experiments on other graphs are not exhaustive results on this one either. The main portfolio remains running unchanged. Inspect the second six-hour epoch before changing it; do not merely increase the SAT timeout again or call this fixed-core region impossible.

## Second six-hour epoch — September 11, 06:16 EDT assessment

Epoch-000012 completed in all twelve lanes: every summary is UNKNOWN with best 25,439, and all twelve guardian records report exit 0 / SOLVER_EXIT with no cleanup errors. Solver-reported runtimes are 21,600.028–21,600.116 seconds; guardian lifetimes, including process launch/cleanup, are 21,601.174–21,601.975 seconds. Comparing every lane's epoch-000011 and epoch-000012 summaries gives:

| Treatment | Lanes | New SAT proposals | Additional retained constraints | Improved graphs |
|---|---:|---:|---:|---:|
| Sampled clauses only | 6 | 0 | 3,724 | 0 |
| Boundary clause sharing | 6 | 0 | 10,781 | 0 |

The unchanged cumulative model counts, in boundary order row2 / pair01 / blue-hot / mixed-hot / red-hot / pair742, are control 50/63/61/63/62/62 and sharing 28/27/28/27/27/27. Constraint growth again comes from re-harvesting the saved baseline on resume, not from new SAT proposals. Neither arm has produced a new proposal in either completed six-hour epoch. Across the two epochs, this is 144 solver-hours of allocated wall budget over twelve concurrent lanes, not measured CPU-hours.

All twelve epoch-000012 `best.edges` files have SHA256 `6b81f8b0023e9ca876eac675abd258ba7e3344032892068e7316de9caf488cad`, exactly matching the primitive-notebook-verified input. There is no new graph to recount or promote. This establishes no lower-bound improvement, no clause-sharing efficacy benefit and no impossibility proof. In particular, a timeout does not certify that the sampled constraints or the full fixed-core problem are unsatisfiable.

The existing controller automatically started epoch-000013 in all twelve lanes; all twelve current atomic checkpoints exist with the same best counts and model rounds. The LaunchAgent is running under the same controller, twelve CaDiCaL children are active near one CPU each, and no auxiliary probe job remains. Numeric-process RSS is about 4.05 GiB, campaign output 832 MiB, free disk 53 GiB, memory-pressure free percentage 51%, and AC is attached. Middleware/MySQL/Redis are UP; both ordinary fleets remain PAUSED on campaign 10.

Decision: preserve the already-running, checkpointed portfolio within its original 72-hour envelope ending September 13 around 12:02 EDT. Do not extend its deadline, enlarge the clause-sharing allocation, restart healthy in-flight solves, or launch duplicates on the basis of these null results. This preserves the bounded seed-portfolio experiment; it is not a claim that more time is likely to help. No new trial or source/configuration change was made during this follow-up. Subsequent heartbeats should report new proposals, candidates or safety changes, and treat an unchanged in-flight epoch as an expected observation rather than a fresh discovery.

## Third six-hour epoch — September 11, 12:19 EDT assessment

All twelve epoch-000013 summaries are UNKNOWN, best 25,439, with unchanged cumulative model counts relative to epoch-000012. Controls added 3,567 constraints and sharing lanes added 10,161 through the initial saved-best re-harvest; neither arm produced a new SAT proposal or improved graph. Solver-reported runtimes range from 21,600.030 to 21,600.164 seconds. All twelve guardians report exit 0 / SOLVER_EXIT with no cleanup errors (lifetimes 21,601.443–21,601.942 seconds).

Every retained epoch-000013 best file matches the independently verified seed SHA256 `6b81f8b0023e9ca876eac675abd258ba7e3344032892068e7316de9caf488cad`. No new graph needs an independent recount. Across the three completed long epochs, all twelve lanes still have zero new proposals: 216 solver-hours of allocated wall budget in total, not measured CPU-hours. No clause-sharing benefit, new bound, or impossibility result is established.

The existing controller automatically resumed every lane into epoch-000014 from its own epoch-000013 checkpoint. All twelve current checkpoint best counts and model rounds remain unchanged. Fresh state and twelve active CaDiCaL children show continued operation; numeric-process RSS is about 4.10 GiB, output 904 MiB, free disk 53 GiB and memory-pressure free percentage 50%. AC attached, middleware/MySQL/Redis UP, and both production fleets PAUSED on campaign 10. No auxiliary jobs, configuration changes, new trials, cloud rentals or reset-credit use. Keep the original September 13 deadline and safety envelope unchanged.

## Fourth six-hour epoch — September 11, 18:23 EDT assessment

All twelve epoch-000014 summaries are UNKNOWN with best 25,439 and no additional model rounds relative to epoch-000013. Controls added 3,365 constraints and sharing lanes added 9,568 from re-harvesting the saved best, not new proposals. Solver-reported runtimes span 21,600.046–21,600.099 seconds. All twelve guardians exited 0 / SOLVER_EXIT without cleanup errors; guardian lifetimes span 21,601.427–21,602.436 seconds.

All twelve retained graphs passed a direct byte-for-byte comparison with the primitive-notebook-verified input. All thirteen files (input plus retained graphs) also have SHA256 `6b81f8b0023e9ca876eac675abd258ba7e3344032892068e7316de9caf488cad`. No new graph requires recount or promotion. Across four completed long epochs, neither arm has produced a new model or improved graph: 288 solver-hours of allocated wall budget, not measured CPU-hours. No demonstrated sharing benefit, new bound or impossibility proof.

All twelve epoch-000015 launch records resume each lane's own epoch-000014 checkpoint and retain six-hour/72-hour budgets. Twelve current checkpoints, fresh state and twelve CaDiCaL children in their expected owned groups confirm ongoing operation. Current best/model counts remain unchanged. Numeric-process RSS is about 3.74 GiB, output 976 MiB, free disk 52 GiB, memory-pressure free percentage 50%, AC attached. Middleware/MySQL/Redis are UP and both production fleets remain PAUSED on campaign 10. Left the jobs, configuration, safety guards and original September 13 deadline unchanged; no extra trials, cloud rentals or reset credits.

## Fifth six-hour epoch — September 12, 02:24 EDT assessment

All twelve epoch-000015 summaries are UNKNOWN with best 25,439 and unchanged model counts relative to epoch-000014. Controls added 3,297 constraints and sharing lanes added 9,107 through saved-best re-harvesting, not new proposals. Solver-reported runtimes span 21,600.039–21,600.091 seconds. All twelve guardians report exit 0 / SOLVER_EXIT without cleanup errors; guardian lifetimes span 21,600.974–21,601.515 seconds.

All twelve retained graphs passed a direct byte-for-byte comparison with the primitive-notebook-verified seed. The input and all twelve retained files share SHA256 `6b81f8b0023e9ca876eac675abd258ba7e3344032892068e7316de9caf488cad`. There is no new candidate to recount or promote. Across five completed long epochs, neither arm has produced a new proposal or improved graph: 360 solver-hours of allocated wall budget, not measured CPU-hours. This establishes neither a sharing benefit nor an impossibility result.

Every epoch-000016 launch record resumes its own lane's epoch-000015 checkpoint with unchanged six-hour and 72-hour budgets. All twelve current checkpoints have the same best/model counters, and all twelve CaDiCaL children are active in the expected owned groups, approximately three hours seventeen minutes into the sixth long round. Fresh campaign state is RUNNING without errors; the existing LaunchAgent remains running. Numeric-process RSS is about 4.45 GiB, campaign output approximately 1.0 GiB, free disk 52 GiB, memory-pressure free percentage 49%, and AC is attached. Middleware/MySQL/Redis are UP; both production fleets remain PAUSED on campaign 10. No auxiliary trial is running.

No experiment, configuration, fleet mapping or deadline was changed. Preserve the healthy in-flight solves and original September 13 around-noon endpoint. The sixth round is not yet a completed negative result. No successor strategy has been chosen or launched; if the bounded portfolio remains flat, its final assessment should guide a different short pilot rather than an automatic extension.

## Sixth six-hour epoch — September 12, 06:28 EDT assessment

All twelve epoch-000016 summaries are UNKNOWN with best 25,439 and unchanged model counts relative to epoch-000015. Controls added 3,166 constraints and sharing lanes added 8,615 through saved-best re-harvesting, not new proposals. Solver-reported runtimes span 21,600.037–21,600.097 seconds. All twelve guardians report exit 0 / SOLVER_EXIT without cleanup errors; guardian lifetimes span 21,600.980–21,601.499 seconds.

All twelve retained graphs passed direct byte-for-byte comparisons with the primitive-notebook-verified seed. The input and all twelve retained files share SHA256 `6b81f8b0023e9ca876eac675abd258ba7e3344032892068e7316de9caf488cad`. No new graph requires independent recount or promotion. Across six completed long epochs, neither arm has produced a new proposal or improved graph: 432 solver-hours of allocated wall budget, not measured CPU-hours. No sharing benefit, new bound or impossibility proof is established.

All twelve epoch-000017 launch records resume their own lane's epoch-000016 checkpoint and preserve the six-hour/72-hour budgets. Current checkpoint best/model counters remain unchanged. The existing LaunchAgent and twelve solvers in their expected owned groups are running, approximately one hour twenty-one minutes into the seventh long round. State remains fresh and error-free. Numeric-process RSS is about 3.91 GiB, output approximately 1.1 GiB, free disk 51 GiB, memory-pressure free percentage 48%, and AC is attached. Middleware/MySQL/Redis are UP; both production fleets remain PAUSED on campaign 10.

A lower initial CPU snapshot was checked before considering intervention: `ps` initially reported 67.2–68.4% per solver, then 99.7–100.0% on recheck; the later five-second `top` interval showed 94.4–94.5% per solver with advancing CPU times. No thermal/performance warning was recorded, and no swap-in/out activity occurred in the short sampled intervals. The dip's cause was not established; it recovered without changes and is not evidence of stopped trials. No solver restart, power-setting change or unrelated-process termination was performed.

Kept the healthy checkpointed jobs and original September 13 around-noon deadline unchanged. No auxiliary trials, source/configuration changes, cloud rentals or reset credits. The seventh long round is still in flight; assess it after completion rather than counting this check as an additional negative batch.

## Seventh six-hour epoch — September 12, 12:30 EDT assessment

All twelve epoch-000017 summaries are UNKNOWN with best 25,439 and unchanged model counts relative to epoch-000016. Controls added 2,955 constraints and sharing lanes added 8,290 through saved-best re-harvesting, not new proposals. Solver-reported runtimes span 21,600.056–21,600.093 seconds. All twelve guardians report exit 0 / SOLVER_EXIT without cleanup errors; guardian lifetimes span 21,601.203–21,601.588 seconds.

All twelve retained graphs passed direct byte-for-byte comparisons with the primitive-notebook-verified seed; the thirteen SHA256 hashes including the input all equal `6b81f8b0023e9ca876eac675abd258ba7e3344032892068e7316de9caf488cad`. No new candidate needs recount or promotion. Across seven completed long epochs, neither arm has produced a new proposal or improved graph: 504 solver-hours of allocated wall budget, not measured CPU-hours. There is no established clause-sharing benefit, new bound or impossibility proof.

Every epoch-000018 launch record resumes its own lane's epoch-000017 checkpoint with unchanged six-hour/72-hour budgets. The existing controller and twelve solvers in the expected owned groups are active, about one hour twenty-three minutes into the eighth long round; state is fresh and error-free. All current checkpoint best/model counters remain unchanged. A five-second CPU sample shows 94.8–95.0% per solver with advancing CPU times and no swap activity. Numeric-process RSS is about 4.07 GiB, output approximately 1.2 GiB, free disk 51 GiB, memory-pressure free percentage 49%, and AC is attached. Middleware/MySQL/Redis are UP; both production fleets remain PAUSED on campaign 10.

Left the jobs, resource guards, configuration and original September 13 around-noon endpoint unchanged. No auxiliary trial, source change, cloud rental or reset-credit use. The eighth round is in flight, not another completed result; no successor strategy has been chosen or launched.

## Eighth epoch in flight — recovered proposal independently verified, September 12

At the 14:31 EDT check, row2-control's cumulative model counter increased from 50 to 51, the first new proposal in the long-epoch phase. The progress log records it at elapsed 7,640.722 seconds, after a 7,639.212377-second solve, with 76,492 cliques, 140 core-edge flips and 152 last-vertex flips. Its 1,000 new sampled clauses increased retained constraints from 63,466 to 64,466. All other model counters and all retained best counts remained unchanged. This is an in-flight result, not an eighth completed epoch.

The deployed code saves full graphs only for improvements, so this worse proposal was not retained directly. Its assignment was recovered from existing evidence without touching the running solver. Because clause sharing is OFF, every newly harvested clause must be false under that proposal: their literal signs uniquely determine 560 of 561 flip variables. The remaining variable 324, edge (157,167), is uniquely unflipped given the logged total of 140 core flips. A separate JavaScript audit reconstructed the variable map from the raw upper-triangular input, checked the exported mapping, verified all 63,466 preceding clauses are satisfied, and decoded all 1,000 new clauses as complete monochromatic K8s in the recovered graph.

The full graph is saved as `results/boundary-campaign-sep10-recovery-sep12/row2-control-epoch18-round51.edges`, SHA256 `6c402f30f1b9a536ff0eeebe75c17279167d85002556befe6a1d7d6e06d993bb`. Recovery code, metadata, the two-line progress snapshot and raw primitive-recount output are preserved in the same directory (about 60 KiB total). The recovery script deliberately checks the original round-51 checkpoint metadata; later checkpoint growth may prevent that strict replay, but the saved full graph remains independently recountable. The script replay passed again at 16:32 EDT. Pinned binary and source hashes still matched their recorded deployment hashes.

The independent primitive notebook function cell counted **38,530 red + 37,962 blue = 76,492** in 36.186 seconds, exactly matching the solver's reported count. It ran at nice 15 with a 120-second alarm and completed normally. Only the function cell beginning `def bitstring_to_adjacency` was extracted and executed; no notebook access/setup cells were executed or displayed. No additional Rust recount was substituted for this external oracle.

This proposal is 51,053 cliques worse than the independently verified 25,439 baseline, so it was not promoted. One control proposal versus none from sharing is not a demonstrated quality benefit, a new bound, an impossibility result or evidence of a nonisomorphic basin. At the 16:32 EDT follow-up the same twelve lanes remain RUNNING in epoch-000018, about five hours twenty-five minutes into the six-hour budget; row2-control is still at 51 models and no further proposal needs verification. Numeric-process RSS is about 4.18 GiB, disk free 51 GiB, memory-pressure free percentage 47%, AC attached, and middleware/MySQL/Redis UP. Both production fleets remain PAUSED on campaign 10. No solver, source, runtime configuration, allocation or deadline was changed; the temporary recount job has ended. Keep the original September 13 around-noon deadline.

## Eighth six-hour epoch — September 12, 18:38 EDT assessment

All twelve epoch-000018 summaries are UNKNOWN with best 25,439. Row2-control's cumulative model count increased 50 to 51; every other lane's count is unchanged from epoch-000017. This is the same 76,492-clique proposal recovered and independently verified above, not another discovery. The completed epoch contains no additional proposal or improvement. Controls added 3,889 constraints: 2,889 from saved-best re-harvesting and 1,000 from that proposal. Sharing added 8,060 from saved-best re-harvesting alone.

Solver-reported runtimes span 21,600.033–21,600.092 seconds. All twelve guardians report exit 0 / SOLVER_EXIT without cleanup errors; guardian lifetimes span 21,601.161–21,601.543 seconds. All twelve retained best graphs passed direct byte-for-byte comparisons with the primitive-notebook-verified seed. The thirteen SHA256 hashes including the input all equal `6b81f8b0023e9ca876eac675abd258ba7e3344032892068e7316de9caf488cad`. No recount or promotion is pending.

Across eight completed long epochs, the totals are one new control proposal, zero new sharing proposals and zero improved graphs: 576 solver-hours of allocated wall budget, not measured CPU-hours. The one proposal is worse than the baseline. These results establish neither a clause-sharing quality benefit nor a new bound or impossibility proof.

All twelve epoch-000019 launch records resume their own lane's epoch-000018 checkpoint with unchanged six-hour/72-hour budgets. Current checkpoint model counts and best counts remain unchanged. Fresh error-free state, the existing LaunchAgent and twelve solvers in their expected owned groups confirm the ninth long epoch is running, about one hour thirty-one minutes into its budget at 18:38 EDT. Health checks at 18:33 show 94.7–94.9% CPU per solver over five seconds with advancing CPU times and no swap activity, about 3.45 GiB numeric-process RSS, approximately 1.2 GiB output, 51 GiB free disk, 50% memory-pressure free percentage and AC attached. Middleware/MySQL/Redis are UP; both production fleets remain PAUSED on campaign 10. No auxiliary job remains.

Left all jobs, configuration, resource guards and the original September 13 around-noon endpoint unchanged. The ninth epoch should finish around September 12, 23:07 EDT, subject to host interruptions. No successor strategy, extra trial, cloud rental or reset-credit use; do not extend this bounded experiment automatically or describe the ninth in-flight epoch as a completed result.

## Ninth six-hour epoch — September 13, 00:35 EDT assessment

All twelve epoch-000019 summaries are UNKNOWN with best 25,439 and unchanged model counts relative to epoch-000018. Neither arm produced a new proposal or improvement. Controls added 2,775 constraints and sharing added 8,060 through saved-best re-harvesting alone. Solver-reported runtimes span 21,600.047–21,600.097 seconds. All twelve guardians report exit 0 / SOLVER_EXIT without cleanup errors; guardian lifetimes span 21,601.291–21,601.545 seconds.

Every retained epoch-000019 best graph passed a direct byte-for-byte comparison with the primitive-notebook-verified seed, whose freshly checked SHA256 is `6b81f8b0023e9ca876eac675abd258ba7e3344032892068e7316de9caf488cad`. No recount or promotion is pending. Across nine completed long epochs, there is still only the previously verified 76,492-clique control proposal, zero sharing proposals and zero improved graphs: 648 solver-hours of allocated wall budget, not measured CPU-hours. This establishes neither a clause-sharing quality benefit nor a new bound or impossibility proof.

All twelve epoch-000020 launch records resume their own lane's epoch-000019 checkpoint with unchanged six-hour/72-hour budgets. Current checkpoint model counts and best counts remain unchanged; every saved best assignment has no flips from the seed. Fresh error-free state, the existing LaunchAgent and twelve solvers in their expected owned groups confirm the tenth long epoch is running, about one hour twenty-eight minutes into its budget. A five-second CPU sample shows 95.0–95.1% per solver with advancing CPU times and no swap activity. Numeric-process RSS is about 3.51 GiB, output approximately 1.3 GiB, free disk 51 GiB and memory-pressure free percentage 50%; AC is attached. Middleware/MySQL/Redis are UP, both production fleets remain PAUSED on campaign 10, and no auxiliary job remains.

Kept all jobs, configuration, resource guards and the original September 13 around-noon endpoint unchanged. The tenth epoch should finish around September 13, 05:07 EDT, subject to host interruptions. No successor strategy, extra trial, cloud rental or reset-credit use. The tenth round is in flight, not another completed negative result; do not extend the bounded portfolio automatically.

## Tenth six-hour epoch — September 13, 06:38 EDT assessment

All twelve epoch-000020 summaries are UNKNOWN with best 25,439 and unchanged model counts relative to epoch-000019. Neither arm produced a new proposal or improvement. Controls added 2,747 constraints and sharing added 7,433 through saved-best re-harvesting alone. Solver-reported runtimes span 21,600.041–21,600.093 seconds. All twelve guardians report exit 0 / SOLVER_EXIT without cleanup errors; guardian lifetimes span 21,601.231–21,601.520 seconds.

Every retained epoch-000020 best graph passed a direct byte-for-byte comparison with the primitive-notebook-verified seed, whose freshly checked SHA256 is `6b81f8b0023e9ca876eac675abd258ba7e3344032892068e7316de9caf488cad`. No recount or promotion is pending. Across ten completed long epochs, there is still only the previously verified 76,492-clique control proposal, zero sharing proposals and zero improved graphs: 720 solver-hours of allocated wall budget, not measured CPU-hours. This establishes neither a clause-sharing quality benefit nor a new bound or impossibility proof.

All twelve epoch-000021 launch records resume their own lane's epoch-000020 checkpoint with unchanged six-hour/72-hour budgets. Current checkpoint model counts and best counts remain unchanged; every saved best assignment has no flips from the seed. Fresh error-free state, the existing LaunchAgent and twelve solvers in their expected owned groups confirm the eleventh long epoch is running, about one hour thirty-one minutes into its budget. A five-second CPU sample shows 94.2–94.4% per solver with advancing CPU times and no swap activity. Numeric-process RSS is about 4.07 GiB, output approximately 1.4 GiB, free disk 50 GiB and memory-pressure free percentage 52%; AC is attached. Middleware/MySQL/Redis are UP, both production fleets remain PAUSED on campaign 10, and no auxiliary job remains.

Kept all jobs, configuration, resource guards and the original September 13 around-noon endpoint unchanged. The eleventh epoch should finish around September 13, 11:07 EDT, subject to host interruptions. No successor strategy, extra trial, cloud rental or reset-credit use. The eleventh round is in flight, not another completed negative result; do not extend the bounded portfolio automatically.

## Final six-hour epoch and campaign closeout — September 13

Epoch-000021 completed in all twelve lanes: UNKNOWN / best 25,439, unchanged model counters, solver runtimes 21,600.052–21,600.083 seconds, and exit 0 / SOLVER_EXIT with no guardian cleanup errors. All retained best files were byte-identical to the verified seed. It added 2,500 control and 7,190 sharing constraints through saved-best re-harvesting, not proposals.

The original deadline then stopped partial epoch-000022 at September 13, 12:02:04 EDT. Every lane resumed its own prior checkpoint and retained best 25,439 with no new models or best-assignment flips. Guardian durations were 3,275.141–3,283.123 seconds; final stop reason was PARENT_LIFELINE_EOF with return code -15. Controls added 2,488 constraints and sharing added 6,862 through re-harvesting. This interrupted segment has no normal summaries and is not a twelfth full six-hour round.

A complete final re-audit checked all 132 completed lane-epoch summaries and guardian results from epochs 000011–000021 and all 132 retained best files. The long phase produced one new control proposal (the previously verified, worse 76,492 graph), zero sharing proposals and zero improvements across 792 solver-hours of nominal wall budget—not measured CPU-hours. The final partial segment added no new proposal or improvement. No new bound or impossibility conclusion follows.

State is now CAMPAIGN_WINDOW_ENDED. One final mixed-hot-control job retains a cleanup permission warning; the initial cause is unresolved, but all recorded final groups and guardian PIDs are absent. The expired numeric LaunchAgent is disabled and unloaded; the research follow-up remains active. Both production fleets stay paused on campaign 10. No successor trial has launched.

See the [final closeout report](2026-09-13-campaign-closeout.md) and machine-readable audit (local file `results/boundary-campaign-sep10-closeout-sep13.json`) for terminal records, checkpoint hashes, retained warning, host health and the proposed next short pilot awaiting approval. Earlier running-state descriptions above are historical, not the current operational state.
