# Independent Terra review and validation

Reviewer /root/core_distance_review found no numerical correctness blocker. Checked exact core-distance constraints (immutable differences included, row excluded), feasibility and non-worsening conditions, native result metadata/Python revalidation, frozen parent/seed pairing, separate retention strata, explicit opt-in continuous mode, legacy finite deadlines, and guard/candidate paths. Reviewed Rust/Python sources match the frozen runtime source hashes. Review did not itself rerun suites or assess live launch; main verification covers those separately.

Important hygiene concern: cargo fmt reformatted 23 unrelated research source files; exact list in 2026-09-27-core-distance-rust-report.md. No worker source paths touched. No restore attempted without authoritative pre-format copies that preserve prior user changes. Not a numerical-launch blocker with the frozen tested binary, but do not treat workspace as a clean scoped diff.

Minor hardening suggestion: Python could type-check before/f0/f1 as integers. Pinned native outputs emit integers and current checks validate delta, count, distance and immutability. Deferred; no untrusted external result feed.

Main verification: all **112 Python tests** passed; all **31 release wmaxsat_pilot tests** passed, including existing counting/objective fixtures and new independent brute-force core-distance tests. Full Cargo suite attempted once: known unrelated hoist_carry_validate compile errors (carry_forward argument/tuple return API drift) remain. Existing worker compiler warnings remain. No fixes to unrelated engine/harness code were attempted.

Primitive-notebook oracle independently confirmed a two-core-edge smoke intermediate at **26,506 = 12,825 red +13,681 blue**, SHA256 5a633b973985018c3ecaa79da25602ab7d9611545706c67be3e957e1cee6d945. It is worse than verified incumbent25,439, not a record or bound witness. Machine-readable evidence in results/core-distance-sep27-smoke-primitive-verification.json.
