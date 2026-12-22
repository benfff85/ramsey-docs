# Warm starts from a certificate (`PERM_UP_PRELOAD`, plan v5 A2, 2026-12-07)

> **Finished** · 2026-12-07 · [The solver and the machines](README.md) · [Home](../../README.md)
>
> **In short:** Preloading a certificate saved about 4% CPU, within noise, so the 24 h tier starts from scratch. The PERM_UP_PRELOAD option stays available, tested and certifying.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

**Why.** A deeper tier (8 h → 24 h) used to start from scratch, repeating everything the shallower run did. Every run
leaves a certificate listing the lazy K8 clauses it found: 1.3–4.3M lines for the 8 h runs at 282–286. Preloading them
could let the next run skip the rediscovery. Whether it also slows CaDiCaL down, with a big clause set from the first
decision, is the open question.

**Soundness.**
- A certificate line `R v1 .. vk` says those k vertices are not all red, and `B ..` not all blue. On the diagonal both
  hold for every k-set and every colouring; off it each holds for its own k.
- So a preload can never change the zeros, whatever run, labelling or colour swap the lines came from.
- The preloaded lines are copied into the new run's certificate. The checker (`check_perm_cert.py`) re-verifies each
  one as a K8 constraint, so the certificate stays checkable on its own.

**The code.**
- **`perm-sat-up/bin/perm_sat_up-20261207D`** (md5 3b1314ce…, source md5 9838e627…, backup
  `src/main.rs.bak-20261207-prepreload`) is `20261207C` (lex cubes) plus `PERM_UP_PRELOAD=CERT`.
- The R/B lines go in as permanent clauses and are marked as already added, so the propagator does not hand them over
  again. Z, lex and end lines are skipped. A line with the wrong length, a repeated vertex or a vertex out of range
  stops the run.
- **The test** (`preloaded_clauses_keep_the_zeros_and_are_not_found_again`):
  - circulants on 11–17 vertices, diagonal and off-diagonal, preload a complete run's certificate. The zeros must be
    the same, fewer than a quarter of the clauses may be found again, and the new certificate must keep every
    preloaded line;
  - it was RED (8 of 8 found again) before the code existed;
  - a mutation (marked as added but not given to the solver) makes it fail.
- All 16 unit tests pass.

**The experiment (`run.sh FAMILY CAP1`).**
- **Run A:** one full run.
- **Run B1:** the same family, stopped at CAP1 seconds.
- **Run B2:** a run preloading B1's certificate.

A runs at the same time as the B1-then-B2 chain. The comparison is in CPU seconds. B2's certificate goes through
`check_perm_cert.py`, and run A must reproduce the N binary's clause and check counts exactly (the default behaviour is
unchanged).

**Result, g282_s4_31_1_m71 (282 vertices, 71 parts, lex 23 symmetries; 12-07 11:13–11:27Z): about 4%, within noise.
Not adopted for the 24 h tier.**

| run | wall | CPU-s | result |
|---|---|---|---|
| A, one full run | 440 s | 236.6 | complete; 97,685 clauses and 7,355,750 checks, exactly the N binary's counts, so the default behaviour is unchanged |
| B1, stopped at 60 s | 60 s | 32.2 | timeout; 58,667 clauses in its certificate |
| B2, preloading B1's 58,667 | 363 s | 195.3 | complete; **CERTIFIED** (105,749 clauses in all, lrat-check, lex over 23) |
| **B1 + B2** | | **227.5 = 0.96 × A** | |

**Why so little:**
- B1 found 60% of A's clauses in its first 32 CPU-seconds. Finding the clauses is cheap; CaDiCaL's search with them is
  where the time goes (about 90% of CPU, measured earlier).
- A restart also loses everything CaDiCaL learned.
- So a preload can save at most the propagator's share, about 10%, and here it saved about 4%. A single pair cannot
  separate that from the change of search path.

**Decision:** the 24 h tier starts from scratch, on the plain, validated path. `PERM_UP_PRELOAD` stays available (tested,
certifying) for cases where clause discovery dominates.

(The first summary lines in `g282_s4_31_1_m71.log` are parse errors from cutting JSON lines to 200 characters before
parsing. `run.sh` is fixed, and the numbers above are read from `out/` directly.)
