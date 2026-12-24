# The test below 282 vertices (2026-12-21)

> **Live page** · 2026-12-21 to 2026-12-23 · [Experiments by topic](README.md) · [Home](../README.md)
>
> **In short:** Do wave-3-type families have K8-free colourings on 140-281 vertices, and where do they stop? Census of 60,839 families plus a sample of 3,644 larger ones, finished 12-23. Largest found with up to 100 parts: 196 vertices; 2,048 of 49,206 families above that size had no answer. Controls: the solver misses known Paley colourings at 120+ parts.

**The question.** The open families at 282 are wave-3 families: Z_N on copies of unequal sizes, plus a few fixed points.
Do families of this kind have K8-free colourings at smaller sizes at all, and where do they stop? If they stop well below
282, closing the remaining 282 families one by one is unlikely to be worth its cost. If one turns up near 270–281, it is a
new base to extend. (the owner, 12-21: "When run 7 completes throw all m4 and gb10 compute at the < 282 zeros, add those
families to the console as well, move the m1 to them now".)

A colouring below 282 proves nothing about R(8,8) and stops nothing (plan §10). Each one is recounted independently.

## Two parts, because the solver's reach depends on the number of parts

**Controls first (22:45–23:15Z), on families known to contain a Paley colouring,** 300 CPU-s each, pass settings (CaDiCaL
`sat`, lex 256):

| family | parts | known colouring found? |
|---|---|---|
| Z241, Z257, Z281 with a multiplier of order 4–8 | 30–70 | yes in 5 of 6, each in ≤ 2.2 s; missed z241x1_m177 (60 parts) |
| Z241, Z257, Z281 with multiplier −1 | 120–140 | **no**, 0 of 3 |
| two copies of Z120, Z128, Z140, with and without a fixed point | 240–282 | **no**, 0 of 6 |

- `z281x1_m60` (35 parts) is not a control: its multiplier is a non-residue, so Paley(281) is not in it. It was
  correctly proved empty in 0.4 s.
- The default configuration, and either configuration without lex, also missed the three tried at 60, 120 and 128 parts.
- **So a timeout in a family of 120 parts or more is weak evidence that it has no colouring.** Of the 217 open 282 families, 185 are
  that large (all of them have 102–200 parts), so this also applies to the `sat` passes there: their refutations stand, but "no zeros" in the timeouts
  says little about a rare colouring like Paley's.

**1. The census: every family with at most 100 parts,** 140–281 vertices, 0–2 fixed points: 60,839 families
(`census.tsv` 48,839 on the M4, `census-m1.tsv` 12,000 on the M1), 60 CPU-s each. A pilot of 300 random ones settled 286
(285 empty, 1 colouring, on 185 vertices), at 3.1 CPU-s each on average. The census's timeouts get 300 CPU-s
as `run9`.

**2. A sample of larger families:** 180–281 vertices, in bands of 101–150, 151–224 and 225+ parts, about 12 random
families per size and band, 300 CPU-s (`../zerohunt-20261220/run8`, M4 and GB10s; `run8-m1`, M1, which also has 100
families of 51–100 parts). Colourings found and proofs count. Timeouts do not.

## Order of work

*As it turned out (12-22): the census ran 02:41–06:16Z, then the M4 went back to run7 (families returned by lost GB10s). run9 runs on the GB10s and on any idle
M4 lane (`filler9.py`), and the M1 finished its 900 families and took 2,600 more from run8 during the day, which leaves the M4 144. The M4 started run9 in full at 23:23Z.* The plan was:

`../zerohunt-20261220/run8.sh` took over from `run7.sh` at 23:21Z. When run7 ends on the M4: `zq.json` → run8, so each GB10
moves over as its run7 share runs out; the M4 runs the census, then run9, then run8, with sweeps for any families a lost
box releases; then the 282 trees resume. The M1 started at 22:50Z (`chain8.sh`: run8-m1's 400, its census share, 500
more). Its tree y210_210-70_f2_a209 is parked with its state saved (14.1 CPU-h).

## Files

- `census.py`, `mklist.py`, `test_census.py`: the census. Families are rebuilt from their names.
- `census*.jsonl`: one line per family. `zeros.tsv`: every colouring found, largest first, with its recount
  (`check_zeros.py`: edge orbits by flood fill and a plain clique count, no solver code).
- `sample-checks.tsv`: the random 5% of the census's "none exists" proofs, checked by `scripts/check_perm_cert.py`
  (`check_sample.py`). run8, run8-m1 and run9 follow the same 5% rule (`SAMPLE5`).
- Console: the "Below 282" page.

## Results (finished 12-23 05:43Z)

**Among the 60,839 families tested with at most 100 parts, the largest colouring we found has 196 vertices** (recounted independently). **Above 196 vertices, 2,048 of 49,206 families had no answer
when the time ran out,** so this is an observation, not a proof that colourings stop there. Each family had 60 CPU-seconds, and the 3,426 without an answer had 300 more:

| Vertices | Families | With a K8-free colouring | Refuted by the solver | Timeout | Share with one, of those decided |
|---|---:|---:|---:|---:|---:|
| 140–149 | 1,731 | 908 | 821 | 2 | 52.5% |
| 150–159 | 1,341 | 527 | 802 | 12 | 39.7% |
| 160–169 | 2,084 | 425 | 1,490 | 169 | 22.2% |
| 170–179 | 1,775 | 229 | 1,442 | 104 | 13.7% |
| 180–189 | 2,779 | 89 | 2,412 | 278 | 3.6% |
| 190–199 | 3,050 | 3 | 2,659 | 388 | 0.1% |
| 200–209 | 3,309 | 0 | 3,081 | 228 | 0.0% |
| 210–219 | 3,604 | 0 | 3,279 | 325 | 0.0% |
| 220–229 | 4,411 | 0 | 4,122 | 289 | 0.0% |
| 230–239 | 5,395 | 0 | 5,172 | 223 | 0.0% |
| 240–249 | 5,600 | 0 | 5,336 | 264 | 0.0% |
| 250–259 | 6,052 | 0 | 5,933 | 119 | 0.0% |
| 260–269 | 8,396 | 0 | 8,112 | 284 | 0.0% |
| 270–279 | 8,288 | 0 | 8,115 | 173 | 0.0% |
| 280–281 | 3,024 | 0 | 2,994 | 30 | 0.0% |

- **2,181 have a colouring,** every one recounted. The two largest have 196 vertices: `y168_168-28_a25` (54 parts) and `y98_98-49-49_a67` (84 parts). The next has 190.
- **From 200 vertices up we found none.** The solver refuted 46,144 families there, and 1,935 (4%) had no answer.
- **The retries** settled 538 of the 3,426 (16%): 461 empty and 77 with a colouring, on 145–190 vertices. No retry at 200 or more found one.
- **Cost:** 64 CPU-hours for the first pass, 265 for the retries.

**Larger families are only half answered.** A sample of 3,644, 300 CPU-s each, on 180–281 vertices (175 CPU-hours):

| Parts | Tried | With a colouring | Refuted by the solver | Timeout | Share timed out |
|---|---:|---:|---:|---:|---:|
| 51–100 | 102 | 0 | 95 | 7 | 7% |
| 101–150 | 1,286 | 7 | 679 | 600 | 47% |
| 151–224 | 1,251 | 0 | 415 | 836 | 67% |
| 225 or more | 1,005 | 0 | 416 | 589 | 59% |

- **The seven** have 187, 185, 182, 181 and three times 180 vertices, and 111–144 parts. That is the range where the smaller families run out too.
- **The sample starts at 180 vertices,** so it cannot show how common colourings are below that.

**What this says about 282**
- All 217 open families there have 102–200 parts, so the census does not cover them.
- The sample found no colouring above 187 vertices, but half of the families of that size range timed out, and the controls show that a timeout there says little.
- So the evidence points to “none at 282” without proving it. What is missing is a method that finds a rare colouring in 100–200 parts.

**What “refuted by the solver” means here.** The solver finished the whole family and wrote a proof. A random 5% *of the families* had that proof checked, with no failure. The other 95% rest on the
solver. That is weaker than a family at 282 marked “certified (5% sample)”: there, the split into cases is checked completely, and 5% of the cases of *that family* are checked.

**The controls do not measure the miss rate of the census.** The solver missed all nine known colourings in families of 120 or more parts, and one of six in families of 30–70. It says nothing precise about
the 2,048 above.

**Counts.** `final.py` prints these tables from the raw results. The larger sample has 3,644 families: 3,542 with more than 100 parts, and 102 with 51–100, which the console counts with the small ones.
