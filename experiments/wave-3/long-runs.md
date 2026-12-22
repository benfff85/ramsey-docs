# Long lex runs for open families at 282–286 (plan v4, 2026-12-06)

> **Finished** · 2026-12-06 to 2026-12-16 · [Wave 3: the main search at 282–286](README.md) · [Home](../../README.md)
>
> **In short:** Runs of 2 to 24 hours on the hardest circulant, Cayley and coset families: a few classes certified closed, the rest left for cube trees, which proved cheaper. No zeros.
>
> *Kept as written: “now”, “running” and “open” below mean then.*

**What.** These are the families at orders 282–286 that time out in a short lex pass: the Cayley, coset and wave-3
lex reruns run at 30–120 s. Each gets one long lex run here.
- 282–286 is the band nearest the known frontier (Paley(281)).
- A zero anywhere at 282–300 would prove R(8,8) ≥ 283, but the prior odds are best here.

**Queueing (`add.py SRC_JSONL SRC_BATCH [NMIN NMAX MMAX]`).** It takes a finished batch's timeouts with 282 ≤ n ≤ 286
and m ≤ 100.
- **It skips duplicates**: any family whose edge partition equals one already run by pass 4, lex4 or pass 5
  ([`../recall-circulants/mult/`](../symmetry-screens/multiplier-circulants.md)), or one already queued here.
  - If a generator is a single n-cycle, the vertices are first relabelled along it, so a Cayley family on Z_n compares
    equal to the matching circulant family however its table labels the elements.
- It writes `fam/NAME.txt` and appends `NAME n m SOURCE` to `families.txt`.

**Running (`run.sh LANES`, `job.sh NAME`).**
- Settings: `perm_sat_up-20261206N`, `PERM_UP_LEX=1`, `PERM_UP_LEX_MAX=256`, 7,200 s, stop at the first zero, and a
  certificate on the NVMe (`ramsey-scratch.noindex/long282/`).
- A closure is certified at once by `check_perm_cert.py`.
- A zero is decoded (`fam_decode.py`), recounted by four counters (`promote.sh --dry`) and logged as ZERO in
  `run.log`. The queue then stops (exit 255).
- A family that already has a result is skipped, so `run.sh` can be rerun after `add.py` adds families.

**12-06 16:28Z, first fill, from the Cayley lex rerun's b0000.**
- b0000 had 18 timeouts at 282–286 at 120 s. Six are duplicates:
  - c282_4_2_m95 (on Z282) = pass 5's z282_h4_p95;
  - c283_1_44_m47 = pass 4's z283_h6_0, closed and certified by lex4;
  - c285_2_13_m86 = z285_h4_p86, c285_2_17_m79 = z285_h4_0, c285_2_2_m95 = z285_h4_p95;
  - c286_4_46_m83 = z286_h4_p83.
- **12 new families, all on non-cyclic groups, with 71–95 parts:**
  - at 282: c282_1_135_m71, c282_3_96_m71, c282_1_5_m94, c282_1_2_m95, c282_2_5_m95;
  - at 284: c284_4_3_m71;
  - at 285: c285_1_3_m79, c285_1_20_m86, c285_1_22_m95;
  - at 286: c286_3_13_m82, c286_1_3_m83, c286_2_41_m83.
- One lane.

**12-06 23:16Z, second fill, from the finished coset lex rerun ([`../coset-families/rerun900-lex/`](../symmetry-screens/coset-lex-rerun.md)).**
- Its 60 timeouts at 282–286 (120 s each) gave **36 new families** (14 at 282, 2 at 284, 14 at 285, 6 at 286; 59–95
  parts). The other 24 were duplicates.
- They are listed in `queue2.txt` (also appended to `families.txt`). `run2.sh 3 queue2.txt` runs them on 3 lanes from
  23:18Z, fewest parts first, through the same `job.sh`. `run.sh`'s single lane keeps the first 12: its list was
  fixed at its start, so the two never share a family.
- The new lanes run at nice 5, ahead of the lex lanes' nice 10.
- `families.txt` before the fill is kept as `families.txt.before-r900`.

**Results** (`run.log`), first fill:
- **Closed and CERTIFIED (lrat-check, 0 zeros):**
  - c282_1_135_m71 (282 vertices, 71 parts): 1,709 s, 187,028 clauses;
  - c282_3_96_m71 (282, 71 parts): 1,700 s, 199,209 clauses;
  - c284_4_3_m71 (284, 71 parts): 138 s, 86,012 clauses;
  - c286_3_13_m82 (286, 82 parts): 254 s, 164,298 clauses.
