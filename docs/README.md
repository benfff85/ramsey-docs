# Reading guide

[Home](../README.md) · [Map of every page](../MAP.md)

## Pick your route

**Curious, no background.** [Front page](../README.md), then the [primer](PRIMER.md) (ten minutes), then the [live status](../STATUS.md).

**A mathematician checking the claims.** [Results and evidence](../RESULTS.md) for scope and proof level, then the [research note](research-note.md) (its
section 5 lists what could be wrong), the [data](../data/README.md) and the [ledgers](../ledgers/README.md).

**Working on R(8,8) yourself.** [Closed approaches](closed-approaches.md), [known traps](known-traps.md), [open questions](../journal/06-open-questions.md) and [references](references.md).

**Taking over this project.** The [journal's first page](../journal/README.md) has the reading order.

## The guides

| Page | What it is |
|---|---|
| [Primer](PRIMER.md) | How the search works, in plain words |
| [Glossary](glossary.md) | Every term, and how to read a family's name |
| [Research note](research-note.md) | Question, methods, results, limits |
| [Closed approaches](closed-approaches.md) | What not to repeat, and why |
| [Known traps](known-traps.md) | Mistakes that cost us, and how to avoid them |
| [References](references.md) | The literature, and what it means for R(8,8). Reading notes: [October](literature-scan-2026-10-19.md), [December](literature-update-2026-12-07.md) |

## How this repository is organised

| Folder | What it holds |
|---|---|
| Top level | The live pages: front page, [status](../STATUS.md), [results](../RESULTS.md), [plan](../PLAN.md), [map](../MAP.md) |
| [experiments/](../experiments/README.md) | Reports by topic. Each topic's front page has the question and the answer so far |
| [ledgers/](../ledgers/README.md) | Tables of every wave 3 family and case tree, with the evidence for each |
| [data/](../data/README.md) | Colourings, family definitions, checksums |
| [journal/](../journal/README.md) | The working record: log, approaches, lessons, tools, open questions |
| [archive/](../archive/README.md) | Finished programmes and replaced plans |
| [scripts/](../scripts/) | Two small programs: one recounts a colouring, one rebuilds and verifies the status page |

## How to read a page

- **The line under the title** says whether a page is *live*, *reference*, *finished* or *superseded*, and which dates it covers. A finished page is
  kept as it was written, so “running” in it means then.
- **Numbers that change** live in one place, the [status page](../STATUS.md), which is generated from the ledgers.
- **Times** are UTC. Dates like “12-07” mean December 7, 2026.
- **Paths in `code style` that are not links** name files on the research machines, such as logs and proof files. They are not public.

## How it is maintained

The pages are published from a private working folder by a script. It removes private details such as machine names, adds the status lines, builds
the map, and refuses to publish if a link is broken or a count disagrees with the ledgers. In December 2026 the repository was reorganised. The old layout is in the
history up to commit [1e0ae7a](https://github.com/benfff85/ramsey-docs/tree/1e0ae7a):

| Before | Now |
|---|---|
| `results-readmes/results/…` | [experiments/](../experiments/README.md) |
| [`results-readmes/results/ledger/`](../ledgers/README.md) | [ledgers/](../ledgers/README.md) |
| [`docs/2026-12-07-note-r88-draft.md`](research-note.md) | [docs/research-note.md](research-note.md) |
| [`docs/2026-12-18-plan-claude.md`](../archive/plans/2026-12-18-30-day-plan.md) | [PLAN.md](../PLAN.md), and the [full version](../archive/plans/2026-12-18-30-day-plan.md) |
| Dated reports in `docs/` | [experiments/](../experiments/README.md) or [archive/](../archive/README.md) |
| `fleet-era/`, `notes/` | [archive/](../archive/README.md) |
| [`data/MANIFEST.md`](../data/README.md) | [data/README.md](../data/README.md) |

Found a mistake? Please [open an issue](https://github.com/benfff85/ramsey-docs/issues).
