# Final week-run controller revision

The first durable launch reached one lane's 1 GiB RSS cap after about a minute while the other three lanes were well below their limits. Its records are retained in window-week-sep19, with STOP present and its old configuration no longer loaded.

The optional skip_memory_limited_windows policy now stops and archives only an oversized window, records it as inconclusive, and refills that slot. Other lanes continue. The aggregate 4 GiB guard, 1 GiB per-group cap, 12 GiB free-disk floor, 1 GiB output cap and original September 26 09:58:27 UTC deadline are unchanged. Candidate/error precedence is unchanged. A real two-lane regression first failed, then all 22 controller tests passed; the narrow read-only review found no blocker. The guardian is identical to the reviewed/tested second revision.

Executables, seed and Rust source remain pinned copies in window-week-sep19-artifacts. A separate v3 smoke forces lower per-group memory caps before the final launch to exercise continuing healthy peers and replacing oversized windows.
