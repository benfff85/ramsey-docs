# Two-graph (doubled) families by descendant checks (plan v4, Track N)

> **Finished** · 2026-12-05 · [Doubled two-graph families](README.md) · [Home](../../README.md)
>
> **In short:** A validated checker for doubled two-graphs. It settled the 2^24-member Kronecker sub-family of the Z141 double: empty, every member with over 3.5 million one-colour K8. The full Z141 family was certified empty on 2026-12-07.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

**The criterion** ([`../../docs/journal/03-insights.md`](../../journal/03-insights.md) §8): for a graph A on N points, the double D(A) = (A Ā; Ā A)
on 2N vertices is (k,k)-good iff every descendant of A's two-graph is (k−1,k−1)-good. For a circulant A on Z_N all
descendants are isomorphic to D0 on Z_N∖{0}, with D0(x,y) = s(x−y) ⊕ s(x) ⊕ s(y). So
**mono K_k(D) = 2·N·c0 / k**, where c0 counts the (k−1)-cliques plus (k−1)-cocliques of D0.

A zero here at N = 141 (D on 282 vertices) proves R(8,8) ≥ 283.

## The checker: `tgcheck.c` (2026-12-05)

- **Build:** `cc -O3 -march=native -o tgcheck tgcheck.c`.
- **Usage:** `count`, `double`, `rand` and `kron` modes, described in the file header.

**Validation.** `val/oracle.sh N K SEED` writes a random symmetric s and compares tgcheck's prediction 2·N·c0/K with
the worker crate's `clique_census`, which counts mono K_K directly on the explicit 2N-vertex double. The two share
no code.

| N | K | seed | predicted | clique_census |
|---|---|---|---|---|
| 31 | 6 | 1 | 3,410 | 3,410 |
| 31 | 6 | 2 | 5,518 | 5,518 |
| 37 | 6 | 3 | 11,026 | 11,026 |
| 41 | 6 | 4 | 47,396 | 47,396 |
| 41 | 5 | 5 | 54,776 | 54,776 |
| 61 | 6 | 6 | 250,466 | 250,466 |
| **141** | **8** | 7 | **45,420,048** | **45,420,048** (282 vertices) |

**Mutation test.** `TG_MUTATE=1` drops the s(y) term of D0. The comparison then fails: 2,604 against 3,410 (N = 31),
and 75,945.7 against 47,396 (N = 41; not even an integer).

## Result 1: the Kronecker sub-family of d141 is empty (N1b)

- **The family:** write Z141 = Z47 × Z3.
  - Off the axes, s(d) = 1 iff χ47(d mod 47)·χ3(d mod 3) = +1.
  - On the Z47 axis, s is a free symmetric circulant f (23 bits).
  - On the Z3 axis, s is one bit ε.
  - That makes 2^24 two-graphs, all inside the d141 family (Z141, 71 bits), which was still open then.
- **Symmetries used:**
  - A multiplier u with u ≡ g (mod 47), g = 5 a primitive root, and u ≡ 2 (mod 3) keeps the off-axis part and
    rotates f. So f is taken up to rotation: 364,724 necklaces.
  - Complementing all of s complements D, which keeps its goodness. Together with u = 95, which complements only the
    off-axis part, this maps (f, ε) to (¬f, ¬ε). So ε = 0 suffices.
- **Run:** `./tgcheck kron 1000 0 1` (`kron141/run-cap1k.log`), 13.8 s on one core: **all 364,724 have c0 > 1,000**.
  So every member's double has more than 141·1,000/4 = 35,250 mono K8. No zero, and no near-miss.
- **At cap 100,000** (`kron141/run-cap100k.log`, 19.5 min): **all 364,724 still exceed it.** So every member's double has
  more than 141·100,000/4 = **3,525,000** mono K8 (a random s gives about 45M). No member is anywhere near a zero.
  The exact minimum was not pursued.
- **Speed:** about 37 µs per member at cap 1,000. Brute force is therefore practical for structured sub-families up
  to about 2^36 members after symmetry. The full d141 family (2^71) needed the SAT version, and a case tree certified it empty on
  2026-12-07 ([`../repair/gspace/dcirc/README.md`](doubled-circulants.md)).
