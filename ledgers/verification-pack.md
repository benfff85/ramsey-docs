# Verification pack (plan v5 D1, 2026-12-07)

> **Reference** · 2026-12-07 · [Ledgers: what is ruled out, and on what evidence](README.md) · [Home](../README.md)
>
> **In short:** Four independent counters agree on ladder records: K246 and both K245s have zero mono K8; the K247 lift has 14, identical on M4 and M1.

The ladder's record states, each recounted by four independent counters on both machines.

**Files (`files/`, md5s in `md5.txt`):**
- `n246.txt`: the K246, K8-free (84dfa9f3…), from `../repair/ladder-seeds/`;
- `n245.txt` and `n245-b.txt`: the two K245s (39fd5563…, 904ccc57…);
- `k247-14.txt`: the K247 lifted from the rung-245 9-state, with 14 mono K8 left (0a1ee768…), from
  `../repair/dead/frontier/k247-lift-best.txt`.

**The counters (`count.sh C1 C2 C3 C4 FILE...`)** work on a copy of each file:
1. `repair-…bits`, the repair engine's own count;
2. `clique_census`, Bron–Kerbosch on the bit string;
3. `scripts/repair_seed.py --check` (Python);
4. `lk`, a separate C counter (`../repair/gspace/inf/lk.c`).

They are the four used by `promote.sh`.

**Results (`m4.txt`, `m1.txt`), identical on both machines:**

| file | n | md5 | counter 1 | counter 2 | counter 3 | counter 4 |
|---|---|---|---|---|---|---|
| n246 | 246 | 84dfa9f3 | 0 / 0 | 0 | 0 / 0 | 0 |
| n245 | 245 | 39fd5563 | 0 / 0 | 0 | 0 / 0 | 0 |
| n245-b | 245 | 904ccc57 | 0 / 0 | 0 | 0 / 0 | 0 |
| k247-14 | 247 | 0a1ee768 | 10 red / 4 blue | 14 | 10 / 4 | 14 |

**What ran where:**
- **The M4:** `bin/repair-20261126bits`, `target/release/clique_census` (a generic arm64 build), `scripts/repair_seed.py`
  and `results/repair/gspace/inf/lk`.
- **The M1** (`~/ramsey-sat/verification-pack/`):
  - its own `bin/repair-m1-20261126bits` (an M1 build);
  - the M4's `clique_census` binary;
  - its copy of `repair_seed.py` (same md5, 8fd30127);
  - `lk`, compiled there from `lk.c` with `cc -O2`.

So two of the four counters were independent builds on the M1.

**To reproduce** (from `single-flip-check/`):
- the M4: `sh results/verification-pack/count.sh $PWD/bin/repair-20261126bits $PWD/target/release/clique_census
  $PWD/scripts/repair_seed.py $PWD/results/repair/gspace/inf/lk results/verification-pack/files/*.txt`;
- the M1: in `~/ramsey-sat/verification-pack/`, `sh count.sh $HOME/ramsey-sat/bin/repair-m1-20261126bits
  $PWD/bin/clique_census $HOME/ramsey-sat/scripts/repair_seed.py $PWD/bin/lk files/*.txt`.
