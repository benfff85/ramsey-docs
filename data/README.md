# Colourings you can download and check

[Home](../README.md) · [Results and evidence](../RESULTS.md) · [Family definitions](families/README.md)

Each file is one red/blue colouring of the lines between n points. “One-colour K8” counts the groups of eight points whose
28 lines all have the same colour.

## Check a file

```
python3 scripts/count_k8.py data/k246.txt      # from the repository's top folder; Python 3.10+, a few seconds
```

**Format:** line 1 is n. Line 2 has one character for each pair u < v, row by row (0-1, 0-2, …, 1-2, 1-3, …): `1` is red, `0` is
blue. That makes n(n−1)/2 characters.

## The files

| File | n | One-colour K8 | md5 | What it is |
|---|---:|---:|---|---|
| [k282-best-24927.txt](k282-best-24927.txt) | 282 | 24,927 | `f849ed2ab9c47d37c74d3b586f6e7fa4` | best 282-vertex colouring found (Paley(281) core + 1 vertex; app graph 5578937) |
| [k282-paley-plus-row-27401.txt](k282-paley-plus-row-27401.txt) | 282 | 27,401 | `6e00c2e1d8f9c3e71ca0a41fdc41e9d4` | Paley(281) + one row-optimised vertex (June 2026 construction) |
| [paley281.txt](paley281.txt) | 281 | 0 | `89ca177b440933b5fdbd6f21f6f9febc` | Paley(281): the R(8,8) ≥ 282 witness (Burling–Reyner 1972) |
| [frontier-k247-14conflicts.txt](frontier-k247-14conflicts.txt) | 247 | 14 | `0a1ee7686f739184e3d370d365d44b87` | best K247 state: the lifted 9-state after the chain reached 14 (10 red + 4 blue); four counters on two machines agree (2026-12-07, [report](../ledgers/verification-pack.md)) |
| [frontier-k247-lifted.txt](frontier-k247-lifted.txt) | 247 | 22 | `25934876596515c902ce6ce91dc0c0fa` | K247 from the 9-state by the ∞ lift (44), then guarded polishing (22), 2026-12-04 |
| [k246.txt](k246.txt) | 246 | 0 | `84dfa9f32907ff8d889d81746c4d210f` | **K246, K8-free**: c204 + 42 extras (c202 ladder K244 + the Mathon ∞-pair lift), 2026-11-29 |
| [k245.txt](k245.txt) | 245 | 0 | `39fd5563bfb1098c60a82ab346e51d35` | K245, K8-free (c204-core ladder) |
| [k245-b.txt](k245-b.txt) | 245 | 0 | `904ccc57f01c382febe1c1a55396c236` | K245, K8-free (c204-core ladder) |
| [frontier-k245-9conflicts.txt](frontier-k245-9conflicts.txt) | 245 | 9 | `7bfec6c09c643ea697fbf35ca57ee4ed` | best viable rung-245 state (no rigid conflicts), 2026-12-03 |
| [k244.txt](k244.txt) | 244 | 0 | `a17edacb999b3309c7eb537a28e82e8a` | K244, K8-free (c202-core ladder, 2026-11-29) |
| [k244-u.txt](k244-u.txt) | 244 | 0 | `fc1e786d57e53985c2c2bd9efbfe3516` | K244, K8-free (= k246 minus the ∞ pair) |
| [k243.txt](k243.txt) | 243 | 0 | `a28e1ac205ea81acc13c52fba0d4b3cc` | ladder rung seed, K8-free |
| [k242.txt](k242.txt) | 242 | 0 | `6d69ece392781953954e26d2df029484` | ladder rung seed, K8-free |
| [k241.txt](k241.txt) | 241 | 0 | `00eab3d3c01b03f8592e1204c482e699` | ladder rung seed, K8-free |
| [k234-c204-order3-orbits.txt](k234-c204-order3-orbits.txt) | 234 | 0 | `bb789496600dd58d02e27775844c98c7` | c204 + 10 orbits of 3 symmetric extras, K8-free |
| [k221-c204-orbit17.txt](k221-c204-orbit17.txt) | 221 | 0 | `3da3de8b727a2ac0b85963029f441a5f` | c204 + one orbit of 17 symmetric extras, K8-free |
| [c218-circulant.txt](c218-circulant.txt) | 218 | 0 | `aed0f4249b83100ef4aecb6a37e7dc9d` | **K8-free circulant on Z218**, fixed by a multiplier group of order 54 (index 2). [Red distances](circulants-217-218.md). Counted 2026-12-07 by `lk` and `clique_census` |
| [c217-circulant.txt](c217-circulant.txt) | 217 | 0 | `a97c9d8b262834c2b3a6c4f0e50b017a` | **K8-free circulant on Z217**, fixed by a multiplier group of order 18; the one colouring (up to isomorphism and colour swap) behind the multiplier screen's five zeros at 217. [Red distances](circulants-217-218.md). Published cyclic tables list none at 207–219. Counted 2026-12-07 by `lk` and `clique_census` |

**How the counts were checked.** All 18 were counted on 2026-12-04 or 2026-12-07 with `lk`, a clique counter in C, and again on 2026-12-22 with
[`count_k8.py`](../scripts/count_k8.py), which shares no code with it: 18 of 18 agree, and so do the checksums. The zeros and the
247-vertex state were also confirmed by other independent counters before we reported them
([verification report](../ledgers/verification-pack.md)).

## Family definitions

[`families/`](families/README.md) holds the generator and the exact definition of every wave-3 family: the 2,674 at 282–286
vertices as the screen ran them, and the 535 at 282 as the case trees ran them. A script rebuilds each one from its name and
checks it against the [family index](../ledgers/family-index.tsv).
