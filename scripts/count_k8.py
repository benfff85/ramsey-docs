"""Count the one-colour copies of K8 in a colouring file from data/. Python 3.8+, standard library only.

    python3 scripts/count_k8.py data/k246.txt                # prints 0: no eight vertices joined in one colour
    python3 scripts/count_k8.py data/k282-best-24927.txt     # prints 24,927
    python3 scripts/count_k8.py data/paley281.txt --k 7      # any clique size

File format: line 1 is the number of vertices n; line 2 has one character for each pair u < v, row by row
(0-1, 0-2, ..., 1-2, 1-3, ...), 1 for red and 0 for blue. This program shares no code with the search.
"""
import argparse
import multiprocessing
import sys

# int.bit_count needs Python 3.10; the fallback is slower and gives the same number
bit_count = getattr(int, "bit_count", None) or (lambda x: bin(x).count("1"))


def neighbours(path):
    """(red, blue): for each colour and vertex, the set of later neighbours as a bit mask."""
    with open(path) as f:
        n, bits = int(f.readline()), f.readline().strip()
    if len(bits) != n * (n - 1) // 2 or set(bits) - {"0", "1"}:
        raise SystemExit(f"{path}: expected {n * (n - 1) // 2} characters 0 or 1 for {n} vertices, found {len(bits)}")
    masks, i = {"1": [0] * n, "0": [0] * n}, 0
    for u in range(n):
        for v in range(u + 1, n):
            masks[bits[i]][u] |= 1 << v
            i += 1
    return masks["1"], masks["0"]


def count(nb, candidates, size):
    """Cliques of this size inside the candidate set. Every clique is met once, in increasing order of its vertices."""
    if size == 1:
        return bit_count(candidates)
    total = 0
    if size == 2:
        while candidates:
            low = candidates & -candidates
            total += bit_count(candidates & nb[low.bit_length() - 1])
            candidates ^= low
        return total
    while candidates:
        low = candidates & -candidates
        candidates ^= low
        inner = candidates & nb[low.bit_length() - 1]
        if bit_count(inner) >= size - 1:
            total += count(nb, inner, size - 1)
    return total


def job(args):
    path, colour, u, k = args
    nb = neighbours(path)[colour]
    return colour, count(nb, nb[u], k - 1)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("file")
    p.add_argument("--k", type=int, default=8, help="clique size (default 8)")
    a = p.parse_args()
    if a.k < 2:
        p.error("--k must be at least 2")
    n = len(neighbours(a.file)[0])
    totals = [0, 0]
    with multiprocessing.Pool() as pool:
        for colour, c in pool.imap_unordered(job, [(a.file, c, u, a.k) for u in range(n) for c in (0, 1)]):
            totals[colour] += c
    print(f"{a.file}: {n} vertices, {sum(totals):,} one-colour K{a.k} ({totals[0]:,} red, {totals[1]:,} blue)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