- **Open at 7,200 s (0 zeros):** c285_1_3_m79 (2,046,721 lazy clauses) and c286_1_3_m83 (839,011).
- So with lex, all three 71-part families close within 30 min. Of the larger ones, the 82-part c286_3_13 closes in
  4 min, while the 79- and 83-part ones stay open at 2 h.
- c286_2_41_m83 started at 23:04Z. Five remain after it: c285_1_20_m86, c282_1_5_m94, c282_1_2_m95, c282_2_5_m95
  and c285_1_22_m95.

**12-06 23:36Z: the M1 takes the 15 largest families (the owner: "Proceed with the recommendation").**
- **Its share:** the 94–95-part families from both fills, listed in `m1-assigned.txt` (11 at 282 and 4 at 285).
  - On the M4, each has a placeholder `out/NAME.jsonl` (`"status": "assigned-to-m1"`). So `job.sh` skips it, and the M4
    and the M1 never run the same family.
  - The M4's lanes keep the 59–86-part families.
- **The M1 setup** (`~/ramsey-sat/lexkit/`):
  - the M4's own `perm_sat_up-20261206N` (md5 f1ed03e0…, built for generic Apple silicon, so no M1 rebuild);
  - the current `check_perm_cert.py`, `lexleader.py` and `perm_families.py`;
  - its own `lrat-check` (same source md5) and CaDiCaL 3.1.0, as on the M4.
- **The scripts:** `long282/run-m1.sh 3 queue-m1.txt` runs `job-m1.sh` per family, most parts first. Each job is
  exactly `job.sh`'s run (lex, 256 elements, 7,200 s, stop at the first zero), with three differences:
  - the original M1 job removed its working certificate after verification or timeout to conserve disk space.
  - the job requires 15 GB of free space.
  - a zero only stops the queue. The M4 decodes and recounts it (fam_decode.py, promote.sh --dry).
- **Controls on the M1 (23:20Z), both passed:**
  - z287_h10_2 closed with the M4's exact 2,337 lazy clauses and was CERTIFIED (5,989 clauses, lex over 24
    symmetries);
  - the lex z281_h10_2 gave one zero in 0.04 s, which decodes to Paley(281): vertex 0's red neighbours are the 140
    quadratic residues.
  - `job-m1.sh` was tested on both outcomes (certify and delete; stop on a zero) and the test files moved to
    `lexkit/selftest/job-test/`.
- **Room for it:** the M1's ladder went from 8 slots to 5. Slots G2, I1 and F1 have `"off": true` in `slots-m1.json`
  (backup `slots-m1.json.bak-20261206-m1lanes`). Their ladders (G2-53, I1-39 and F1-46, best 247, 358 and 213 mono
  K8 at 245) were stopped at 23:35Z. The M1 has 8 GB of memory, already full: OrbStack's idle VM holds much of it,
  and 6.4 GB of swap were in use. Long lex runs on the M4 held 0.2–0.8 GB each (23:19Z: 581 MB for c286_2_41_m83 at
  15 min, 787 MB for semi47x3i at 4 h). So 3 lanes, not 8.
- **The mirror:** a watcher on the M4 copies the M1's `run.log` and `out/` to `m1/` every 5 min. It reports a ZERO,
  DISK LOW, an ERROR, a closure not CERTIFIED, a Traceback, the run's end, or 30 min without reaching the M1.

**12-06 23:39Z: two more M4 lanes (`run3.sh 2 queue3.txt`), on cores freed by three 12 h Track N timeouts.**
- `queue3.txt` holds the 12 families of `queue2.txt` with 79–86 parts. They run most parts first.
- Each has a placeholder `out/NAME.jsonl` (`"assigned-to-run3"`), so `run.sh` and `run2.sh` skip it.
- `job3.sh` is `job.sh` with two changes, so the three runners never share a family:
  - it skips only a real result (a `"seconds"` field);
  - it writes to `out/NAME.jsonl.part` and moves the file over the placeholder at the end, so the placeholder stays
    non-empty for the whole run.
- So the M4 runs `run.sh` (1 lane, the first fill), `run2.sh` (3 lanes, now only the 59–71-part families) and `run3.sh`
  (2 lanes). The M1 runs 3 lanes on the 94–95-part families.
- **Second-fill results so far:** the 59-part g285_s4_25_1, g285_s4_24_1 and g285_s4_27_1 closed in 193–206 s and
  were CERTIFIED.
