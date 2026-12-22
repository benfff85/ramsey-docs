# Fleet throughput climbs from 88 to 322 M units/s

> **Finished** · 2026-08-24 to 2026-08-26 · [Working notes, 2026](README.md) · [Home](../../README.md)
>
> **In short:** Aug 24-26 2026: fleet throughput rose from about 88 to 322 M units/s via compressed candidate sets, derived hoist carry, kernel work and a 6-CPU plus 10-GPU hybrid. GPU-only offload was slower.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

**Full writeup: `ramsey-mw/docs/investigations/post-hoist-bottleneck-review.md` Parts 6-8.**

**FLEET: ~88 -> 322 M units/sec over three days.** Deployed on m4: **6 docker CPU workers +
10 native GPU-assisted workers** (`scripts/gpu-fleet.sh`), m1 upgraded and contributing.

**GPU HYBRID (+42%)**: the GPU is SLOWER than the CPU fleet as an offload (0.6x) and only pays run
CONCURRENTLY — dispatch a chunk, classify the next while it runs, collect a chunk late
(dispatch-and-wait 2.5x, pipelined 5.3x). Mix is a two-resource balance: 0 GPU = 189.6, 10 GPU =
269.1, 16 GPU = 237.3 M u/s — an all-GPU fleet queues on one device while cores idle. Worker total
must equal core count (14 = -7%, 20 = -10%). GPU value tracks CPU SCARCITY: +2.7% at 6 workers,
+15% at 16. Curve is in `scripts/gpu-fleet.sh`; re-derive on new hardware.

**Push 1: +16.9%. Push 2: +53.2%. Push 3 (single-fill compression): +14.1%.** Per-worker **5.93 -> 10.00 M units/sec**;
live fleet **172 M u/s** with m1.

