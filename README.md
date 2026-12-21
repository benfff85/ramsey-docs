# Searching for R(8,8) ≥ 283

Can we colour every edge of a complete graph on **282 vertices** red or blue so that no eight vertices have all their edges the same colour?

**The search remains open.** Our best [282-vertex colouring](data/k282-best-24927.txt) has **24,927 monochromatic copies of K8**. We need zero. The [Paley colouring on 281 vertices](data/paley281.txt) has zero and establishes R(8,8) ≥ 282. This project has established no new bound.

## Start here

| I want to… | Read |
|---|---|
| See progress by graph size and what comes next | [Search status](STATUS.md) |
| See the next decisions and deadlines | [30-day research plan](docs/2026-12-18-plan-claude.md) (December 18 to January 16) |
| Check a claim or download a colouring | [Results and evidence](RESULTS.md) |
| Understand families, pieces and proof checks | [Plain-language primer](docs/PRIMER.md) |
| Follow the methods and arguments in detail | [Research note](docs/2026-12-07-note-r88-draft.md) |
| Find a previous attempt and why it stopped | [Research archive](docs/README.md) |
| See every document on one page, with its status and a one-line summary | [Map of this repository](MAP.md) |

## What we have learned

**Extending Paley.** The search for another completion of Paley(281) minus one vertex returned UNSAT in all 1,182 symmetry-reduced cases. The case split was checked for coverage. The symmetric cases have independently checked DRAT proofs. Independent certification of the unrestricted case remains outstanding.

**Building from a different starting point.** Starting with Mathon’s 204-vertex colouring, a sequence of extensions and repairs reached [246 vertices](data/k246.txt) with no monochromatic K8. We also found [circulant colourings on 217 and 218 vertices](data/MANIFEST.md).

**Searching by symmetry.** A symmetry groups edges that must share a colour. We can sometimes rule out a whole family at once. For harder families we split the search into smaller cases. The [status table](STATUS.md) separates fully checked proofs, consequences of earlier proofs, sampled checks and open work. A negative result applies only to the family and scope tested.

## About this log

This is an independent, AI-assisted project directed by one researcher. It began in 2026 and runs primarily on two Apple silicon Macs. [Rented CPUs](journal/02-approaches.md#december-16-compute-comparison) resume selected searches, and the Macs check the results. A read-only [admin console](https://github.com/benfff85/ramsey-console) (React, Spring Boot and SQLite; GPL-3.0) reads the same ledgers and run logs and shows every family's status, the cube trees and whole-family passes behind it, the machines at work and the compute history. The [literature review](docs/2026-12-07-literature-update.md) gives the historical bounds and their sources.

The public repository contains [colourings and checksums](data/MANIFEST.md), [family definitions with their generator](data/families/README.md), [selected ledgers](results-readmes/results/ledger/README.md), and [experiment reports](results-readmes/results/). The full run inventory, solver source and raw proof files remain private. Paths marked local, including `results/…`, `~/…` and `$RAMSEY_SCRATCH/…`, identify files on the research machines.

[CC BY 4.0](LICENSE) permits reuse and adaptation with attribution.
