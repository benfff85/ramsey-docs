# Doubled two-graph families

[Experiments](../README.md) · [Results and evidence](../../RESULTS.md) · [References](../../docs/references.md#constructions-near-the-diagonal)

**The question.** In 1987 Mathon doubled a structure on 102 points into a colouring of 204 points, which still gives the best
bound for groups of seven: R(7,7) ≥ 205. Doubling 141 points would give 282. Is there a structure on 141 to 143 points whose double has no
one-colour K8?

**The key fact.** The double is K8-free exactly when a certain 140-point colouring *at every point* has no one-colour K7. So one
check for each kind of point settles a whole colouring of 282 points, which makes these families much cheaper to decide.

**The answer so far.** Not with a simple symmetry. Paused since December 8.

| Points | Symmetry | Result |
|---:|---|---|
| 141, 142, 143 | One rotation of all points, with or without a fixed point | All five families ruled out, every case certified |
| 140 + 1 fixed | Any of the 11 groups of order 140 | All 11 ruled out, certified |
| 141–143 | Two orbits (Z70, Z71, dihedral groups) | Five ruled out, certified; three open |
| 141–143 | Three to five orbits | Open: 210 to 390 free choices each, priced at 242 CPU-hours or more |

**Two theorems narrow it further:**
- No *regular* two-graph exists on 141, 142 or 143 points, so Mathon's own route is closed there
  ([proof](../../docs/literature-update-2026-12-07.md)).
- “Twisted” doubles, which might have been a separate family, [add nothing at 282–286](twisted-doubles.md).

**What we learned.** The solver had left these families open after 28 to 38 hours of whole runs. Cut into 16,384 cases with symmetry
breaking kept in each case, they fell in 0.35 to 9.7 CPU-hours. That result made case trees the main tool in December.

## Reports

| Page | Dates | In short |
|---|---|---|
| [Doubled circulant and semiregular families](doubled-circulants.md) | 2026‑11‑30<br>to 2026‑12‑08 | Exact SAT closures of doubled circulant and semiregular families at 282-286: every one-orbit cyclic family and all 11 groups of order 140 certified empty by 2026-12-08; no K8-free colouring found. |
| [A fast check, and the Kronecker sub-family of Z141](kronecker-check.md) | 2026‑12‑05 | A validated checker for doubled two-graphs. It settled the 2^24-member Kronecker sub-family of the Z141 double: empty, every member with over 3.5 million one-colour K8. The full Z141 family was certified empty on 2026-12-07. |
| [No twisted doubles at 282–286](twisted-doubles.md) | 2026‑12‑07 | Sylow-2 theorem shows twisted doubled two-graph families are empty at 282-286, so untwisted families cover them; twisting first possible at 288. Brute force for n<=8 confirms. |