**THE BIG ONE — compressed candidate set (worker #120, +37.9% alone).** Below the first
intersection the correction only touches subsets of P, and |P| NEVER exceeds one u64 on real
campaign graphs (measured 400k corrections: max **32** for n=4, **49** for n=3; means 17.0/34.5).
It was using 320-bit sets for a ~17-element set. Relabel into a dense 0..|P| index space, build the
induced subgraph as one u64 mask per candidate, run the whole recursion on single words. >64 falls
back to the full-width path (never fired, but the bound is empirical).
**Its first implementation measured 0.94x — SLOWER — with identical maths**, because it zeroed a
288-byte scratch array and copied a full-width row per candidate every call. A negative
micro-benchmark on a sound idea can be an implementation artefact: check where the cycles went
before discarding.
Per-worker 5.93 -> 7.20 M units/sec; fleet 16 local workers ~88 -> ~111 M u/s; ~132 M u/s with m1.
**Push 2 = two more counting-kernel changes** (worker #117 thread the candidate count to the child,
+6.9%; #118 fold the third-to-last recursion level, +7.5%) — both found by RE-PROFILING after push 1,
which concentrated the bottleneck (`count_inplace` 74.4% -> 76.7%) rather than moving it.
Three changes, each measured against its own adjacent baseline: counting kernel **+8.5%**,
derived hoist carry **+7.35%**, worker count 14->16 **+3.6%**.

- **Counting kernel (worker #116), +8.5%.** Profiling put 74.4% of compute in
  `bron_kerbosch_count_inplace`. Two count-preserving changes: `BitMatrix::and_cardinality` fuses
  the AND with its popcount at the second-to-last recursion level (the most-executed operation in
  the worker; the materialised intermediate was stopping the compiler collapsing it), and the
  general loop breaks once `remaining + depth < clique_size` because those children provably
  return 0.
- **PROFILE BEFORE TUNING.** `sample` on a NATIVE worker (not the container) run against the live
  fleet, filtering kernel-wait frames, gives the breakdown in seconds. Every optimisation relocates
  the bottleneck.

- **Derived hoist carry (worker #115), +7.35%.** `carry_forward` used to discard ~8,983 of 39,621
  entries per stage and rebuild each at ~168 us. Their delta has a closed form:
  `single_{G xor f}(e) = single_G(e) +- N`, `N` = k-cliques containing `V(e) | V(f)` with every edge
  except `e` and `f` in colour `NOT c_e`; sign is `+` iff `c_f == c_e`. The old
  `cross_pairs == Mixed` predicate is exactly the `N == 0` case — the module had half the arithmetic
  in it already. Now only the flipped edges themselves are invalidated (1-2 per stage).
- **Worker count 14 -> 16 (compose flag), +3.6%.** Found in `docker stats`, not in the code.

**THE BOTTLENECK MOVED FOUR TIMES.** Re-profile after every win — each push's target was invisible
before the previous one landed. Carry -> kernel -> pair correction -> (GPU took it) -> single_created
fill. The pair correction that two whole pushes were about is now 0.3% of CPU. The profile now points
at `pair_classify`, i.e. the cost of ENUMERATING 392M units/stage, not of evaluating one — further
gains likely need fewer units, not cheaper units.

**Three lessons that generalise:**
1. **Composition is unreliable in BOTH directions.** +3.6% and +7.35% composed to +11.3% and
   measured +8.5%; all three compose to +17.7% and measured +16.9%. Neither the optimistic nor the
   pessimistic reading of a stacked estimate is safe — measure the ends.
2. **The denominator error runs both ways.** The carry was sized at 4-5% from the instrumented fill
   counter and delivered 7.35%, because that counter only measures fills INSIDE the unit loop — the
   co-operative slice fill at stage engage is charged to "busy" and never appears in it. Check what
   an instrument EXCLUDES.
3. **The optimum worker count is a function of the engine, not just the hardware.** 18 workers was
   equal to 16 before the carry and 3.3% WORSE after. Re-sweep after any change to the
   compute/turnover balance.

**Measurement floor on this fleet: ~2%.** The campaign's own hourly stage count varies ±5% at fixed
configuration (944-1119 stages/hour), because the search changes what each stage costs. Below ~2%
use ALTERNATING blocks and paired differences — a sequential 16-then-18 would have read -3.4% and
18-then-16 ~0 from the same truth. See [[feedback_perf_measurement]].

**The external oracle — use it before any kernel change.** Every other correctness test here
compares the code against ITSELF (carried vs rebuilt, hoisted vs seeded kernel) and would keep
passing if a kernel change silently altered a clique count, because both sides move together. The
three production fixtures carry `clique_count` values recorded in the campaign DB by an EARLIER
build, so counting all mono-8-cliques of a 282-vertex graph must reproduce 744488/744489/744489:
`cargo test --release --test carry_forward_production_scale -- --ignored`

**`docker stats` UNDERCOUNTS CPU — never size headroom with it.** It claimed 66%/worker and 534%
headroom (5.3 idle cores); host `top` said 85.2% user / 14.8% idle. That is why 50% more workers
bought almost nothing. Cross-check with `top -l 2 -n 0`. Redis RT 0.33 ms and the mw endpoint 3.8 ms
were also measured directly — together ~3% of a 170 ms cycle, so I/O is not the ceiling.

**GPU offload: MEASURED NEGATIVE, do not retry as an offload.** M4 Max 40-core GPU does 9.62 M
corrections/s on the dominant n=4 case vs ~15.7 M/s for the 16-core CPU fleet — **0.6x, slower**.
Hybrid ceiling ~1.5x. Two structural facts: **no containerised worker can reach Metal** (Linux
image, no GPU device nodes — it would need native macOS workers), and the probe that suggested "8x"
had validated GPU against CPU while **both implemented the same wrong algorithm** (edges-in-
neighbourhood, i.e. 3x triangles, not (k-n)-cliques) — the self-referential trap the oracle exists
to prevent; 20,000/20,000 disagreed once checked against the real primitive. Engine kept as draft
worker PR #119; the only redesign worth trying is one THREADGROUP per correction. **But the GPU dead
end is what produced the +37.9% win** — profiling why the Metal kernel collapsed is what prompted
measuring |P| at all.

**Dead ends, do not retry without new information:** `TARGET_CPU=apple-m4` (two tests, +1.4% then
-1.2%, controls differ by more than the effect); stage-tail taper (null, worker PR #114 draft);
Postgres migration (DB is ~0.5% of the stage cycle); **more than 16 workers** (24 re-tested on the
new kernel: pairs disagreed in SIGN, -2.8% and +1.3% — the earlier +3.8% was drift); the **set-bit
iterator** (already optimal: trailing-zeros + clear-lowest-bit, no rescanning). Related: [[project_stage_turnover]],
[[project_pair_hoist]].
