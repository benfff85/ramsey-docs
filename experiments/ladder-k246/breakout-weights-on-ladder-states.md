# Breakout weights on ordinary ladder states, core frozen (plan v3 B1 + B2, 2026-11-30)

> **Finished** · 2026-11-30 · [The repair ladder: a K8-free K246](README.md) · [Home](../../README.md)
>
> **In short:** Breakout-weight search (symcw) on ordinary ladder states: no transfer. It ends 2-3x higher than repair's tries from the same starts, e.g. 341 versus 173, and stalls where deep descent reaches 0.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

`../gspace/sym/symcw.c` is the orbit-family breakout engine. `mkinput.py` feeds it an ordinary ladder state:
- the doubled core (anti-twin pairs, row distance ≥ 200) is frozen;
- every edge with a non-core endpoint is its own part, about 9,600 of them at n = 245.

`copystart.py` rebuilds a ladder try's start (the seed plus a copy of `copy_of` with the edge to it in `join`'s
colour) from `ladder/<slot>/ladder.jsonl`.

## Results

| test | start | plain symc | weighted symcw | repair (reference) |
|---|---|---|---|---|
| E1-29 polish-chain end (rung 245, n244-u lineage) | 26 | 26 after 1,800 s | 26 after 1,800 s (100 breakouts) | the ladder's own polish chain ended here |
| st246-37 (n244 + ∞ pair) calibration | 37 | — | **25** (37 → 25 in 4 s, then flat to 1,800 s; 79 breakouts) | deep descent: **0** in 4,463 s (K246) |
| fresh tries, 900 s (`tries.sh`; D2-35 t0, E1-29 t5, D2-33 t3) | 1,427 / 1,616 / 2,473 | — | **341 / 128 / 367** (~450 steps each, nice 20) | **173 / 47 / 234** (~1M iterations each) |

**Conclusion (04:05Z): no transfer.** On ordinary ladder states symcw loses everywhere.
- It ends 2–3× higher than repair's tries from the same starts (the starts match the ladder's recorded counts
  exactly).
- It cannot move polished ends, and stalls where deep descent reaches 0.
- Its per-step cost is the problem: an exhaustive weighted evaluation of every candidate edge, against repair's
  sampled, memoised, capped deltas.
- The 3× breakout win holds on orbit families, where each move flips a whole orbit and candidates are few. For the
  main route, B2 would have to live inside repair.rs's own loop, as per-conflict weights in its SA acceptance. That
  is a larger change and needs its own A/B. The second batch (D2-33 t5, t8) was stopped as unnecessary.
