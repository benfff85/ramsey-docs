# Research journal

[Home](../archive/README.md) · [Status](../STATUS.md) · [Plan](../PLAN.md) · [Results](../RESULTS.md)

The working record of the search for R(8,8) ≥ 283. It is written for someone, human or model, who has none of the conversations
behind it. Every claim points to its evidence.

## If you are taking over this work

Read in this order. It takes about an hour.

1. [Status](../STATUS.md) and [Plan](../PLAN.md): what is running, what comes next, and the rules.
2. [Primer](../docs/PRIMER.md) and [Glossary](../docs/glossary.md): how the search works, and the vocabulary.
3. [Closed approaches](../docs/closed-approaches.md): what not to repeat, and why.
4. [Known traps](../docs/known-traps.md): the mistakes that cost the most.
5. [Open questions](06-open-questions.md), then the [topic page](../experiments/README.md) for whatever you pick up.

## The files here

| Page | What it holds |
|---|---|
| [Timeline](01-timeline.md) | The log since December 18, newest day first, and the year in one table. [Earlier entries](01-timeline-to-2026-12-17.md) |
| [Every approach tried](02-approaches.md) | Method, scale, numbers, and why it failed or what it taught |
| [Lessons](03-insights.md) | What is most likely to transfer, grouped by topic |
| [Artifacts](04-artifacts.md) | Record colourings and saved states, with checksums and how to verify them |
| [Tools](05-tools.md) | What each program does, how to run it, and how far to trust it |
| [Open questions](06-open-questions.md) | What is live, what nobody has tried, and what has been answered |

## Conventions

- **Times** are UTC. Dates like “12-07” mean December 7, 2026.
- **Paths** such as `results/…`, `scripts/…` and `docs/…` name files in the private working folder. When a page is public, the path
  is a link.
- **“The owner”** is the person who directs the project.
- **Colouring files:** line 1 is n. Line 2 is the upper triangle row by row (u < v), `1` for red and `0` for blue. Inside the repair engine,
  colour 0 is red and 1 is blue.
- **Counting rule:** a claimed zero is believed only after three or four independent programs recount it ([tools §1](05-tools.md)).
- **“Certified”** means that a separate checker verified the proof. A tree checked on a sample is always “certified (5% sample)”.
- **“Viable” and “dead”:** a ladder state is dead when it holds a conflict that no descent can undo ([lessons §3](03-insights.md)).

## The machines

| Name | What it is |
|---|---|
| **M4** | Mac with an M4 Max, 16 cores. Runs most of the search, and all proof checks that count |
| **M1** | MacBook with 8 cores and a small disk. Runs its own share |
| **Rented** | NVIDIA GB10s and, earlier, desktop Ryzens, by the hour ([what they are worth](../experiments/solver-and-machines/README.md)) |

The working folder is not under version control. It is copied once a day to an external drive, and this repository holds its published
part.
