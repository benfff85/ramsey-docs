# Rented machines compared (2026-12-16 and 17)

> **Finished** · 2026-12-16 to 2026-12-17 · [The solver and the machines](README.md) · [Home](../../README.md)
>
> **In short:** The same 16 solves timed on two Macs and three kinds of rented machine, plus CPU and GPU tests on the NVIDIA GB10. A GB10 does the work of about 16 M4 Max cores for about $0.08 an hour; its GPU does not help the solver.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

**In short.** One NVIDIA GB10 (20 ARM cores) does the work of about 16 M4 Max cores for about $0.08 an hour, as much as a Ryzen 9 9900X. A
Threadripper PRO 9975WX with 61 workers does about 37. The GB10's GPU can count cliques fast, but it does not help the SAT
solver, whose checks are short and depend on each other.

## December 16 compute comparison

We timed the same 16 reference cases on five machines. One unit of throughput is the work of one
reference M4 Max core in the December 8 SAT run. For each solve we divided its CPU time by the reference
time for that case. We divided the number of available cores on each Mac or tested lanes on each rental by the median ratio.

| CPU | Concurrent probe lanes | Timed solves | Relative speed per lane | Estimated capacity in reference cores |
|---|---:|---:|---:|---:|
| Apple M1 | 1 | 16 | 0.546 | 4.4 |
| Apple M4 Max | 1 | 16 | 1.063 | 17.0 |
| Ryzen 9 9900X | 23 | 193 | 0.684 | 15.7 |
| Threadripper PRO 9975WX | 61 | 463 | 0.611 | 37.3 |
| NVIDIA GB10 (ARM64 CPU) | 19 | 193 | 0.851 | 16.2 |

The Mac estimates extrapolate a low-priority single process to 8 and 16 cores. Both Macs were already
busy, and performance and efficiency cores differ. The rented machines repeated the cases under load
after a 20-second warm-up. All timed solves matched the reference clause counts. These measurements
describe this solver and input set. They cannot predict how many families will finish in an hour.

The 9975WX delivered about 2.4 times the probe throughput of the 9900X. In the actual search we used
60 and 21 solver processes respectively. We sent different parked trees to each host and returned
checkpoints about every five minutes. The M4 checked the returned assignments against the original
tree, checked coverage, and independently verified a seeded sample of leaf proofs on completed trees.
The [status table](../../STATUS.md) keeps those results separate from fully certified exclusions.

## GB10 CPU benchmark

On 2026-12-16 at 23:54 UTC we ran the same SAT solver on a GB10 host. We compiled the Rust
code and its C++ dependency for Linux ARM64 and used the CPU only. The container exposed
20 cores, ten each of CPU parts `0xd85` and `0xd87`, with a 19.2-core quota. The probe cycled through
16 previously solved inputs, staggered the workers over 10 seconds and excluded starts before
20 seconds. The 60-second window took 65 seconds including time for active solves to finish.
All 193 timed runs matched the reference clause counts, with zero failed attempts.

**The GB10 roughly matched the Ryzen 9 9900X** and delivered about 43% of the 9975WX's
estimated throughput. Its median CPU time per case was 1.175 times the M4 reference.
The 10th and 90th percentiles were 0.841 and 2.032. With this much variation,
a single short run cannot establish a speed advantage over the Ryzen. As a cross-check,
weighting by total CPU time gives 15.8 reference cores (19 × 628.76 / 754.785).
These estimates apply to CPU solving only. We did not measure GPU performance or proof transfers.

At the interruptible rate of $0.07686/hour, 10 GB of disk brought the estimate to $0.0796/hour,
or $0.00492 per reference core-hour before transfers. The trial cost less than $0.01
including startup attempts. Only the benchmark ran. Search counts and proof coverage are unchanged.

## GB10 one-hour CPU test

From 00:05:12 to 01:05:12 UTC on December 17 we tested another GB10 with the same CPU configuration.
The workers cycled through the same 16 solved cases. We kept 19 workers busy for an hour after a
20-second warm-up. We allowed in-flight solves to finish, then released the host. The test used
no GPU time and made no changes to the search ledger.

The median CPU-time method gives **15.9 reference M4 cores**, compared with 16.2 in the short test.
For a sustained workload we also measured how much work finished per second of wall time.
For each completed solve we credited the M4 reference time for that input and divided the sum by
the interval length. This measure includes scheduling and process startup overhead.

