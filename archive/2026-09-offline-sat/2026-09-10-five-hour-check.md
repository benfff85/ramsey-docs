# First durable-portfolio assessment

> **Finished** · 2026-09-10 · [September 2026: offline SAT around the 25,439 record](README.md) · [Home](../../README.md)
>
> **In short:** Five-hour health check of twelve boundary SAT lanes: no improvement on 25,439; late clause growth came from re-harvesting, not new models. Led to six-hour epochs.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

Observed September 10, approximately 17:04 EDT, five hours after launch. All twelve lanes completed ten 30-minute epochs and started epoch 000010. Controller heartbeat was current, every prior epoch resumed normally, and no cleanup/resource errors were recorded. Best remained the independently verified 25,439. No improved candidate requires promotion or an independent recount.

## Mathematical progress versus bookkeeping

| Boundary | Control models: first / tenth epoch | Sharing models: first / tenth epoch |
|---|---:|---:|
| 157,281 | 50 / 50 | 28 / 28 |
| 0,1,281 | 62 / 63 | 27 / 27 |
| 131,157,281 | 60 / 61 | 27 / 28 |
| 157,227,281 | 61 / 63 | 27 / 27 |
| 65,227,281 | 62 / 62 | 27 / 27 |
| 7,42,281 | 62 / 62 | 27 / 27 |

Counts are cumulative SAT proposals, not new bests. Only five additional proposals appeared after the first epoch: four across controls, one across sharing lanes. None improved the baseline. No lane produced a new proposal in the last five completed epochs (2.5 hours per lane). Clause counts nevertheless grew: controls ended with 58,386–71,375 constraints; sharing with 71,254–108,675.

Source inspection confirms why: each resume starts from `best_flips`, retains the accumulated clauses, and re-harvests that saved graph using the new epoch seed. This can add new sound constraints even without a new SAT proposal. Increasing clause counts must not be described as discovering new graphs or improving the Ramsey bound. Each fresh solver restart also discards internal CaDiCaL learning; only harvested mathematical constraints persist.

## Next controlled adjustment

Extend all existing lanes to six-hour epochs, keeping their exact boundary/control pairing, immutable input, pinned binary, same-lane checkpoints, 12-way concurrency and resource guards. The original 72-hour campaign start/deadline is unchanged. This tests whether longer uninterrupted solves can get past the current stall; it does not assume they will. No code, mathematical encoding, production service or fleet mapping changes are needed. Prior 30-minute runtime settings and exact seeds remain in immutable epoch launch records.

Use the existing STOP-file path for a graceful checkpoint-preserving stop, validate all lane cleanup/checkpoint state, then restart the same LaunchAgent with the adjusted config. Verify that every new epoch references its own epoch-000010 checkpoint and records 21,600 seconds. Do not create a second campaign or discard evidence. Treat the initial five-hour and subsequent long-epoch phases separately in later assessments; neither establishes a clause-sharing benefit yet.

At inspection, the research groups used about 2.6 GiB RSS, campaign output was 657 MiB, disk had 57 GiB free, and the memory-pressure free percentage was 46%. AC was attached. Middleware/MySQL/Redis were UP, both original fleets remained PAUSED on campaign 10, and twelve CaDiCaL processes were doing CPU work. No cloud spend or usage-reset credit was used.

## Applied and verified

At approximately 17:07 EDT all twelve lanes had resumed into epoch-000011. Their immutable launch records all reference their own epoch-000010 checkpoint and request 21,600 seconds. All new checkpoints exist; observed CaDiCaL process count is twelve; middleware/MySQL/Redis remain UP. No source code changed. The first six-hour epoch should finish around 23:07 EDT: let it run uninterrupted unless a safety guard or candidate requires action. The existing two-hour monitor remains appropriate for health checks, not forced solver resets.
