# How the R(8,8) search works

[Current status](../STATUS.md) · [Results and evidence](../RESULTS.md) · [Archive](README.md)

A **family** is a set of colourings. A **run** is one attempt to search a family. A **name** identifies an input.
Two names can describe the same mathematical family, and one family may need several runs. A relabelling
preserves the answer if it carries every group of edges to a corresponding group in the other input.

## 1. The goal
Put 282 dots on the table and join every pair with a line: 39,621 lines. Colour each line red or blue so that **no 8
dots have all 28 lines between them the same colour**. Such a colouring of 282 dots would prove **R(8,8) ≥ 283**, a new
record. The best known, Paley(281), does it for 281 dots (R(8,8) ≥ 282). A colouring of *more* than 282 dots counts
too: deleting dots keeps the property.

There are 2<sup>39,621</sup> possible colourings, so nobody can try them all. The search tries **structured** ones instead.

## 2. The words
**Colourings and families**
- **Zero** means a colouring with no monochromatic K8. We have found none on 282 or more vertices.
  Smaller examples include Paley(281), the 246-vertex construction and circulants on 217 and 218 vertices.
- **Family:** every colouring that keeps one symmetry pattern, for example "turning the dots around a circle by one
  step must not change any colour". A family is a much smaller puzzle than the whole problem.
- **Parts:** under the symmetry, the lines fall into groups that must share a colour. The solver chooses one colour
  per part. Some field families have just two parts. With no symmetry, all 39,621 edges vary independently.

**Solving**
- **Solver** (`perm_sat_up`, built on the CaDiCaL SAT solver): it searches for a zero until it finds one, rules out every possibility or reaches a limit. It adds the "no all-one-colour 8-group" rules as it goes.
- **Lex (symmetry breaking):** skips colourings that are just mirror images of ones already covered. It made the
  families of 70–200 parts tractable (12-06).
- **Pass / screen:** a first attempt at every family in a set, with a time limit (30 s to 5 min).
- **Timeout:** the solver hit its time limit before deciding, so we learn nothing for certain. The family stays open and comes back with more time,
  another method, or a tree. Work inside a timed-out attempt is mostly lost; what was decided is always kept.
- **Closure:** a proof that a family has no zero. A timeout is not one: with 120 or more parts the solver can miss a zero
  that is known to be there (2026-12-21, `results/below282-20261221/`).

**Trees (for families too hard to decide in one go)**
- **Cube tree:** the family is cut into pieces by fixing the colours of a few parts, like cutting a jigsaw into
  sections. Each piece is its own small puzzle.
- **Piece (cube):** one sub-puzzle, the family with some parts' colours fixed. **Depth** = how many parts are fixed
  (trees start at 10 fixed parts = 1,024 pieces, or 14 = 16,384).
- **Cap:** the time limit per piece (30 s on the M4's runners, 1 h on the M1's big trees).
- **Split:** a piece that hits the cap is cut into 4 smaller pieces (2 more parts fixed), which usually close fast.
- **Leaf** means a final piece of a tree. A finished search needs a coverage check and a proof check for every
  leaf before the family can count as fully certified.
- **Budget / parked:** a tree on the M4 gets 12 CPU-hours. Past that it is **parked** with its state saved, to finish
  later (on the M4 or on rented Vast machines).
  - **Since 12-13 it is parked earlier** if its pending pieces alone could not finish inside the budget. A tree
    estimated to be 3 CPU-hours or less from done gets one extension instead.
  - Parked trees resume in order of their estimated CPU left, cheapest first. The estimate comes from how often the
    pieces at the tree's frontier still split; see "An evidence-based budget" in `results/cube-tree/README.md`.
- **OPEN tree:** some pieces cannot be closed even at the maximum depth. The **reopener** retries them with a 15-min
  cap, then with the solver's other configuration ("sat"), which closed two such trees that the default could not.

**Proof**
- **Certificate:** the solver's written-out reasoning for a "no", checked step by step by a separate, simple program
  that trusts none of our code. It guards against a solver bug, a bookkeeping slip or bad hardware wrongly crossing
  off the family that holds the record. A zero needs no certificate: it is checked directly by counting.
