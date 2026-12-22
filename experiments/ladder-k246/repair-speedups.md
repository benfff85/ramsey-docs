# repair.rs speedups, 2026-12-04 (verified identical)

> **Finished** · 2026-12-04 · [The repair ladder: a K8-free K246](README.md) · [Home](../../README.md)
>
> **In short:** Branch-free compress and a guard index sped up repair.rs 1.09-1.22x with byte-identical output on six recorded oracle runs; deployed to M4 and M1 on 2026-12-04.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

**Profile** (`sample`, 8 s, a live guarded ladder try at n = 247): 65% `count_bits` (the K6 counter), 23%
`Local::row` (relabelling a common neighbourhood into local bits), 2.7% `State::guarded`.

## Changes

1. **`Local::row`:** the per-bit scatter through a 384-entry position table is replaced by a branch-free compress.
   - Hacker's Delight 7-4, 64 bits: `compress_masks` once per word of cand per count call, then `compress` per row.
   - **Identical by construction:** local bit j of row i = the vertices of rank i and j in cand are adjacent. That is
     exactly compress(adj ∩ cand, cand) per word, shifted by the word's first rank.
2. **`State::guarded`:** a per-vertex index of guard sets (`gidx`).
   - **Identical by construction:** a set holding neither u nor v can never forbid uv.

## Verification

- **Brute-force tests (TDD):**
  - `compress_packs_the_masked_bits_in_order`: 20,000 random words against a literal bit loop.
  - `local_rows_are_the_neighbourhood_relabelled_by_rank`: n up to 384, m = 1…128, both the u64 and u128 paths,
    against the adjacency definition.
  - `guarded_matches_the_rule_on_every_edge`: a literal rule over every set, every edge, after flips and after
    `set_guard`.
  - **42/42 in the suite.**
- **Recorded oracle (`runs.sh`):** six fixed runs record the full end line (memo hits and misses included) and an
  md5 of the output file. The oracle binary is the pre-change build (`repair-double`, md5 1e65b5d2). On r1–r4 and
  r6 it is itself byte-identical to production `repair-guard2`.
  - The runs: guarded try 245, unguarded try 245, guarded polish with drift, guarded try 247, double mode k = 6,
    risk chains.
  - **New M4 build** (`repair-guard3`, md5 580be28d): byte-identical on all six.
  - **New M1 build** (`bin/repair-m1-20261204fast`, md5 91d576d9): byte-identical on all six.
- **Mutation tests (the checks have teeth):**
  - **Compress with its last round dropped:** both kernel tests fail and all six runs differ. Bests went 394 → 3,102,
    211 → 2,125, 48 → **45**, 400 → 2,668, 1,838 → **23**, 454 → 3,227. A wrong kernel can report *better* counts.
  - **Index without v's sets:** 3 of 4 guard tests fail, and the guarded runs differ (394 → 277, 400 → 395,
    454 → 468). The unguarded runs stay identical.

## Speed (`timeab.sh`: same input and seed so the work is identical; old and new alternated; engine seconds)

| run | old | compress only | both |
|---|---|---|---|
| r1 guarded try, n = 245 (30k iterations) | 11.7–12.1 s | 11.1 | 10.6–11.3 (**1.09×**) |
| r3 guarded polish + drift, n = 245 | 17.3–17.6 | 15.5–15.6 | 13.8–14.8 (**1.22×**) |
| r4 guarded try, n = 247 (20k iterations) | 7.5–7.6 | 6.9 | 6.5–6.8 (**1.13×**) |

The noise floor (repeats of one binary) is about 1% for compress alone and up to ~5% in the second set.

## Deployed (2026-12-04)

- Slot specs: `repair_bin` → M4 `risk-ab/repair-guard3`, M1 `bin/repair-m1-20261204fast`. New ladder instances use
  it; running ones finish on their old binary.
- Backups: `*.bak-20261204-fast`.

Rerun the check after any kernel change: `./runs.sh NEW_BIN tag && diff oracle.end tag.end && diff oracle.md5 tag.md5`.