| Minutes after warm-up | Solves finished | Reference cores delivered |
|---|---:|---:|
| 0–10 | 2,877 | 15.64 |
| 10–20 | 2,877 | 15.63 |
| 20–30 | 2,852 | 15.50 |
| 30–40 | 2,876 | 15.63 |
| 40–50 | 2,868 | 15.58 |
| 50–60 | 2,876 | 15.64 |
| **Full hour** | **17,226** | **15.60** |

The median calculation uses solves that started during the measured hour. The table counts solves
that finished during it. Both totals were 17,226 because 19 solves crossed each boundary.
All 17,322 attempts, including warm-up and drain, matched the reference clause counts. None failed.
The first and last intervals delivered the same throughput to two decimal places.

The interruptible bid was $0.07686/hour. Including 10 GB of disk brought the rate to
$0.07964/hour, or $0.00510 per delivered reference core-hour before transfer costs.
The full rental cost about $0.082 with startup and teardown. These prices describe one rental.
A search that returns large proof archives would need a separate transfer and storage estimate.

## Vast ARM options

At 02:02 UTC on December 17 we found 29 distinct rentable ARM64 machines. For each machine
we kept the cheaper of its on-demand price and a planning bid 26% above its advertised minimum.
Both include 10 GB of disk. The bid is an estimate and can fail or be interrupted.

| Listed CPU | Accelerator | Machines | Effective CPU cores | Lowest on-demand $/h |
|---|---|---:|---:|---:|
| Cortex-A725 | GB10 | 24 | 20 | 0.2961 |
| Neoverse-V2 | RTX PRO 6000 Max-Q | 1 | 16 | 1.2943 |
| Neoverse-V2 | GB200 | 3 | 36–144 | 9.3880 |
| Neoverse-V2 | GB300 | 1 | 72 | 8.4392 |

