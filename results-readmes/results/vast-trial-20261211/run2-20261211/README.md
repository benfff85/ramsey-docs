# Vast run 2 tools (12-11), copied from the session scratchpad
They are reference copies. The paths inside (the scratchpad `vast-run2/` dir, the staging dir on the NVMe) are
hardcoded; edit `common.sh` and the `. …/common.sh` lines to reuse them.

- `launch.sh`: rent, boot (a stop while loading is ignored), upload `make_run_bundle.sh`'s bundle, setup, 90-s
  gate, `drive.sh`.
  - Env: `BID` (unset = on demand), `DISK`, `TTL_SECS`, `DRIVE_C`, `DRIVE_L`, `MIN_PER_THREAD`.
- `pull_loop.sh`: `pull.sh` every 5 min.
- `finisher2.sh`: per ended tree, wait for a pull that started after the end, classify the outcome from the staged log
  (`outcome.sh`), then:
  - closed: `finish_tree.sh`;
  - open: `merge_tree.sh --open`;
  - zero: an alert, never merged.
- `stopper2.sh`: STOP at the target time, then SIGTERM, final pulls, `--partial` merges and destroy.
  - Env: `TARGET_SECS`, `HARD_SECS`, `BOX_DESC`.
- `watch.sh`: a de-duplicating Monitor feed, including a staged-log ZERO scan.
- **Superseded:** `finisher.sh`, `stopper.sh` and `open_handler.sh`. They keyed on `drive.sh`'s "exit N", which was
  always 0 before the 12-11 fix.
