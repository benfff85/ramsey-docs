# Wave 3 at 287–300: the 30 s lex first pass, pruned by restriction (2026-12-10)

This replaces `../wave3-lex/`: same families, same settings (lex 256, 30 s, `perm_sat_up-20261206N`), minus what
restriction already settles. That pass never started; its queue line had MAXLANES 0.

`build.py` split its 8,430 families:
- **509 `already-closed.txt`**: certified, or implied by restriction (`results/ledger/implied-fixedpoint-all.tsv`).
- **1,384 `deferred-by-restriction.txt`**: a lower-f sibling at 282–286 is still open in wave 3. Restriction closes these
  when the sibling closes (`implied_closures.py --all` in every bookkeeping pass). Run them only if a sibling turns out
  to have a zero.
- **6,537 in `b0000`–`b0065`**: no sibling at 282–286, so they must run. They are in the original order, and the
  chunk directories link onto the NVMe (`ramsey-scratch.noindex/w3lex287/`).

**Expected yield: low.** On a random 40 of them at 30 s, 4 closed with the original symmetries and 3 with extended ones
(relative translations). So the old symmetries are kept, and about 10% should close. The rest are first-pass timeouts
for the weeks-3–4 second passes.

**Queue** (`results/hunt-queue-lex.txt`, 12-10): after the Cayley 288 rerun, MAXLANES 2.

**12-10 13:1xZ:** before its lanes started, the unclaimed batches dropped 580 families that the `sat` sweep had refuted and certified, or restriction had closed (`results/zerosweep/`). 5857 remain.

**12-10 20:1xZ:** a second prune dropped 11 more families from the unclaimed batches (closed by restriction or certified since 13Z). 2323 remain unclaimed.
