# Searching for R(8,8) ≥ 283

Take 282 points and join every pair with a line: 39,621 lines. Can you colour each line red or blue so that **no eight
points have all 28 lines between them in one colour?**

Nobody knows. Someone who finds such a colouring proves that the Ramsey number R(8,8) is at least 283. The current lower
bound, 282, dates from 1972. This repository is the open log of an attempt to beat it.

![17 points joined in red and blue with no four points joined in one colour](docs/img/paley-17.svg)

*The same puzzle with four points instead of eight. These 17 points have no four joined in a single colour, and with 18
points it is impossible, so R(4,4) = 18. The best colouring known for eight, on 281 points, is built by the same rule.*

## Why anyone cares

Ramsey's theorem says that complete disorder is impossible: any large enough structure contains a perfectly ordered piece.
Ramsey numbers say how large is large enough. They are easy to state and very hard to find. For groups of four the answer
is 18. For groups of five it is still unknown. For groups of eight we only know that it lies between 282 and 1518.

## Where the search stands

**We have not found a colouring on 282 points, and we claim no new bound.** A random colouring has about 6.7 million
one-colour groups of eight. Our best has **24,927**. We need zero.

What we have learned so far:

- **The record cannot simply be extended.** The 281-point record colouring, called Paley(281), cannot be given one more
  point. We split the question into 1,182 cases, and a computer ruled out every one. For all symmetric ways of adding a point there is also an
  independently checked proof. For the general case that proof is still missing. [How we know](experiments/paley-281/README.md)
- **There is a second way up, but it stops at 246.** Starting from a different 204-point colouring, we grew one with
  [246 points](data/k246.txt) and no one-colour group of eight. We know of no larger one that is not a piece of Paley(281).
  [The repair ladder](experiments/ladder-k246/README.md)
- **Many kinds of symmetric colouring are ruled out.** In the main search, 1,641 of 2,674 families at 282–286
  points are excluded by checked proofs, 203 more on a 5% sample, and 830 are open. Around 4.5 million
  families of other kinds are excluded too, and none held a colouring we did not know. [All experiments](experiments/README.md)

We also tested the same kinds of families on *fewer* than 282 points. Among the smaller families, the largest colouring we
found has 196 points, though 4% of the families above that size gave no answer in time. The larger ones, like those still open at 282, are only half answered.

**Right now** we rule out families at 282 through [smaller families inside them](experiments/wave-3/orbit-restriction.md): one short proof can settle several at once. 155 are still open there. See the [live status](STATUS.md) and the [plan](PLAN.md).

## Check it yourself

You need Python 3.8 or newer and nothing else. Each count takes a few seconds.

```
git clone https://github.com/benfff85/ramsey-docs
cd ramsey-docs
python3 scripts/count_k8.py data/k246.txt             # 246 points, none
python3 scripts/count_k8.py data/k282-best-24927.txt  # 282 points, 24,927
python3 scripts/status.py --check                     # status against the ledgers
```

## Where to go next

| You want to… | Read |
|---|---|
| See what is running and how much is ruled out | [Search status](STATUS.md) |
| Understand how the search works, in plain words | [Primer](docs/PRIMER.md), with a [glossary](docs/glossary.md) |
| Check a claim, its exact scope and its proof | [Results and evidence](RESULTS.md) |
| Read the mathematics and methods in full | [Research note](docs/research-note.md) and [references](docs/references.md) |
| Download a colouring | [Colourings and checksums](data/README.md) |
| Know what has been tried, so you don't repeat it | [Closed approaches](docs/closed-approaches.md) |
| Know what comes next | [Plan](PLAN.md) |
| Find any page | [Map](MAP.md) |

## How this is made

One person directs the project and sets its goals, budget and rules. AI agents write the code, run the searches and write
these pages: Anthropic's Claude, and OpenAI's Codex for part of September and December 2026. Everything runs on two Macs at home, plus some
rented machines when they are cheap.

Because the work is automated, nothing is taken on trust:

- **A colouring** counts only after several independent programs recount it.
- **A “no”** counts only when a separate checker has verified the proof. Where we check a random 5% of a family's proofs
  instead, the page says so.
- **A search that ran out of time** proves nothing, and is listed as open.

The solver's source and the proof files are not public. For the largest searches the proofs were deleted once checked, and can be
made again. The colourings, family definitions and
ledgers are. The [admin console](https://github.com/benfff85/ramsey-console) that shows the live state of the search is
open source.

## Licence, citation and contact

[CC BY 4.0](LICENSE): reuse and adapt it with attribution. To cite, use GitHub's “Cite this repository” button or
[CITATION.cff](CITATION.cff), and give the commit or date, because the pages change. Found a mistake, or know a construction
we missed? Please [open an issue](https://github.com/benfff85/ramsey-docs/issues).
