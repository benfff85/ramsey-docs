# Wave 3 at 282: the 300 s second pass (plan v5 A1b ruling, 2026-12-07)

**What.** The 590 wave-3 families at exactly 282 vertices that were open (timeout) after the 30 s lex first pass in
`../wave3-lex-282/`. They have 102–200 parts. Each gets one lex run at 300 s, fewest parts first. `make.py` built the
6 batches and `included.txt`.

**Why (a ruling against plan v5 §10, which leaves families over 100 parts after their first pass):**
- They are at exactly 282, where a zero would be R(8,8) ≥ 283 at the frontier.
- They are all distinct: wave 3's 282 families have no isomorphic copies (`../../dedupe-282/`).
- The cost is about 49 lane-hours.
- Lex has found zeros only after more than 30 s before: Paley(281) took 190 s in a 70-part family.
- **The cost if wrong:** two lex lanes for about 2 days.

**The run.** The first entry of `results/hunt-queue-lex.txt` (300 s, 2 lanes), through `run-batches.sh` and
`run-sat.sh`: a closure is certified, and timeout certificates are reaped. The chunks go to the NVMe
(`ramsey-scratch.noindex/w3lex282t300/`). It gets lanes as the g288big lanes stop for the isomorphism rebatch. A
watcher reports any zero, failure or REJECTED certificate.