- **run2 ended 02:42Z.** It ran 13 families: 12 closed and CERTIFIED, and g285_s4_16_1_m59 (59 parts) was open at
  7,200 s with 550,095 clauses.
  - CERTIFIED: g285_s4_25_1, g285_s4_24_1, g285_s4_27_1 (59 parts, 193–206 s); g286_s4_32_2_m65 (552 s);
    g282_s4_31_1 (504 s) and g282_s4_33_1 (808 s); g282_s6_17_1 (2,011 s), g282_s6_17_2 (3,244 s), g282_s6_21_1
    (2,081 s) and g282_s6_19_1 (2,216 s); g284_s3_6_1 (162 s) and g284_s6_31_1 (167 s), all 71 parts.
- **run.sh ended 03:03Z.** Its last family, c285_1_20_m86, was open at 7,200 s.
- **run3 (79–86 parts, 2 lanes):** g285_s2_6_1, g285_s2_2_1, g285_s2_9_1 and g285_s4_28_1 (86 parts) were all open at
  7,200 s.

**12-07 03:05Z: most of these families are isomorphic copies ([`iso/README.md`](isomorphism-classes.md)).**
- Some families gave identical clause and check counts: c282_1_135_m71 and g282_s6_21_1_m71 (182,450 / 19,932,361),
  and g284_s3_6_1 and g284_s6_31_1. That is the same problem under another labelling.
- `scripts/fam_iso.py` decides isomorphism. ISOMORPHIC comes with an explicit vertex map, checked on every edge.
- **The 48 families here hold only 14 new classes.** 18 are isomorphic to a circulant family of pass 4/5, and 16 to
  another family here. All 56 families at 282–286 (with the 8 circulant ones) make 22 classes.
- **Copies that are no longer run:**
  - run3's queued copies have placeholders (`"status": "duplicate"`, with the map's path), which `job3.sh` skips. So
    run3 now runs only g286_s2_6_1_m85 and g286_s2_5_1_m80.
  - The M1's three running copies were stopped, and its queued copies got placeholders. It now runs only
    c282_1_5_m94, g282_s2_6_1_m94 and g282_s6_18_1_m94, from 03:09Z.
  - A copy's result is its class representative's. For example, g286_s3_3_1_m82 is settled by c286_3_13_m82's
    certificate and the map.
- **From now on new families come through `add2.py`** (same arguments as `add.py`). It adds a family only if it is
  isomorphic to no circulant family of pass 4/5, no family in `fam/` and nothing added before it. It was tested in a
  scratch copy:
  - Cayley b0000: all 18 skipped, the 6 that `add.py` caught now found as isomorphic.
  - rerun900-lex b0000, with the four g282_s6 copies removed from the copy's `fam/`: all four skipped as isomorphic to
    c282_1_135_m71.
- **Labelling alone changes the solve time by up to 3.2×** (the z285_h8_4 class: 193, 206, 206 and 626 s). Track S
  has to average over relabelled copies.

**12-07 03:00Z: the 8 h tier ([`t8h/`](long-runs-8h.md), plan v5 A2).** Every 282–286 class that was open after its 2 h pass gets one
lex run at 28,800 s.
- **The scripts:** `t8h/job.sh NAME FAMFILE` is `job3.sh`'s run with the higher cap, results in `t8h/out/` and
  certificates on the NVMe (`long282-t8h/`). `t8h/run.sh LANES LIST` runs a list in file order.
- **list1, 4 lanes from 03:00Z:** c285_1_3_m79, z286_h4_p83 (pass 5), z285_h4_p86 (pass 5) and g285_s2_2_1_m86 (the
  c285_1_20_m86 class), then g285_s4_16_1_m59.
  - g285_s4_16_1_m59 went last on purpose: a symmetry check was pending.
  - c286_1_3_m83 and c286_2_41_m83 were in list1, but they are copies of z286_h4_p83 and were stopped at 7.5 min.
    g285_s2_6_1_m86 is skipped as a copy.
- **list2, 2 lanes from 03:1xZ:** z282_h4_p95 (282 first; its class was open at 2 h three times), then c285_1_22_m95.
- The lex4b queue still has z285_h4_0 (6 h), whose class includes g285_s2_10_1 and g285_s2_5_1.
- **Is lex missing symmetries? No, for the families checked.** GAP (`tools/gap-4.16.1`, 12-07) computed N_Sn(G) for
  the family group G. In c285_1_3_m79, c286_1_3_m83 and c286_2_41_m83 the syms section already generates the whole
  normaliser over G (index 36, 60 and 60). So stronger lex from more normaliser elements is not available there.
  g285_s4_16_1_m59's normaliser did not finish in 30 min. Its lex group acts on the parts with 18 elements, like the
  closed 59-part families (a different class), so it stays last in list1 with no change.

