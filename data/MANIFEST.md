# Data: colourings, with checksums and verified counts

**Format:** line 1 = n; line 2 = the upper triangle row by row (pairs u < v, u ascending, then v ascending),
n(n−1)/2 characters, `1` = red, `0` = blue.

**Verified 2026-12-04** with the independent counter `lk` (mono-K_k counting, C). Zeros in this project are also
recounted by three other independent counters before being claimed.

| file | n | mono K8 | md5 | what it is |
|---|---|---|---|---|
| `paley281.txt` | 281 | 0 | `89ca177b440933b5fdbd6f21f6f9febc` | Paley(281): the R(8,8) ≥ 282 witness (Burling–Reyner 1972) |
| `k282-best-24927.txt` | 282 | 24927 | `f849ed2ab9c47d37c74d3b586f6e7fa4` | best 282-vertex colouring found (Paley(281) core + 1 vertex; app graph 5578937) |
| `k282-paley-plus-row-27401.txt` | 282 | 27401 | `6e00c2e1d8f9c3e71ca0a41fdc41e9d4` | Paley(281) + one row-optimised vertex (June 2026 construction) |
| `k246.txt` | 246 | 0 | `84dfa9f32907ff8d889d81746c4d210f` | **K246, K8-free**: c204 + 42 extras (c202 ladder K244 + the Mathon ∞-pair lift), 2026-11-29 |
| `k245.txt` | 245 | 0 | `39fd5563bfb1098c60a82ab346e51d35` | K245, K8-free (c204-core ladder) |
| `k245-b.txt` | 245 | 0 | `904ccc57f01c382febe1c1a55396c236` | K245, K8-free (c204-core ladder) |
| `k244.txt` | 244 | 0 | `a17edacb999b3309c7eb537a28e82e8a` | K244, K8-free (c202-core ladder, 2026-11-29) |
| `k244-u.txt` | 244 | 0 | `fc1e786d57e53985c2c2bd9efbfe3516` | K244, K8-free (= k246 minus the ∞ pair) |
| `k243.txt` | 243 | 0 | `a28e1ac205ea81acc13c52fba0d4b3cc` | ladder rung seed, K8-free |
| `k242.txt` | 242 | 0 | `6d69ece392781953954e26d2df029484` | ladder rung seed, K8-free |
| `k241.txt` | 241 | 0 | `00eab3d3c01b03f8592e1204c482e699` | ladder rung seed, K8-free |
| `k234-c204-order3-orbits.txt` | 234 | 0 | `bb789496600dd58d02e27775844c98c7` | c204 + 10 orbits of 3 symmetric extras, K8-free |
| `k221-c204-orbit17.txt` | 221 | 0 | `3da3de8b727a2ac0b85963029f441a5f` | c204 + one orbit of 17 symmetric extras, K8-free |
| `frontier-k247-14conflicts.txt` | 247 | 14 | `0a1ee7686f739184e3d370d365d44b87` | best K247 state: the lifted 9-state after the chain reached 14 (10 red + 4 blue); four counters on two machines agree (2026-12-07, `results-readmes/results/verification-pack/README.md`) |
| `c217-circulant.txt` | 217 | 0 | `a97c9d8b262834c2b3a6c4f0e50b017a` | **K8-free circulant on Z217**, fixed by a multiplier group of order 18; the one colouring (up to isomorphism and colour swap) behind the multiplier screen's five zeros at 217. Red distances in `docs/2026-12-07-outreach-options.md` Appendix A. Published cyclic tables list none at 207–219. Counted 2026-12-07 by `lk` and `clique_census` |
| `c218-circulant.txt` | 218 | 0 | `aed0f4249b83100ef4aecb6a37e7dc9d` | **K8-free circulant on Z218**, fixed by a multiplier group of order 54 (index 2). Red distances in `docs/2026-12-07-outreach-options.md` Appendix A. Counted 2026-12-07 by `lk` and `clique_census` |
| `frontier-k247-lifted.txt` | 247 | 22 | `25934876596515c902ce6ce91dc0c0fa` | K247 from the 9-state by the ∞ lift (44), then guarded polishing (22), 2026-12-04 |
| `frontier-k245-9conflicts.txt` | 245 | 9 | `7bfec6c09c643ea697fbf35ca57ee4ed` | best viable rung-245 state (no rigid conflicts), 2026-12-03 |

Verify a file yourself: count monochromatic 8-cliques in both colours. Any exact clique counter works, and for
n ≤ 300 a straightforward bitset Bron–Kerbosch over each colour class takes seconds.

## Family definitions (2026-12-20)

[`families/`](families/README.md) holds the generator (`perm_families.py`) and the exact generator files of every
wave-3 family in the family index: the 2,674 at 282–286 as the screen ran them, and the 535 at 282 as our cube trees
ran them (1.5 MB compressed). `verify_families.py` rebuilds each one from its name alone and checks its part count
against the index; md5s are in [its README](families/README.md).
