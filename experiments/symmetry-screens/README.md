# Symmetry screens (October to December 2026)

[Experiments](../README.md) · [Results and evidence](../../RESULTS.md) · [References](../../docs/references.md)

**The question.** Good Ramsey colourings near the record tend to be very symmetric. Is there a K8-free colouring of 282 or more
points among the symmetric ones? For each kind of symmetry we listed every case we could, and let a solver decide each family
completely.

**The answer.** About 4.47 million families are ruled out, each with a checked proof, and about 110,000 ran out of time. The only
K8-free colouring that came back near this size was Paley(281) itself, in control runs, which shows the method can find one.

| Kind of symmetry | Points | Families | Ruled out | Open |
|---|---|---:|---:|---:|
| [Cayley, few parts](2026-10-13-cayley-screen.md): every group of order 282–300, at most 26 parts | 282–300 | 22.8 billion colourings, tried one by one | all | 0 |
| [Cayley, orders 301–400](cayley-301-400.md), up to 100 parts | 301–400 | 729,051 | 716,126 | 12,925 |
| [Prescribed symmetry](2026-10-26-prescribed-automorphisms.md): several equal circles, and symmetric sub-families of every timeout | 282–300 | 1,717,584 sub-families | 1,701,659 | 15,925 |
| [Cayley timeouts, rerun](cayley-lex-rerun.md) with symmetry breaking | 281–300 | 29,074 | 10,988 | 18,086 |
| [Coset actions](coset-families.md) | 282–300 | 4,304 | 2,841 | 1,463, of which [288 more](coset-lex-rerun.md) closed later |
| Coset actions on 288 points ([same report](coset-families.md)) | 288 | 816,067 sub-families | 811,934 | 4,133 |
| [Primitive groups](primitive-groups.md) | 282–400 | 448 | 445 | 3 |
| [Almost simple groups](almost-simple-groups.md) | 282–400 | 382 | 379 | 3 |
| [Circulants with a multiplier](multiplier-circulants.md) | 282–300 | 187 | 161 | 26 |
| [Finite fields](field-families.md) | 283–512 | 54 | 50 | 4 |
| [SL(2,q) spaces](sl2-spaces.md) | 288–360 | 4 | 4 | 0 |

A family can appear in more than one row, for example as a timeout first and in a rerun later.

## Also here

- **A theorem that needs no computer:** a K8-free colouring of 282 points has [no symmetry of prime order 97 or 149–241](automorphism-theorem.md).
- **A by-product:** K8-free circulants on [217 and 218 points](multiplier-circulants.md), sizes where the published tables have none.
- **Someone else's open cases settled:** each of [Kejriwal's 346 undecided graphs](kejriwal-undecided-graphs.md) contains a one-colour K8.

## What we learned

- **Symmetry breaking decides whether colourings are found at all.** Without it the solver missed Paley(281) for an hour in a
  family where it then took 190 seconds.
- **Control runs are essential.** Splitting a family into cases [did not find](cube-hunt.md) a colouring known to be there, while
  symmetric sub-families [did](paley-control.md).
- **Symmetric colourings die out early.** Apart from Paley(281), the largest cyclic ones anyone knows have 220 points.

## Reports

