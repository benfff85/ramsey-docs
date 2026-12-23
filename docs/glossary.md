# Glossary

[Home](../README.md) · [Primer](PRIMER.md), which explains how these fit together

## The problem

| Term | Meaning |
|---|---|
| **K_n** | n points with every pair joined by a line (the *complete graph*). K282 has 39,621 lines |
| **Vertex, edge** | A point, and a line between two points |
| **Colouring** | Every line made red or blue |
| **One-colour K8** (also *mono K8*, *conflict*) | Eight points whose 28 lines all have the same colour. We want none |
| **K8-free colouring** (also *zero*, *(8,8)-good*, *witness*) | A colouring with no one-colour K8. A zero on 282 points would prove R(8,8) ≥ 283 |
| **R(8,8)** | The smallest n for which every colouring of K_n contains a one-colour K8. Between 282 and 1518 |
| **R(s,t)** | The same with a red K_s or a blue K_t |
| **Paley(281)** (also *P281*, *QR* for its rule) | The best known colouring: number the points 0 to 280 and make a line red when the difference is a square modulo 281 |
| **Paley+1** | Paley(281) with one more point added. Always has one-colour K8s; our best has 24,927 |

## Families

| Term | Meaning |
|---|---|
| **Family** | Every colouring that stays the same under a given symmetry |
| **Part** (also *orbit*, *m* for how many) | A group of lines that the symmetry forces to share a colour. A family with m parts has 2^m colourings |
| **Orbit of points** | Points that the symmetry moves onto each other |
| **Cayley colouring** | The points are the elements of a group, and a line's colour depends only on the “difference” of its ends |
| **Circulant** | A Cayley colouring of a circle: the colour depends on the distance around it |
| **Multiplier** | An extra symmetry of a circulant: multiplying every point by a fixed number |
| **Coset family** | The points are the cosets of a subgroup, moved around by the whole group |
| **Doubled two-graph** (also *Mathon double*) | A colouring of 2N points built from a structure on N points. This is how R(7,7) ≥ 205 was proved |
| **Distance (Toeplitz) colouring** | The colour depends only on \|i − j\|, with no wrap-around |
| **Sub-family** | Part of a family, cut out by asking for more symmetry |
| **Wave 1, 2, 3** | Successive batches of the prescribed-symmetry search. **Wave 3** uses one cyclic symmetry on orbits of *unequal* sizes. Its 2,674 families at 282–286 are the main search |
| **Restriction** | Deleting points that the symmetry fixes, or a whole circle of points that it turns. A zero would survive that, so ruling out the smaller family rules out the larger |
| **Isomorphic families** | The same family under another numbering of the points |

## Solving

| Term | Meaning |
|---|---|
| **SAT solver** | A program that decides whether a set of yes/no conditions can be met. We use CaDiCaL |
| **`perm_sat_up`** | Our solver: CaDiCaL plus code that finds one-colour K8s during the search and adds the matching conditions |
| **Refute** (also *UNSAT*, *complete*, *close*) | Show that a family contains no zero |
| **Timeout** | The time limit came first. Nothing is known |
| **Lex, symmetry breaking** | Skipping colourings that are mirror images of ones already covered |
| **Pass** | One attempt at every family in a list, with the same time limit |
| **`sat` settings** | A CaDiCaL configuration tuned to find solutions. It also refutes some families that the default cannot |
| **Case tree** (also *cube tree*) | A family cut into cases by fixing the colours of a few parts. Hard cases are cut again |
| **Case** (also *cube*, *piece*); **leaf** | One such sub-problem; a case that was refuted |
| **Cap, split, retry** | The time limit per case; cutting a case in four; running it once more with a new seed |
| **Parked tree** | A tree set aside with its state saved, because it was costing too much |
| **CPU-hour (CPU-h), lane** | One processor core busy for an hour; one solver process |

## Proof

| Term | Meaning |
|---|---|
| **Certificate** | The solver's written-out reasoning for a refutation |
| **LRAT, DRAT** | Standard formats for such proofs, checked by a small separate program |
| **Certified** | The proof was checked independently, from the family's definition |
| **Full tree** (`tree-full`) | A case tree in which every case's proof was checked |
| **Certified (5% sample)** (`tree-sample`) | The cases provably cover everything, and a random 5% of their proofs were checked |
| **Control** | A run whose answer is known, to test the method |

## Reading a family's name

| Name | Meaning |
|---|---|
| `y440_220-40-20_f2_a199` | **Wave 3.** Orbits of 220, 40 and 20 points and 2 fixed points, so 282 in all. The rotation has order 440, and there is a multiplier 199. `a1` means no multiplier. [Exact rule](../data/families/README.md) |
| `z282_h4_p95` | **Circulant** on 282 points with a multiplier group of order 4 and 95 parts |
| `c282_1_5_m94` | **Cayley** family on group number 1 of order 282, with 94 parts |
| `g282_s2_6_1_m94` | **Coset** family: 282 cosets of a subgroup of order 2, 94 parts |
| `d141`, `semi142`, `cay140-5` | **Doubled** families on 141, 142 and 140 points |
| `f289_e144_F` | **Field** family on GF(289) |
| `NAME_s3_m40` | A symmetric sub-family of NAME with 40 parts |

## The repair ladder

| Term | Meaning |
|---|---|
| **c204, c202** | Mathon's 204-point colouring and a 202-point piece of it. The ladder grows from these |
| **Rung** | One more point. “Rung 245” means making a K8-free colouring of 245 points |
| **Core, extras** | The starting colouring, and the points added to it |
| **∞ lift** | Adding Mathon's special pair of opposite points |
| **Dead state** | A colouring stuck on a conflict that no cheap change removes |
| **Guard** | A rule that stops the search from completing such a conflict |

## The machines and the project

| Term | Meaning |
|---|---|
| **M4, M1** | The two Macs: an M4 Max with 16 cores, and an M1 with 8 |
| **GB10** | A small NVIDIA computer rented by the hour. Only its processor is used |
| **Fleet** | The distributed local-search program that ran from April to November 2026 |
| **The owner** | The person who directs the project |
| **Claude, Codex** | The AI agents that do the work, from Anthropic and OpenAI |
