# The local-search fleet, April to October 2026

[Home](../../README.md) · [Archive](../README.md) · [Closed approaches](../../docs/closed-approaches.md)

**What it was.** A distributed program (Java middleware, MySQL, Redis and up to 22 Rust workers, some on a GPU) that held one
282-vertex colouring and tried every change of one or two lines, about 392 million per step. It took the best one and
repeated, millions of times.

**What it achieved.** It lowered the number of one-colour K8 from 817,828 to 25,439. The best colouring we have, 24,927, came
later from a small symmetric search, and a two-day fleet run from it found nothing lower.

**Why it stopped.** Every record it set still contained Paley(281) unchanged, and only the added vertex moved. In October we
found that Paley(281) minus a vertex has no other completion, so a search that keeps that core cannot reach zero.
The fleet has been paused since. The work moved to [exact methods](../../experiments/README.md).

| Page | What it holds |
|---|---|
| [Search history](search-history.md) | **Start here.** Every record, every kind of move and construction tried, and a do-not-repeat list |
| [The frozen Paley core](frozen-paley-core-investigation.md) | How we noticed that only one vertex was ever being searched |
| [Looking for a different 281-vertex base](structurally-new-base-investigation.md) | Other algebraic colourings, all far worse than Paley(281) |
| [Paley(281) as a starting point](paley-graph-investigation.md) | Why it is the record construction |
| [Annealing, tabu and variable-depth search](retired-trajectory-methods.md) | Three classic methods, no improvement |
| [The seed queue of the multi-seed programme](multi-seed-queue.md) | Seven different starting points, same floor |
| [Fleet performance](engine-performance.md) | How throughput grew about 15 times, and which ideas failed |
| [Bottleneck review](post-hoist-bottleneck-review.md) | The full measurement notebook behind that page (1,800 lines) |
| [The exhaustive worker](exhaustive-worker.md) | How one worker lists and evaluates changes |
| [Fleet table and API](fleet-abstraction-plan.md) | Specification; the application's source code refers to it |
| [Disk cleanup](disk-cleanup-2026-09-09.md) | One incident; the database documentation refers to it |

The application's source is in four public repositories: [middleware](https://github.com/benfff85/ramsey-mw),
[queue manager](https://github.com/benfff85/ramsey-queue-manager), [worker](https://github.com/benfff85/ramsey-worker-rust)
and [dashboard](https://github.com/benfff85/ramsey-ui).
