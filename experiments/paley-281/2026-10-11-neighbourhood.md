# How far is Paley(281) from any other K8-free colouring?

> **Finished** · 2026-10-11 · [Paley(281) and its neighbourhood](README.md) · [Home](../../README.md)
>
> **In short:** Any other mono-K8-free colouring of K281 differs from Paley(281) in at least 19 edges (MIP lower bound). Campaign 10's kicks always return to the exact Paley core.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

Follows [`2026-10-10-completion-uniqueness.md`](2026-10-10-completion-uniqueness.md). That result proves that no mono-K8-free colouring of
K282 contains Paley(281) − v. So a campaign can only succeed if its 281-vertex core differs from
Paley(281) by changes that do **not** all touch one vertex. The minimum is two disjoint flipped
core edges.

## What campaign 10 actually does to the core (checked against the DB, 2026-10-11)

**The code allows core changes.** The pair enumerator (`DUAL_EDGE_CARDINALITY`) covers every
red × blue edge pair across all 282 vertices, plus every single flip. Nothing protects the core.

**The dynamics undo them.**
- **Descent touches the core.** Lineage since 2026-10-07 shows 11,712 of 478,208 accepted steps
  (2.4%) flipped core edges. 11,037 of those flipped two core edges, often with four distinct
  endpoints.
- **Kicks scramble the core.** An ILS kick changes ~2,550 core edges (graph 5046259: 969,984
  cliques, 2,554 core differences).
- **Descent restores the exact Paley(281) core** within ~2,000 stages, every time. At stage
  5,031,380, for example, the core differences went 2,554 → 654 → **0**.
- **Every low graph keeps the core.** 626 of 770 stored campaign-10 graphs have a core
  edge-for-edge identical to Paley(281), including the best (3334326, 25,439) and the latest
  (5434375, 2026-10-08). The other 144 are kick seeds or mid-repair graphs at ≥ 72,792 cliques.

**So campaign 10 cannot succeed as configured.** It does leave the core, but its attractor is the
exact Paley core, which is now proven dead.

## The question

What is the fewest core edge flips d* that turn Paley(281) into **another** mono-K8-free colouring
of K281?
- **If d* is large,** a viable core is far from Paley. Steering campaign 10 would then need a large
  jump that the descent is not allowed to undo.
- **If d* is small,** the nearby colouring is a new K8-free 281-vertex graph and a fresh seed.

**Relabellings.** A relabelled copy of Paley(281) is "another colouring" but structurally useless.
Swapping two vertices already moves ≥ 280 edges, and a solution found within that distance cannot be
a two-vertex relabelling. The relabelling effect is real at small p: P5's nearest other
triangle-free colouring is a relabelled C5, 4 flips away.

## Tool: `scripts/paley_neighbourhood.py P R DMAX [--mip]`

**WLOG edge {0,1} is flipped.** Paley(p) is arc-transitive, and z ↦ az + b with a a non-residue
maps the colouring to its complement. The problem is colour-symmetric, so every non-empty flip set
is equivalent to one containing {0,1}.

Two methods share one clique oracle. Every mono K8 must contain a flipped edge, since Paley has
none, so cliques are found from the flipped edges in their new colour.
- **SAT (CEGAR):** incremental CaDiCaL 1.9.5 (pysat), with a totalizer bounding the number of
  flips at d = 1, 2, …
- **MIP (implicit hitting set):** HiGHS minimises the number of flips subject to all clique rows
  found so far. Each row reads Σ(x_e : e was colour c) + Σ(1 − x_e : otherwise) ≥ 1.
  - Every row is necessary, so each optimum is a valid **lower bound** that only rises.
  - An optimum with no mono clique is the nearest other colouring.

**Tests** (`scripts/test_paley_neighbourhood.py`, both methods):
- Brute force over **every** flip set up to dmax, without the WLOG reduction and with an
  independent clique search, must give the same minimum distance as the tool.
- P5 must return a relabelled C5 at exactly 4. P17 (R(4,4) ground truth) must have nothing within
  3. P13, P29 and P37 at r = ω must have nothing within dmax.
- The r = ω + 1 slack cases must give 1.

**Mutation-tested**, every one caught:
- SAT: inverted clause polarity (now an immediate assert: each clause must exclude its own
  counterexample), a flip cap off by one, and red cliques only.
- MIP: the wrong sign on the "un-flip" coefficient, and edge {0,1} not pinned.

## Results at P281 (r = 7)

**The first flip already forces at least 16 more.** Flipping {0,1} alone creates **784 mono K8s**,
{0,1} ∪ Q for each blue K6 Q among the 70 common blue neighbours of 0 and 1. Any K8-free flip set
must also flip an edge in each of them.
- The minimum hitting set is **16**, MIP-optimal in 2.3 s (LP relaxation 11.53).
- So **d* ≥ 17.**
- The SAT climb had independently proved d* ≥ 10 (none within 9) before it was retired. CDCL is
  slow at counting arguments: 111 s at d = 9 and rising ~8× per step.

**The MIP loop** (`results/paley-neighbourhood/p281-mip.jsonl`):

| iteration | lower bound | rows | new K8s from the last proposal |
|---|---|---|---|
| 1 | 17 | 784 | 784 |
| 2 | 17 | 21,052 | 20,268: the 17-flip candidate creates ~20k new K8s |
| 3 | **19** | 40,627 | 19,575; the MIP itself took 664 s |

Stopped after iteration 3, since iteration 4 starts from a 40k-row MIP. MIP time per iteration went
2 s → 6 s → 664 s, while each proposal adds ~20k K8 rows.

**Result: any other mono-K8-free colouring of K281 differs from Paley(281) in at least 19 edges**
(rigorous: the MIP optimum over necessary constraints, with brute-force-tested tooling).

**Cost of going further.** The exact d* is expensive. The loop grows by ~20k constraints per
iteration and the MIPs get superlinearly harder, while the true d* may be far larger. Even proving it
out to the ~280 of a relabelling would not show that the nearest colouring is a relabelled Paley.

**What it means for steering campaign 10:**
- A viable core is at least 19 flips from Paley(281), with changes not all at one vertex.
- The fleet already explores far beyond that: kicks move ~2,550 core edges. Descent still returns to
  the exact Paley core every time.
- So the obstacle is not distance but **attraction**: Paley's basin swallows everything the kicks
  reach.
- Steering would need the search barred from restoring the core, which means an app change (a tabu
  or penalty on the Paley core). The same holds for every Paley(281)+row seed campaign (10–16),
  whose cores are all Paley(281).