| Page | Dates | In short |
|---|---|---|
| [First lazy SAT attempt on Cayley colourings](2026-10-13-cayley-lazy-sat.md) | 2026‑10‑13 | Lazy SAT for Cayley colourings failed calibration: Z281 at k=8 did not converge in 10 minutes, though a solution exists. Naive lazy SAT does not scale to k=8. |
| [Cayley screen: groups of order 281–300](2026-10-13-cayley-screen.md) | 2026‑10‑13<br>to 2026‑10‑26 | Exact screen of order 281-300 Cayley colourings with automorphisms of at most 26 orbits: 22.8B unions, no K8-free colouring except Paley(281); non-cyclic extension also empty. |
| [Prescribed-automorphism screen: full notebook](2026-10-26-prescribed-automorphisms.md) | 2026‑10‑26<br>to 2026‑11‑18 | Exact SAT and enumeration screen of symmetric colourings for a mono-K8-free graph on 282+ vertices. Thousands of families certified; no zero beyond Paley(281) at order 281. Last entry 2026-11-18. |
| [Almost simple groups of degree 282–400](almost-simple-groups.md) | 2026‑11‑11 | 382 imprimitive almost simple group families of degree 282-400 screened: 379 complete and certified, 0 zeros. Three timed out at 60 s. |
| [Symmetries a K8-free K282 cannot have](automorphism-theorem.md) | 2026‑11‑11 | From published Ramsey bounds alone, a K8-free colouring of K282 has no automorphism of prime order 97 or 149-241, and no module of size 28-247. Primes 251-281 remain open. |
| [Coset-action families at 282–300](coset-families.md) | 2026‑11‑11<br>to 2026‑12‑06 | Coset-action families at degrees 282-300 run through exact SAT: 2,841 of 4,304 small families certified, zero zeros. Later degree-288 and sub-family runs certify hundreds of thousands more, all zero zeros. |
| [Control: a sub-family pass finds Paley(281)](paley-control.md) | 2026‑11‑11 | Sub-family pass recovered Paley(281) zeros from parent c281_1_53_m70, which four timed-out full runs missed. Verified 0 mono K8; a control, not a K282 colouring. |
| [Probes behind the November plan](plan-probes-2026-11-11.md) | 2026‑11‑11 | One-off probes behind the 11-11 thirty-day plan: seed softness for Paley and Mathon, a K8-free order-170 circulant, primitive group lists, and Kuznetsov's K342 source. |
| [Primitive groups of degree 282–400](primitive-groups.md) | 2026‑11‑11 | 448 primitive-group colouring families of K282 to K400: 445 complete, 0 zeros, 3 affine timeouts. No non-affine group gives a K8-free colouring. |
| [Circulants with a multiplier symmetry, 171–300](multiplier-circulants.md) | 2026‑11‑12<br>to 2026‑12‑14 | Multiplier-group circulants at orders 171-300: zeros only up to 218 plus Paley at 241, 257, 281; at 282-300, 161 of 187 families certified with no zero. |
| [Case splitting, bulk run on coset timeouts](cube-bulk.md) | 2026‑11‑15<br>to 2026‑12‑05 | Fifth-pass coset timeouts split into 2^6 colour cases and certified by cases. By 2026-11-19, 124 of 530 were settled with zero zeros. Two field families stopped 12-05 as too hard. |
| [Case splitting, pilot](cube-pilot.md) | 2026‑11‑15<br>to 2026‑12‑17 | Splitting timed-out families into 2^6 colour cases: 3 of 5 hour-long timeouts certified by 64 cases, with two controls. No zeros. Splitting saved work on one control and cost 1.2x on the other. |
| [Cayley families of orders 301–400](cayley-301-400.md) | 2026‑11‑20<br>to 2026‑11‑25 | 729,051 families of up to 100 parts, one 60 s attempt each: 716,126 certified empty, 12,925 timeouts, no zeros. 347 solver hours. Why they were easy, and which evidence is kept. |
| [Case splitting, control: does it find hidden zeros?](cube-hunt.md) | 2026‑11‑20 | Control test on c281_1_53_m70: splitting into 64 cases did not find Paley(281). Both candidate cases timed out at 300 s with no zero. Symmetric sub-families find it instead. |
| [The six open field families, solved again](field-families.md) | 2026‑12‑04<br>to 2026‑12‑05 | Re-solve of six open field families: the GF(7³) pair is certified zero-free. The Z17² and Z19² families stay open after 4 h runs, sub-families and a cube split. |
| [Two quick checks: Cayley sum graphs and K7 counts](quick-checks.md) | 2026‑12‑05 | Two dropped ideas: Cayley sum graphs carry 0.7-3.4M mono K8, 30-140 times worse than Paley+1, and mono-K7 counts do not predict where ladders stall. |
| [Cayley timeouts rerun with symmetry breaking](cayley-lex-rerun.md) | 2026‑12‑06<br>to 2026‑12‑12 | Lex rerun of 29,074 Cayley families: 10,988 certified, 18,086 timed out at 120 s. No zeros at 282-300; the Paley(281) positive control was recovered, and 18 timeouts at 282-286 moved to long282. |
| [Exact circulant search near 282](circulants-near-282.md) | 2026‑12‑06 | Exact circulant search at 282-286: full Z281 family timed out after 6 h, but lex on a 70-part sub-family found Paley(281) in 190 s; full families judged out of reach. |
| [Coset timeouts rerun with symmetry breaking](coset-lex-rerun.md) | 2026‑12‑06 | Lex-symmetry rerun of 1,249 open coset timeouts at 47-100 parts, 120 s each: 288 certified, 961 timeouts, 0 zeros. The 60 timeouts at 282-286 moved to long282. |
| [SL(2,q) homogeneous spaces](sl2-spaces.md) | 2026‑12‑06<br>to 2026‑12‑07 | SL(2,q) homogeneous-space families at k=8 (q=17, 19, 31, 41; 288-360 vertices): all four closed with zero colourings and all certified. Brute-force controls pass. |
| [Removing copies from the 288-vertex backlog (stopped)](dedupe-288.md) | 2026‑12‑07 | Dedupe of about 42,000 backlog families ran 6.6 h on 5 workers, then was stopped with no saved output. Rebatch script never run; retry needs bounded per-group comparisons. |
| [Kejriwal’s 346 undecided graphs settled](kejriwal-undecided-graphs.md) | 2026‑12‑07 | All 346 undecided graphs of order 282 or more contain an explicit monochromatic K8, verified by our own code. None is (8,8)-good, so they do not prove R(8,8) >= 283. |
