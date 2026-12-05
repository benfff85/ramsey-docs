# Week-long window campaign — reviewed second revision

This revision retains the first smoke's immutable CLEANUP_ERROR evidence and does not restart it. It adds bounded fresh-snapshot verification of transient macOS EPERM cleanup states and preserves positive solver exit errors even when lifeline EOF races with exit. Controller, guardian, native solver, Z3 and seed are pinned by the config. The unchanged solver, Z3, source and seed are reused from the neighboring window-week-sep19-artifacts directory.

Reviewed changes: per-slot color/pattern rotation, error/candidate preservation across lanes, SIGTERM recovery within the original deadline, and strict live-group cleanup. Memory-limit retries are intentional 10-minute cooldowns, with the same sampled limits and new windows; they do not extend the deadline.
