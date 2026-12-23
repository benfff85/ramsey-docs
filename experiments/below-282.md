# The test below 282 vertices (2026-12-21)

> **Live page** · 2026-12-21 to 2026-12-22 · [Experiments by topic](README.md) · [Home](../README.md)
>
> **In short:** Do wave-3-type families have K8-free colourings on 140-281 vertices, and where do they stop? Census of 60,839 families plus a sample of larger ones, running. Controls: the solver misses known Paley colourings at 120+ parts.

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

## Results

Running since 12-21 22:50Z. Live counts are on the [status page](../STATUS.md#running-now).

- **12-21 23:37Z: the first colouring,** y148_148-37_a75: 185 vertices, 111 parts, found by the M1 in 14 CPU-seconds and recounted.
- **12-22 06:16Z: the census at 60 CPU-s is done,** 60,839 families of up to 100 parts. Every colouring was recounted.

| Vertices | Families | With a K8-free colouring | Proved to have none | Timeout | Share with one, of those decided |
|---|---:|---:|---:|---:|---:|
| 140–149 | 1,731 | 901 | 815 | 15 | 52.5% |
| 150–159 | 1,341 | 516 | 788 | 37 | 39.6% |
| 160–169 | 2,084 | 407 | 1,457 | 220 | 21.8% |
| 170–179 | 1,775 | 208 | 1,422 | 145 | 12.8% |
| 180–189 | 2,779 | 70 | 2,365 | 344 | 2.9% |
| 190–199 | 3,050 | 2 | 2,583 | 465 | 0.1% |
| 200–209 | 3,309 | 0 | 3,026 | 283 | 0.0% |
| 210–219 | 3,604 | 0 | 3,238 | 366 | 0.0% |
| 220–229 | 4,411 | 0 | 4,071 | 340 | 0.0% |
| 230–239 | 5,395 | 0 | 5,134 | 261 | 0.0% |
| 240–249 | 5,600 | 0 | 5,308 | 292 | 0.0% |
| 250–259 | 6,052 | 0 | 5,919 | 133 | 0.0% |
| 260–269 | 8,396 | 0 | 8,090 | 306 | 0.0% |
| 270–279 | 8,288 | 0 | 8,100 | 188 | 0.0% |
| 280–281 | 3,024 | 0 | 2,993 | 31 | 0.0% |

- **The colourings thin out fast and stop at 196 vertices** (`y168_168-28_a25`, 54 parts, and `y98_98-49-49_a67`, 84 parts). From 200 up, 45,879 families have none and
  2,200 timed out.
- **What it does not show.** Timeouts are still open (300 CPU-s each next, as run9). Families of more than 100 parts, which include all 217 open ones at 282,
  are only sampled (run8), and the solver is weak at finding colourings there.

**The sample of larger families so far** (the M1's share, 12-22 14:00Z, 300 CPU-s each):

| Parts | Tried | With a colouring | Proved to have none | Timeout |
|---|---:|---:|---:|---:|
| 51–100 | 102 | 0 | 95 | 7 |
| 101–150 | 556 | 4 | 293 | 259 |
| 151–224 | 552 | 0 | 182 | 370 |
| 225 or more | 444 | 0 | 177 | 267 |

- **The four:** 187 vertices (`y148_148-37_f2_a75`, 116 parts), 185 (`y148_148-37_a75`, 111), and 180 twice (`y120_120-40-20_a61`, 140 parts, and `_a71`, 115). So the solver can find
  a colouring in a family of 140 parts, when the size is well below 200. These sizes match where the census stops.
- **The retries settle little:** of the first 400 census timeouts given 300 CPU-s, starting with the largest sizes, 31 were proved empty and none held a colouring.
