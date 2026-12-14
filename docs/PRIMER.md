# How the R(8,8) search works: a plain-language primer (2026-12-12)

Written at the owner's request ("a doc that details some of the high level stuff like what a family, tree and piece is as
well as naming scheme and index plus what are the waves"). It explains the words, the flow and where things live. The
full record is in `journal/` (written for a future reader); the live plan and log are in `2026-12-07-plan-v5.md`.

## 1. The goal
Put 282 dots on the table and join every pair with a line: 39,621 lines. Colour each line red or blue so that **no 8
dots have all 28 lines between them the same colour**. Such a colouring of 282 dots would prove **R(8,8) ≥ 283**, a new
record. The best known, Paley(281), does it for 281 dots (R(8,8) ≥ 282). A colouring of *more* than 282 dots counts
too: deleting dots keeps the property.

There are about 10^11,927 colourings, so nobody can try them all. The search tries **structured** ones instead.

## 2. The words
**Colourings and families**
- **Zero:** a colouring with zero all-one-colour 8-groups. That is the jackpot. None found at 282+ so far (the only
  zeros ever seen are Paley(281) itself).
- **Family:** every colouring that keeps one symmetry pattern, for example "turning the dots around a circle by one
  step must not change any colour". A family is a much smaller puzzle than the whole problem.
- **Parts:** under the symmetry, the lines fall into groups that must share a colour. The solver chooses one colour
  per part. A family has 9 to about 250 parts (the whole problem would be 39,621). Fewer parts = easier.

**Solving**
- **Solver** (`perm_sat_up`, built on the CaDiCaL SAT solver): it either finds a zero in a family or proves there is
  none. It adds the "no all-one-colour 8-group" rules as it goes.
- **Lex (symmetry breaking):** skips colourings that are just mirror images of ones already covered. It made the
  families of 70–200 parts tractable (12-06).
- **Pass / screen:** a first attempt at every family in a set, with a time limit (30 s to 5 min).
- **Timeout:** the solver hit its time limit before deciding. The family stays open and comes back with more time,
  another method, or a tree. Work inside a timed-out attempt is mostly lost; what was decided is always kept.
- **Closure:** a proof that a family has no zero. The family is crossed off. Almost every family ends this way.

**Trees (for families too hard to decide in one go)**
- **Cube tree:** the family is cut into pieces by fixing the colours of a few parts, like cutting a jigsaw into
  sections. Each piece is its own small puzzle.
- **Piece (cube):** one sub-puzzle, the family with some parts' colours fixed. **Depth** = how many parts are fixed
  (trees start at 10 fixed parts = 1,024 pieces, or 14 = 16,384).
- **Cap:** the time limit per piece (30 s on the M4's runners, 1 h on the M1's big trees).
- **Split:** a piece that hits the cap is cut into 4 smaller pieces (2 more parts fixed), which usually close fast.
- **Leaf:** a piece that closed. When every leaf is closed, the whole family is closed. "6,235 leaves" means the
  family was cut into 6,235 small proven-empty pieces.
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
  - **tree-sample:** a tree where a random 5% of leaf proofs were checked (plus a check that the leaves cover every
    colouring). It counts as **solved**, not certified. This has been the default since 12-12 (the owner), to spend the CPU
    on solving. The certificates are kept (compressed), so a full check can still be done later;
  - **restriction:** a family on 283+ dots that becomes a closed 282-dot family when its extra fixed point is
    removed. It inherits that family's certificate.

## 3. How it fits together (what feeds what)
```
family sets (screens and waves, §4)
  └─ first pass: every family, short limit ──► closed (certified)  or  timeout
        timeouts at 282–286 ──► longer single runs (2 h → 8 h → 24 h, "long282")
                            └─► cube trees (M4 runners, the M1) ──► pieces ──► leaves
                                    parked trees ──► M4 later, or rented Vast machines (results checked at home)
                                    OPEN trees ──► reopener
  closed tree ──► certification (5% sample by default) ──► ledgers ──► family index ──► READMEs + public note
  a closed 282 family ──► restriction closes its 283–284 relatives
```
The **bookkeeping pass** (`results/cube-tree/a3/bookkeep.sh`) runs after every closure. It updates the ledgers,
compresses sample-certified trees' certificates, rebuilds the index, rewrites the counts in the READMEs and the public
note, and publishes to ramsey-docs.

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

## 5. The tracks (plan v5, to 2027-01-05)
- **A, the 282–286 core** (most of the cores): first passes, then the long-run ladder, then cube trees.
- **B, the backlog at 287–300:** first passes are all done (12-12); second passes wait for spare cores (weeks 3–4).
- **N:** the doubled families. **X:** families nobody has screened. **L, the ladder:** a different method (repairing
  colourings dot by dot toward 247+; record K246), kept until 12-20.
- **S:** solver speed. **D:** the ledger and write-up. **E:** operations. **T:** theory.

## 6. Names and the index
- **`results/ledger/family-index.tsv`:** every family (2,879), one row each: dots, parts, status (closed / solved /
  open), certification level, runner state (running, parked, not started), the evidence file, and the name decoded
  in plain English. Open it in a spreadsheet. **`results/ledger/README-family-index.md`** has the counts.
- **Reading a name:**
  - `y168_168-56-56_f2_a83` = Z_168 acting on copies of 168 + 56 + 56 dots, plus 2 fixed points (282 dots),
    multiplier 83;
  - `c282_1_5_m94` = Cayley family on group number 1 of order 282, automorphism class 5, 94 parts;
  - `g282_s2_6_1_m94` = the 282 cosets of an order-2 subgroup in group number 6 of order 564, 94 parts;
  - `z282_h4_p95` = circulant on Z_282 with a multiplier subgroup of order 4;
  - `NAME_s3_m40` = a symmetric sub-family of NAME, 40 parts;
  - `d141`, `semi142`, `cay140-5` = Track N doubled families.
- **Tree directories** are the family name with a runner prefix: `ytree10x-…` (M4 forward runner), `ytree10xr-`
  (reverse), `ytree10xb-` / `ytree10xb1-` (lower-bound runners), `tree14-…` (depth-14 trees, e.g. on the M1).

## 7. Where things live
- **The live plan and its log:** `docs/2026-12-07-plan-v5.md`. **The public note:** `docs/2026-12-07-note-r88-draft.md`
  (published in the ramsey-docs repository with the journal and the READMEs).
- **Ledgers:** `results/ledger/` (cube-tree-closures.tsv = tree-full; cube-tree-sampled.tsv = tree-sample;
  implied-fixedpoint-all.tsv = restriction; the index).
- **The full inventory (private, 12-14):** one SQLite database of every family in every screen.
  - **Size:** 4,580,674 families on 12-14, at 4.0 GB.
  - **Contents:** each family's status, certification and evidence, plus every raw run, every checker verdict and
    every cube tree.
  - **Location:** `/Volumes/crucial-p3-nvme/ramsey-scratch.noindex/inventory/ramsey-families.sqlite`, rebuilt daily by `scripts/build_inventory.py`.
  - It is not in the public repository. Its public subsets are the ledgers and `family-index.tsv`.
- **The M4's tree runners:** `results/cube-tree/a3/` (run.log is the event log; ytrees.tsv the claims and verdicts).
- **Certificates:** the M4's on the external NVMe (`/Volumes/crucial-p3-nvme/ramsey-scratch.noindex/`); the M1's in
  `~/ramsey-sat/lexkit/`.
- **Rented compute (Vast):** `results/vast-trial-20261211/README.md`.