Four GB10s came in under $0.10/hour at the planning bid. Two were verified, one was unverified
and one was marked deverified. The median across all 24 was $0.3335/hour. The inexpensive
offers depended on bidding. We paid about $0.081/hour including disk for the CUDA test.
At the delivery rate from the [one-hour CPU test](#gb10-one-hour-cpu-test), that price buys a reference
core-hour for about $0.0052 before network charges. Recheck both transfer prices and the
available CPU quota before renting. We have no solver measurements for Neoverse-V2.

## GB10 CUDA benchmark

The GB10 can count many independent clique extensions at once. Our SAT solver uses a different
operation. It looks for a witness in a changing partial assignment and can learn a clause as soon
as it finds one. We ran the two workloads side by side to measure competition for the same machine.

### Kernel profile

We sampled legal red and blue edge pairs from the [282-vertex graph](../../data/k282-best-24927.txt).
We kept pairs that need a correction. The four sets covered a mix of endpoint counts, shared
endpoints only, disjoint endpoints only and a second mixed sample grouped by shape. Each of the four kernels returned the same counts as the Rust worker for all
1,048,576 requests. We also checked every 127th request with a separate list-based recursion.

| CUDA method | Median kernel time for 65,536 mixed requests |
|---|---:|
| One thread per request | 10,955 µs |
| One warp per request using full adjacency rows | 4,642 µs |
| One warp with a 64-bit local graph | 363 µs |
| One warp with 32-bit or 64-bit masks according to candidate count | 305 µs |

These are device event times at 128 threads per block. For the last row, median input and output
copies took 30 and 8 µs. The median wall time for a synchronous submission was 942 µs. The
difference includes host scheduling and synchronization. With the same kernel, a batch of
three-vertex seeds took 1,115 µs versus 143 µs for four-vertex seeds. The mix matters.

### Concurrent CPU and GPU throughput

We warmed up for 20 seconds and measured 205 seconds per SAT window. GPU rates use complete
five-second intervals inside those windows. Each GPU submission used
65,536 requests, with four submissions per wait and a full CPU comparison of the returned arrays.
The GPU replayed prebuilt requests. The CPU solved the 16 reference SAT cases independently.

| Workloads | Windows | Delivered reference M4 cores | Million checked corrections/s |
|---|---:|---:|---:|
| GPU only | 1 | — | 134.6 |
| 19 SAT workers | 3 | 15.48 | — |
| 19 SAT workers and GPU | 2 | 14.99 | 157.3 |
| 18 SAT workers | 2 | 15.35 | — |
| 18 SAT workers and GPU | 2 | 14.91 | 158.4 |

All 9,434 SAT attempts matched the expected status and clause count. Of those, 8,608 finished
inside measured windows. The averages on the first machine imply a 3.2% SAT cost at 19 workers and 2.8%
at 18. The difference between worker counts is small relative to the variation between windows.
We would keep 19 workers for SAT alone. Concurrent CUDA is attractive only with useful independent
work. The interruptible rental stopped during the final GPU-only repeat, so we excluded that
partial window. We used a second GB10 for the replay and callback tests within the original time limit.

### Replay with the worker’s filters

On the same graph we held the cutoff at 24,928, which accepts ties with the current score
or improvements. The Rust row selector and pair classifier produced 119,000 correction requests
from 392,455,910 red–blue edge pairs. Of those requests, 19,264 had three distinct vertices.
The ordering of the edges, the requests and the Rust counts matched checksums from the Mac.

The replay’s single-threaded request generation took a median 299 ms. The 19-thread Rust count
then took 12.7 ms. Replacing only that count with CUDA took 1.51 ms for a single submission
including packing and scattering. This saves about 11 ms on a path dominated by request generation.

We also tested a way to avoid most of that preparation. Sort the opposite-color edges by the number
of existing cliques they break. For each edge, stop scanning as soon as the remaining edges cannot
meet the lower bound. Check the remaining cross-edge colors and send only eligible requests to
the counter. The sorted CPU filter alone took 5.17 ms with one thread and 1.21 ms with 19.
Moving selection and counting to CUDA took 1.96–3.60 ms across four block sizes, including
uploads, synchronization and return of pair IDs and counts. Sorting took another 0.43 ms.
We compared every returned ID, seed set and count with Rust, regardless of output order.

This is a fixed-cutoff test of the correction step on one graph. It excludes building edge tables
(2.94 seconds from scratch), resolving pairs that need no correction, updating the cutoff,
ranking candidates and coordinating workers. It cannot establish a full search speedup.

### SAT callback measurements

We reran the same 16 solved inputs with timers around the SAT solver’s pending checks.
The instrumented and original binaries agreed on status, clause counts and check counts.
Across 3,574,941 checks, each nonempty call averaged 2.38 checks. About 53% handled just one
and 88% handled four or fewer. The largest handled 40. The solver can learn a clause at the
first witness and backtrack, invalidating queued work.

The timed search for a clique averaged 2.32 µs per check. A nonempty call took 6.76 µs on
average including learning and instrumentation. The clique search accounted for roughly 21% of
summed elapsed solver time on this reference set. These are GB10 timings for these cases.

That second interruptible rental stopped after the replay and callback runs. We returned to the
first machine for a minimal CUDA test. For four items, the median time to send inputs, add an
integer on the GPU and read back outputs was 8.10 µs when the CPU spun and 17.79 µs when
it blocked. Each median uses 4,000 observations after 96 warm-ups. Even a trivial round trip
cost more than the average useful callback on the other GB10. The two measurements give a
scale comparison across similar hosts. We have no evidence of faster SAT solving with CUDA.

### Batching and synchronization

The final rental also tested how often to wait for the GPU. We repeated each configuration
twice for seven seconds with 65,536 requests per submission, checking every result. With blocking
waits, issuing one, four or sixteen batches before waiting yielded 95, 139 and 170 million
corrections per second respectively. The deepest queue used about 0.09 CPU cores. Busy-waiting
reached 201 million at the same depth and consumed one CPU core. These short runs used the
same four batches repeatedly. They exclude the cost of generating new work.

In a final run with 19 SAT workers and 16 batches per blocking wait, the GPU sustained
172.6 million checked corrections per second over 239 seconds. During the 205-second SAT
measurement inside that run, the workers delivered 14.85 reference cores. All 1,025 attempts
passed. This single follow-up used a different queue depth and is separate from the table.
The three rentals on two machines cost about $0.087 in total, including startup and transfers.

### Implications for the M4 Max

We would keep the SAT checks on the CPU. Across 800 recent records from four active M4 Max
trees, total solver CPU time divided by recorded checks was 25.6 µs. That includes propagation,
clause handling and every other solver operation. It is an upper bound on the average time
available to save per check. We did not measure Metal dispatch latency in this test.

For the separate graph search, the worker already batches corrections with Metal. The promising
next comparison there is the sorted filter on the CPU feeding the existing Metal counter,
measured in complete stages per second. The GPU needs enough independent work to amortize
[synchronization](https://developer.apple.com/library/archive/documentation/3DDrawing/Conceptual/MTLBestPracticesGuide/CommandBuffers.html).

The [Apple Neural Engine](https://developer.apple.com/documentation/coreml/mlcomputeunits) could
run a prediction model to help order or split difficult cubes. First compare a simple scheduling
rule against the current policy on held-out families using CPU-hours per finished tree. Keep
all branches and verify results with the existing solver and proof checks. We have no measured
benefit from a learned model.