**12-07 04:12Z: the M1's fleet was stopped (the owner's call) to free memory for exact lanes.**
- The M1 went from about 70 MB free to about 0.9 GB free plus 1.5 GB inactive.
- **Its fourth lane (04:15Z):** `lexkit/long282/run-m1-t8h.sh 1 t8h-list1.txt` runs g285_s4_16_1_m59's 8 h run, moved
  from the end of the M4's `t8h/list1.txt`. The M4 has an `"assigned-to-m1"` placeholder in `t8h/out/`, which
  `t8h/job.sh` skips.
- **The script:** `job-m1-t8h.sh` is `job-m1.sh` with a 28,800 s cap, results in `out-t8h/`, and run.log lines
  prefixed `t8h `.

**12-07 05:39Z: the first passes here are done.**
- run3's two class representatives, g286_s2_5_1_m80 (1,771,952 clauses) and g286_s2_6_1_m85 (820,165), were open at
  7,200 s. They went to the 8 h tier as `t8h/list4.txt` at 05:40Z.
- **All 14 long282 classes have had their 2 h run:**
  - 6 classes (16 families) are CERTIFIED closed;
  - the 8 open classes are all in the 8 h tier: 6 on the M4 (`t8h/list1`, `list2`, `list4`) and 4 on the M1 (`t8h-list1`,
    `t8h-list2`).
- **12-12: c282_1_5_m94's leaf certificates moved off the M1** (the owner's OK; the M1 was at 14 GB free).
  - The certified tree's 16,384 gzipped certificates (2.2 GB) are archived on the M4's NVMe at
    `$RAMSEY_SCRATCH/m1-archive/tree14-c282_1_5_m94-certs/`. Verified before the
    delete: 16,384 files, 2,200,288,696 bytes, md5 of the sorted concatenation f3921441b9f633a66543379525dcf92b.
  - The M1 keeps the tree itself (`~/ramsey-sat/lexkit/cubes/tree14-c282_1_5_m94/`).
  - Five stale temp folders from 12-09 in `lexkit/cert-tmp` (1.1 GB) were deleted too. The M1 now has 18 GB free.

## Independent checks of the two M1 closures · 15 December 2026 UTC

The M1 certified two whole families in the eight-hour tier on 7 December. On 15 December the M4 replayed
both inputs with the original `20261206N` solver and lexicographic symmetry breaking. Each replay found
zero solutions and passed a full LRAT check. The verdicts match the original M1 checker logs.

| Family | Vertices | Symmetries used | Clauses checked |
|---|---:|---:|---:|
| `g282_s6_18_1_m94` | 282 | 256 | 697,751 |
| `g285_s4_16_1_m59` | 285 | 18 | 563,893 |

Both compressed replay certificates are retained privately. We checked the SHA-256 hashes of the inputs
and the decompressed certificates. These checks confirm the two existing exclusions. The family count is unchanged.

## M1 coset tree · 16 December 2026 UTC

The M1 solver finished `g282_s2_6_1_m94` on December 15 at 15:49 UTC. On December 16 at 05:30 UTC
the checker confirmed that the 16,585 leaves partition the search space. All 830 proofs in the seeded
5% sample passed independent checks (seed 3451831405). This is a [sampled result](../../ledgers/cube-tree-sampled.tsv).
It counts as certified on that 5% sample. No full check is planned (12-21).

The archive contains 16,652 compressed files. A post-check count initially compared that total with
the leaf count. Matching the files to the tree identified 16,585 leaf files and 67 internal split files.
We checked gzip integrity, recorded SHA-256 hashes of the decompressed files and matched the 830
checked IDs to the seeded selection. Only leaf proofs contribute to the sample.

On December 17 the compressed files moved to the M4 NVMe under
`ramsey-scratch.noindex/m1-archive/tree14-g282_s2_6_1_m94-certs/`. The archive audit
checks every decompressed file against the December 16 SHA-256 list. The tree, hints
and logs remain on the M1 alongside `nvme-certificates.tsv`, which records the relative
archive paths and hashes. The move preserved the existing sample verdict.
