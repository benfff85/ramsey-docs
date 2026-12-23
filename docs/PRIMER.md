# Primer: how the search works

[Home](../README.md) · [Status](../STATUS.md) · [Glossary](glossary.md) · [Results](../RESULTS.md)

A ten-minute introduction. No Ramsey theory needed. The [glossary](glossary.md) has every term, and explains the names of the families.

## 1. The goal

Put 282 points on a table and join every pair with a line: 39,621 lines. Colour each line red or blue so that **no eight points
have all 28 lines between them in one colour**. Finding one such colouring proves R(8,8) ≥ 283, a new record. A colouring of more than
282 points would do as well, because deleting points keeps the property.

We call such a colouring a **zero**, because it has zero one-colour groups of eight. The best known, Paley(281), has 281 points.

There are 2<sup>39,621</sup> ways to colour the lines, so trying them all is hopeless. And changing one line at a time, looking for
improvements, gets stuck: seven months of that stopped at 24,927 one-colour groups.

## 2. The trick: ask for symmetry

The best Ramsey colourings known are very regular. So we ask for a zero that does not change when the points are moved in some fixed way, such as a turn. Then many
lines *must* share a colour, and there is much less to choose.

![Eight points on a circle: their 28 lines fall into four parts](img/parts.svg)

*Eight points on a circle. If a one-step turn may not change the colouring, then all lines of the same length need the same colour. The
28 lines fall into 4 groups, so there are 2⁴ = 16 colourings instead of 2²⁸.*

- Such a group of lines is a **part**.
- All colourings that share one symmetry form a **family**.

A family with 100 parts still has 2<sup>100</sup> colourings. But a good solver can often settle all of them at once.

## 3. Deciding one family

We give the family to a SAT solver, a program that decides whether a set of yes/no conditions can be met. Each part is one yes/no
choice (red or blue), and every group of eight points gives a condition. One of three things happens:

| Outcome | What we know |
|---|---|
| **A zero is found** | The record falls, once other programs have recounted it |
| **Refuted** | The family contains no zero. The solver writes down its reasoning |
| **Timeout** | Nothing. The family stays open |

Two things make this work:

- **Symmetry breaking.** Many colourings in a family are mirror images of each other. The solver looks at only one of each set. Without
  this it missed Paley(281) for an hour in a small family, and with it found it in 190 seconds.
- **Knowing the solver's limits.** We test it on families that do contain a known zero. With up to 70 parts it finds it in seconds. With 120 or more, it
  missed all nine we tried. So a timeout on a large family is weak evidence that the family is empty.

## 4. When a family is too hard: a case tree

Cut the family into cases by fixing the colours of a few parts. Ten parts give 1,024 cases, each a smaller puzzle. If a case hits its time limit, it is run once more with a
different random seed, and if that fails, it is cut into four. The result is a **case tree**. The family is refuted when every case at the bottom is.

Some trees never seem to end. We set those aside (**parked**), with their state saved.

## 5. Why anyone should believe a “no”

A “no” is much harder to trust than a zero, because there is nothing to look at. So:

- The solver writes a **certificate**: its reasoning, step by step.
- A **separate checker** rebuilds the family from its definition, and verifies every step. It trusts nothing the solver wrote.
- For case trees it also verifies that the cases cover every colouring in the family.

A case tree can have thousands of certificates. Since December 12 we check a random 5% of them, plus the full coverage. Such a tree is
always labelled **certified (5% sample)**. All 91 trees that were sampled and later checked in full passed.

There is one free lunch. If a family leaves some points fixed, deleting one of them gives a smaller family, and a zero would survive that. So refuting the smaller family
refutes the larger. Deleting a whole circle of points works the same way. We call this **restriction**.

## 6. How it fits together

```mermaid
flowchart TD
    A[List every family with a given kind of symmetry] --> B[Solve each whole, with a time limit]
    B -->|refuted| P[Check the proof]
    B -->|zero found| Z[Recount with independent programs]
    B -->|timeout| C[Solve again with a longer limit]
    C -->|refuted| P
    C -->|timeout| T[Cut it into cases]
    T -->|all cases refuted| P
    T -->|stalled| O[Park it: still open]
    P --> L[Enter it in the ledger]
    L --> R[Close larger families by restriction]
```

The [ledgers](../ledgers/README.md) record every result, and the [status page](../STATUS.md) is generated from them.

## 7. What has been searched

| Kinds of symmetry | Result |
|---|---|
| The points are a group, or the cosets in one; circles; finite fields; and others with few parts | [About 4.47 million families ruled out](../experiments/symmetry-screens/README.md) |
| A structure on 141 to 143 points, doubled | [All with a simple rotation ruled out](../experiments/doubled-families/README.md) |
| One rotation turning several circles of *different* sizes at once (“wave 3”) | [Most ruled out, about 1,000 of 2,674 still open](../experiments/wave-3/README.md) |

“Wave 3” was the third batch of a longer list: wave 1 had equal circles, wave 2 added fixed points and swaps.

## 8. What is happening now

The families still open at 282 points are expensive: over 100 hours of a processor core each. But each is made of several circles, and deleting one leaves a smaller family. A zero of the large family would leave
a zero of the small one. So we rule out the small ones instead. One such proof took an hour of a single core and settled ten families at once.
[How it works, and the results](../experiments/wave-3/orbit-restriction.md) · [The plan](../PLAN.md)

## Where to go next

[Results and evidence](../RESULTS.md) lists every claim with its proof. The [research note](research-note.md) has the
mathematics. The [map](../MAP.md) lists every page.
