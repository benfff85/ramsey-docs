# The delete-and-extend ladder on Paley graphs

> **Finished** · 2026-10-10 to 2026-10-13 · [Paley(281) and its neighbourhood](README.md) · [Home](../../README.md)
>
> **In short:** Delete-and-extend ladder on Paley graphs: Paley(101) has no non-obvious completion for any deleted set up to 7 vertices; Paley(281) rung 2 is out of reach.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

Follows [`2026-10-10-completion-uniqueness.md`](2026-10-10-completion-uniqueness.md) (rung 1 at P281) and
[`2026-10-11-paley-neighbourhood.md`](2026-10-11-neighbourhood.md).

**Rung k.** Delete a k-set S from Paley(p) to get the core C_S. Can C_S plus k+1 new vertices be
coloured with no monochromatic K_(r+1), r = ω(Paley(p))? That would give a (p+1)-vertex colouring,
and so R(r+1, r+1) ≥ p+2.

**Reduction to one new vertex.** A new vertex whose row copies a deleted vertex s recreates
Paley(p) − (S − {s}), which rung k−1 rules out. So every new vertex needs a **non-obvious
completion**: a row ≠ every deleted row with C_S + x mono-K_(r+1)-free.
- If C_S has none, the k+1 outside vertices of any colouring containing C_S all copy deleted rows.
  By pigeonhole two copy the same s, so they are twins over C_S.
- Twins close a mono K_(r+1) whichever colour the edge between them has. That needs s's red and blue
  neighbourhoods in C_S to each hold a K_(r−1), which is checked per S as `twin_ok`.
- So the rung is dead **when no S has a non-obvious completion and twin_ok holds**. In that case no
  mono-K_(r+1)-free colouring of K_(p+1) contains Paley(p) minus any k vertices.

**Symmetry.** z ↦ az + b (a ≠ 0) preserves the question: residue a are automorphisms, and
non-residue a swap the colours, which the both-colour question allows. Every S therefore maps to a set
containing {0,1}. That leaves one class for k = 2, 17 classes for k = 3 at P101, and so on.

## Tools

- **`scripts/delete_extend.py gen|solve P R M OUT [--deleted …] [--cap S]`** writes the full rung
  CNF, with m new rows, their mutual edges, and the "≠ deleted row" constraints. It checks any model
  by rebuilding the graph.
  - `test_delete_extend.py`: an exhaustive m = 1 comparison against a direct graph search for P5,
    P13 and P17 (including 32,768 rows at P17); random m = 2, 3 assignments biased to valid rows; and
    R(3,3) / R(4,4) ground truth: P5 − 2 + 3 and P17 − 2 + 3 must be UNSAT, slack cases SAT and
    verified.
  - Mutation-tested: dropping the clauses through two or more new vertices, letting rows copy a
    deleted vertex, and swapping the colour sign are each caught.
- **`scripts/paley_ladder.py P R K [--jobs N]`** runs rung k over every orbit of deleted k-sets,
  with m = 1 solved in memory (pysat CaDiCaL) and every completion verified on the graph.
  - `test_paley_ladder.py`: the orbit sizes p(p−1)/|stabiliser| sum to C(p, k). Every k-subset,
    solved on its own with `delete_extend.py`, matches its orbit representative. That includes a mixed
    case (P37, r = 4, k = 3: 2 of 7 orbits have completions), checked on the 630 subsets containing 0.
  - Mutation-tested: letting rows copy a deleted vertex, and a miscounted stabiliser, are both caught.

## Results

**Rung 2 (m = 1 and m = 3, deleted {0,1}):**

| p | ω | non-obvious completion of Paley(p) − 2 | remove 2, add 3 |
|---|---|---|---|
| 53 | 5 | yes | **possible**: a verified 54-vertex K6-free colouring (far below R(6,6) ≥ 102, so of no record value) |
| 73, 89 | 5 | none | impossible |
| **101** | 5 | **none** | **impossible** |
| 97, 109 | 6 | **UNKNOWN at 1 h**, plain and with the rung-1 lemmas | UNKNOWN at 1 h |

**Paley(101), the R(6,6) ≥ 102 construction, climbing the ladder:**

| rung k | orbits of deleted k-sets | subsets covered | orbits with a non-obvious completion | rung |
|---|---|---|---|---|
| 2 | 1 | 5,050 | 0 | **dead** |
| 3 | 17 | 166,650 | 0 | **dead** |
| 4 | 417 | 4,082,925 | 0 | **dead** |
| 5 | 7,856 | 79,208,745 | 0 | **dead** (210 s on 10 cores) |
| 6 | 125,676 | 1,267,339,920 | 0 | **dead** (49 min on 11 cores) |
| 7 | 1,703,128 | 17,199,613,200 | 0 | **dead** (2.7 h on 11 cores) |

**So no mono-K6-free colouring of K102 contains Paley(101) minus 7 or fewer vertices.** Any
R(6,6) ≥ 103 witness must lose at least 8 vertices of Paley(101)'s structure. Paley(101) is far more
rigid than Paley(53), whose rung 2 already opens.

## Rung-1 lemmas (`delete_extend.py … --lemmas`)

**The idea.** Put deleted s back beside a non-obvious completion x of C_{s,t}. This is a completion
problem on Paley(p) − t, whose only completion is t's row by rung 1, and x is not that row. So for
either colour c of the edge x–s, a mono K_(r+1) runs through x and s. That gives **4 existence
lemmas**: for each deleted s and colour c, "x is colour-c to some colour-c K_(r−1) inside N_c(s) in
the core". They are encoded with one auxiliary variable per candidate clique.

**Soundness and testing.** The lemmas are implied by rung 1, so they are **sound only where rung 1
is proven** (P13, P17, P29, P37, P53, P73, P89, P97, P101, P109 and P281 all are).
- `RungOneLemmaTest` requires that they keep every genuine non-obvious completion: all 29 at P13,
  and 50 enumerated at P53. It also requires that they really add variables and clauses. A first
  version of the test passed before the flag existed, because the tool ignored the unknown flag.
- Mutation-tested: cliques one size too large, and the other colour's neighbourhood, are both
  caught.

**Effect of the lemmas:** none measurable. P97 and P109 rung 2 (m = 1) were still UNKNOWN at 3,600 s
with them, as without.

## Where this leaves the ladder (2026-10-13)

- **Note on the "dead rung" argument:** it needs no induction. If every completion of C_S is obvious,
  the k+1 outside vertices copy k deleted rows, and pigeonhole plus twin_ok finishes it. Induction
  only justifies excluding obvious rows in the full m = k+1 CNF.
- **Paley(101) (R(6,6)): cheap, and extremely rigid.** Rungs 2–6 are dead for EVERY deleted set
  (up to 17.2 billion 7-sets, rung 7 included). A non-obvious completion has not
  appeared once.
- **ω = 6 (P97, P109): rung 2 is already hard.** It is a single instance, but only z ↦ 1 − z fixes the
  deleted pair. Compare rung 1, where the 280-element multiplier group did the heavy lifting.
- **P281 (ω = 7): rung 2 is out of reach** with these methods. That means 5.7M clauses, 2-fold
  symmetry, and an ω = 6 analogue unresolved at 1 h. Given Paley(101)'s rigidity it would likely be
  dead anyway, so the delete-and-extend route around Paley(281) is unlikely to yield a witness.
