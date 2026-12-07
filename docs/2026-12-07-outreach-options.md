# Outreach: possible future emails (recorded 2026-12-07, none sent)

**Status.** Nothing has been sent. the owner's call on 12-07 was to record the option here for now. Each entry gives:
- who the message would go to;
- when it would be most useful;
- what we would ask;
- what we hope to learn;
- what we can offer in return.

Any message would go out under a sender address chosen at the time. Nothing here depends on who sends it.

## 1. Kuznetsov: cyclic (8,8) colourings (the most useful one, any time)

**Who.** The author of "Computational lower limits on small Ramsey numbers" ([arXiv 1505.07186](https://arxiv.org/abs/1505.07186),
2015; code at github.com/ekuznetsov139/ramsey). The paper says his lists of colourings are available on request.

**What his paper reports for (8,8).** K8-free circulants by order:
- 933 at 195, 5,177 at 196, 1,453 at 203 and one at 206;
- **none from 207 to 219**;
- 130 at 220;
- then only Paley(281).

**What we would ask:**
1. **His (8,8) lists,** above all the orders 195–206 and the 130 colourings at 220.
2. **Whether his data include distance (Toeplitz) colourings,** where an edge's colour depends only on |i − j|, as well
   as cyclic ones. His prefix-growth method enumerates these, and none of our screens covers them at 282+
   (`2026-12-07-literature-update.md`).
3. **Whether our circulants at 217 and 218 are known to him.**
   - Our multiplier-group screen found K8-free circulants at both orders (`results/recall-circulants/mult/`, pass 2;
     recounted by independent counters), where his table lists none.
   - They are multiplier-fixed ("degenerate") colourings, which his paper says a neighbourhood search misses.
4. **What he searched above 220 and found empty:** orders, method and time. Has he ever seen a non-Paley (8,8)-good
   colouring between 221 and 281?

**What we hope to learn:**
- **An independent recall test of our circulant screens.** Every colouring in his lists, at orders we screened, should
  appear among our zeros. It would be the strongest check of our tooling: an answer set we did not compute.
- **Whether the 217 and 218 colourings are new.** If they are, they are a small, citable data point for the note.
- **Which searches above 220 we need not repeat.**
- **Any seed near 281.** By plan v5 §11, a non-Paley (8,8)-good circulant on 270–281 vertices would have its one-vertex
  extension tested at once.

**What we can offer:** the public docs (github.com/benfff85/ramsey-docs), the certified screen results at 282–300, and
the 217 and 218 colourings.

**A draft (to adapt when sending):**

> Dear Dr Kuznetsov,
>
> Your 2015 paper on computational lower limits for small Ramsey numbers mentions that the lists of colourings are
> available on request. We are running exact (SAT, with LRAT-certified closures) screens of structured 2-colourings
> for R(8,8) at 282–300 vertices, and would be grateful for your (8,8) cyclic lists, especially at 195–206 and the
> 130 at 220. They would give us an independent completeness check of our circulant screens.
>
> Two questions, if you have a moment:
> - Our multiplier-fixed circulant screen found K8-free circulants on 217 and 218 vertices, where your table lists
>   none. Are these known to you? We can send them.
> - Did your searches above 220 also cover distance (Toeplitz) colourings, and did they ever find a non-Paley
>   (8,8)-good colouring above 220?
>
> Our results so far are public at github.com/benfff85/ramsey-docs.

## 2. Radziszowski: the survey (after the note exists, plan v5 D3, week 4)

**Who.** The maintainer of "Small Ramsey Numbers" (Electronic Journal of Combinatorics, Dynamic Survey DS1; revision
18, 2026).

**What we would send:**
- the draft note: certified negative screens at 282–300, counted per isomorphism class;
- the K246, the largest (8,8)-good graph outside Paley(281) that we know of;
- the 217 and 218 circulants;
- the remark that no nontrivial regular two-graph exists on 141–143 points.

**What we hope to learn:**
- whether any of this is new or worth a line in DS1;
- whether he knows of other unpublished attempts at R(8,8) ≥ 283;
- the right citation for the upper bound 1518. As reported, it appears only in DS1 rev. 18 Table Ib as unpublished
  Angeltveit–McKay work, while Table Ia still prints Mackey's 1870.

He may also advise on, or endorse, an arXiv submission.

## 3. Exoo and Tatarevic: diagonal record-holders (optional, after the note)

**Who.** Authors of the R(5,…) and R(6,…) records by block-circulant search and repair. Tatarevic's 2026 increment
theorem ([arXiv 2608.06531](https://arxiv.org/abs/2608.06531)) adds "connector" vertices by cloning and switching.

**What we would ask:**
- Do they have unpublished attempt data near 282, such as the best mono-K8 counts their near-misses reached?
- Has the clone-and-switch connector been tried on a non-Paley (8,8)-good graph such as our K246?

**What we hope to learn:** whether our near-misses (24,927 mono K8 at 282; the K246) are competitive with what
others have seen, and whether connectors could extend the K246 by a few vertices.

## 4. Lower priority

- **Przybocki, Mackey, Heule and Subercaseaux** ([arXiv 2604.21187](https://arxiv.org/abs/2604.21187), doubly
  saturated Ramsey graphs). They are experts in SAT and cube-and-conquer, and could advise on splitting the hardest
  282 families (plan v5 A3).
- **Kejriwal** (arXiv 2612.04412, "Small Ramsey numbers in Lean", as reported; not yet confirmed on arXiv). It catalogues
  failed cheap experiments; worth checking against our screens first.

## When to revisit

- Kuznetsov: whenever the owner wants. It costs nothing to our runs, and the recall test is worth having before the note.
- The rest: with the draft note, around 01-03 (plan v5 Gate 6).