- **Certification levels** (each family's level is in the index, §6):
  - **certified:** the whole family refuted in one run, proof checked;
  - **tree-full:** a tree where every leaf's proof was checked;
  - **certified (5% sample)**, `tree-sample` in the ledger: a tree where a random 5% of leaf proofs were checked, plus a
    complete check that the leaves cover every colouring. We always write the caveat, and the ledger keeps these on their
    own line (status `solved`). Sampling became the default on 2026-12-12. All 91 sampled trees that were later checked
    in full passed, so no more full checks are planned (2026-12-21).
  - **restriction:** deleting fixed vertices takes every candidate into a smaller certified family. A zero would
    survive deletion, so the smaller proof excludes the larger family too.

## 3. How it fits together (what feeds what)
```
family sets (screens and waves, §4)
  └─ first pass: every family, short limit ──► closed (certified)  or  timeout
        timeouts at 282–286 ──► longer single runs (2 h → 8 h → 24 h, "long282")
                            └─► cube trees (M4 runners, the M1) ──► pieces ──► leaves
                                    parked trees ──► M4 later, or rented Vast machines (results checked at home)
                                    OPEN trees ──► reopener
  finished tree ──► full or sampled proof check ──► ledgers ──► family index
  a closed 282 family ──► restriction closes its 283–284 relatives
```
During unattended runs, **local bookkeeping** refreshes the ledgers and family index every six hours.
The private SQLite inventory rebuilds daily from raw runs, checker verdicts, trees and the ledgers.
Publication happens separately. The [public status page](../STATUS.md) uses the timestamp of its published index.
A newer ledger may include results that the last SQLite rebuild has yet to incorporate.

## 4. The family sets and the waves
All of these are "prescribed symmetry" families. Sizes and results are from the dated docs named.
- **Circulants** (`z…`): dots on a circle (Z_n), colour depends on the distance, plus a multiplier symmetry; n =
  282–300 (`results/recall-circulants/mult/`). Mostly closed by 12-06.
- **Cayley screen** (10-13, `2026-10-13-cayley-screen.md`): every group of order 282–300, up to 26 parts. No zero.
- **The prescribed-automorphism screen** (10-26, `2026-10-26-prescribed-automorphism-screen.md`): the symmetry group
  does not move every dot to every other dot. It ran in waves:
  - **wave 1:** r equal copies of a circle Z_q, plus fixed points, with a cyclic multiplier. No zeros.
  - **wave 2:** wave 1 plus (A) 1–4 fixed points beside the copies, (B) non-cyclic multiplier groups, and (C) a swap
    that exchanges copies in pairs. No zeros.
  - **wave 3:** one cycle Z_N acting on copies of **unequal** sizes (the `y…` names). With ≤ 100 parts: 28,221
    families, 27,979 certified at 60 s, 242 timeouts. **The 2,674 at 282–286 with 101–224 parts are today's main
    work ("wave 3 at 282–286").** The same construction at 287–300 is `wave3-lex-287` (Track B).
  - **sub-families** (`…_s3_m40`): symmetric sub-families of timed-out parents; 1.18 million records; the only zeros
    were Paley(281).
- **Cayley families to 80 parts** (`c…`) and **coset families** (`g…`; order 288 alone has 816,067 sub-families). Their
  lex reruns finished on 12-12 with no zero (Track B).
- **long282:** the Cayley and coset families at 282–286 (≤ 100 parts) that stayed open, given 2–24 h runs (48
  families, 14 after removing isomorphic copies).
- **Track N:** doubled two-graph families (`d141`, `semi142`, `cay140-…`): a 141–143-dot construction doubled.
- **X1:** SL(2,q) spaces, families nobody had screened (`results/sl2/`).

## 5. The tracks (plan v5, through 2026-12-17)

From December 18 the [30-day plan](2026-12-18-plan-claude.md) replaces these tracks: A (the 282 search and its parked
trees), P (the parked-tree engine), C (certification), Z (Toeplitz colourings), L (the ladder, retired on the M4),
R (rented burst), D (docs) and E (operations). On December 21 it was revised: after the last whole-family pass every
machine tests whether these families have zeros **below** 282 vertices, and where they stop. The v5 tracks below remain
the record.

- **A, the 282–286 core** (most of the cores): first passes, then the long-run ladder, then cube trees.
- **B, the backlog at 287–300:** first passes are all done (12-12); second passes wait for spare cores (weeks 3–4).
- **N:** the doubled families. **X:** families nobody has screened. **L, the ladder:** a different method (repairing
  colourings dot by dot toward 247+; record K246), kept until 12-20.
- **S:** solver speed. **D:** the ledger and write-up. **E:** operations. **T:** theory.

## 6. Names and the index
- The [public family index](../results-readmes/results/ledger/family-index.tsv) covers wave 3 at 282–286 plus
  selected ledger and tree families. Each row gives the name, order, parts, status, certification, runner and
  evidence path. The [index guide](../results-readmes/results/ledger/README-family-index.md) explains the columns.
  The [inventory audit](../results-readmes/results/inventory-audit-20261214/README.md) shows why matching names alone can miss a proof.
- **Reading a name:**
  - `y440_220-40-20_f2_a199` (wave 3) = 282 dots in orbits of 220, 40 and 20 (dots 0–219, 220–259, 260–279, in the
    order listed) plus 2 fixed points (`f2`: dots 280, 281). The group is generated by the rotation x → x + 1 inside
    every orbit, of order 440 = lcm(220, 40, 20) (the number after `y`), and the multiplier x → 199·x reduced mod each
    orbit's size, which is part of the group (`a1` = no multiplier). The family is every colouring constant on the
    group's 135 edge orbits (its parts). Exact rule, generator files and a rebuild-and-check script:
    [data/families](../data/families/README.md);
  - `c282_1_5_m94` = Cayley family on group number 1 of order 282, automorphism class 5, 94 parts;
  - `g282_s2_6_1_m94` = the 282 cosets of an order-2 subgroup in group number 6 of order 564, 94 parts;
  - `z282_h4_p95` = circulant on Z_282 with a multiplier subgroup of order 4;
  - `NAME_s3_m40` = a symmetric sub-family of NAME, 40 parts;
  - `d141`, `semi142`, `cay140-5` = Track N doubled families.
- **Tree directories** are the family name with a runner prefix: `ytree10x-…` (M4 forward runner), `ytree10xr-`
  (reverse), `ytree10xb-` / `ytree10xb1-` (lower-bound runners), `tree14-…` (depth-14 trees, e.g. on the M1).

## 7. Where to look next

- [Research note](2026-12-07-note-r88-draft.md) and [active plan](2026-12-18-plan-claude.md) (earlier: [plan v5](2026-12-07-plan-v5.md))
- [Ledger guide](../results-readmes/results/ledger/README.md) and [colouring files](../data/MANIFEST.md)
- [Unattended runbook](../results-readmes/results/cube-tree/a3/README-unattended.md) and [cube-tree methods](../results-readmes/results/cube-tree/README.md)

The full inventory is private. Its 14 December snapshot included 4,580,674 names. The inventory counts input names,
which can include controls and relabelled benchmarks. The public ledgers cover a smaller set. Raw proof files stay
on the research machines.
