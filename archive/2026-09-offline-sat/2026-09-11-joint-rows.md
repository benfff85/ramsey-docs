# Objective-driven joint-row probe

> **Finished** · 2026-09-11 · [September 2026: offline SAT around the 25,439 record](README.md) · [Home](../../README.md)
>
> **In short:** Objective-driven joint-row heuristic on three vertex pairs of graph 3334326: no improvement over 25,439 at 30 s per case. Incomplete heuristic, not an exhaustive MaxSAT or lock proof.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

This follows the null six-hour SAT and wider-boundary probes. The question is whether jointly recoloring two full vertex rows while directly minimizing their monochromatic K8 contribution can improve the current graph 3334326. It is an incomplete SATLike/weighted-clause heuristic, **not** an exhaustive MaxSAT certificate or proof that a pair is locked.

Use the existing `joint_pilot` binary without source changes or a rebuild. Its output includes a complete changed-edge list on every reported improvement, so a hit can be reconstructed from the immutable input and independently recounted with the primitive notebook. The program also fully recounts any hit internally before reporting it. Do not promote a count alone without the reconstructed graph.

Provenance:

- Binary SHA256: `686794cc00516e0a49a76e2cb5b02c0683b043b64e025f523f39c1848632864f`.
- Inspected source SHA256: `251d3c5b453817eece0a7a70355240c4f877a7dc369de7d44c1bab554c355f91` (the pre-existing binary is not being claimed as a fresh build of this source).
- Input SHA256: `6b81f8b0023e9ca876eac675abd258ba7e3344032892068e7316de9caf488cad`; independently verified baseline 25,439.
- Config: `results/joint-objective-spike-sep11-config.json`.
- Artifacts: `results/joint-objective-spike-sep11/{anchor,pairs}/`, including immutable commands/config, file-backed logs, guardian result and controller records.

The short research spike is within the user's explicit authorization to pursue local leads. It first runs the existing tiny anchor (60-second outer limit), then tests pairs (157,281), (131,281), (227,281), 30 seconds per outer edge-color case. This is approximately two inner budgets per pair, not 30 seconds for the whole pair. The complete batch has a 360-second outer cap, a 6 GiB group RSS cap, an AC guard, a 20 GiB free-disk floor and a 128 MiB output cap. One low-priority process is supervised by the existing tested guardian/lifeline mechanism. The main twelve-lane SAT campaign stays untouched.

The tiny n=11/k=4 anchor passed: baseline total 12, through-pair contribution 4, brute-force joint optimum 0, heuristic best 0, distance two, and the final total recount matched. The production run reports the matching baseline total 25,439. It constructs 22,441,440 clauses per edge-color case for each selected pair; observed process RSS was about 2.3 GiB.

## Completed result — September 11, 04:21 EDT check

All three pairs completed without an improvement. Each starts from the same immutable baseline, and both possible colors of the mutual edge were tested.

| Pair | Best delta | Distance of retained best | Reported moves |
|---|---:|---:|---:|
| (157,281) | 0 | 0 | 40,000 |
| (131,281) | 0 | 0 | 40,464 |
| (227,281) | 0 | 0 | 42,224 |

The batch finished in 186.602 guardian-measured seconds, exit 0, with no cleanup error. The anchor also exited 0 cleanly. Process inspection found no remaining joint-pilot process and the original twelve CaDiCaL processes still running. Final pair-log SHA256: `7b9be9bfb9984fdc3e12141e6013b1a0c09922a19d45f8fad94f856642cfaf87`. Input, binary and inspected-source hashes still match the provenance above. No improved graph was emitted or needs independent promotion; the best verified count remains 25,439.

This finite heuristic probe gives no evidence of an escape through these three pairs at these budgets. It is **not** an optimality certificate and does not rule out other seeds, pairs, larger reconstructions or a different core. The small anchor validates a tiny case, not every production-size move. Do not treat the 30-second budgets as exhaustive searches.

The main campaign remains RUNNING with twelve lanes, fresh state and no errors, at epoch-000012. Middleware/MySQL/Redis are UP; both ordinary fleets remain PAUSED on campaign 10. The host is on AC, has 53 GiB free disk, and reports 49% memory-pressure free percentage. No main settings, checkpoints, deadlines or production files were changed. No further objective probe is running. The next scheduled check should inspect the second six-hour epoch before changing the long-running portfolio; another timeout extension is not justified by these null results alone.
