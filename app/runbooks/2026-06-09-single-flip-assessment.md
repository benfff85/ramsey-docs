# Single-Edge-Flip Assessment Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** One-time census of all 39,621 single-edge flips on graph 8319 (campaign 2's best: 775,842 cliques, 282v) to determine whether the never-searched 1-flip neighborhood contains any improvement, and to capture the full delta landscape as a diagnostic artifact.

**Architecture:** A standalone offline Rust binary in `ramsey-worker-rust/src/bin/` (modeled on the existing `vreduce_analysis.rs`). It reads the graph bitstring from a text file (exported from MySQL via CLI — no DB driver, no Redis, no middleware), computes an exact delta for every edge using the existing edge-seeded Bron-Kerbosch primitive (`get_new_cliques`), and writes a sorted CSV plus a stdout summary. Two built-in self-checks make the run self-validating: a participation-sum invariant (`sum(destroyed) == C(8,2) × base_count`) and a full-recount verification of the best flip.

**Tech Stack:** Rust (existing `ramsey-worker-rust` crate, zero new dependencies), MySQL CLI for the one-time export.

**Context for the engineer (read first):**
- The exhaustive engine has only ever searched balanced (red, blue) pair flips. Single flips are structurally unsearched. Graph 8319 is the converged best: 19,810 red / 19,811 blue edges, 775,842 monochromatic 8-cliques.
- The delta of flipping edge `e` is exact via two seeded-BK calls: pre-flip `get_new_cliques(g, 8, [e])` counts cliques *containing e in its current color* (destroyed by the flip); post-flip the same call counts cliques *containing e in its new color* (created). `delta = created − destroyed`. This is the same pattern as `evaluate_pair_delta` in `ramsey-worker-rust/src/tabu.rs`, reduced to one edge.
- Repos are **separate git repositories**: code goes in `ramsey-worker-rust`, the findings doc goes in `ramsey-mw`. Run git commands in the correct directory.
- Expected runtime of the real run: ~5–10 min (one comprehensive BK pass ~1–4 min, then 39,621 evals at ~2–4 ms each). All local, $0.

---

### Task 1: Scaffold the bin with failing tests

**Files:**
- Create: `ramsey-worker-rust/src/bin/single_flip_assessment.rs`

- [ ] **Step 1: Create a feature branch in ramsey-worker-rust**

```bash
cd ramsey/ramsey-worker-rust
git checkout main && git pull
git checkout -b feat/single-flip-assessment
```

- [ ] **Step 2: Create the bin file with imports, a main stub, and the unit tests (no `evaluate_single_flip` yet — tests must fail to compile)**

Create `ramsey-worker-rust/src/bin/single_flip_assessment.rs` with exactly:

```rust
// One-off assessment binary: exact delta census of all single-edge flips.
//
// Usage: single_flip_assessment <edge_data_file> <output_csv> [vertex_count] [clique_size]
//
// Reads a graph bitstring from <edge_data_file> (exported from MySQL `graph.edge_data`),
// evaluates the exact clique-count delta of flipping each edge individually, and writes
// a CSV sorted by delta ascending plus a summary to stderr. Self-validates via the
// participation-sum invariant and a full-recount verification of the best flip.
//
// Context: the exhaustive engine only searches balanced (red, blue) pair flips, so the
// 1-flip neighborhood has never been examined. See
// ramsey-mw/docs/investigations/single-flip-assessment.md for findings.

use std::env;
use std::fs;
use std::io::Write;

use ramsey_worker_rust::algorithm::{get_cliques_comprehensive, get_new_cliques};
use ramsey_worker_rust::graph::{Graph, WorkUnitEdge};

const DEFAULT_VERTEX_COUNT: usize = 282;
const DEFAULT_CLIQUE_SIZE: usize = 8;

fn main() {
    let args: Vec<String> = env::args().collect();
    if args.len() < 3 {
        eprintln!(
            "Usage: {} <edge_data_file> <output_csv> [vertex_count] [clique_size]",
            args[0]
        );
        std::process::exit(1);
    }
    // Orchestration implemented in a later task.
    let _ = (&args, fs::read_to_string, Write::flush::<fs::File>);
    todo!("implemented in Task 3");
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn k5_single_flip_destroys_the_only_5_clique() {
        // K5 has exactly 1 red 5-clique. Flipping any edge destroys it and
        // creates nothing (one blue edge cannot form a blue 5-clique).
        let mut g = Graph::from_bitstring(&"1".repeat(10), 5);
        let edge = WorkUnitEdge { vertex_one: 0, vertex_two: 1 };
        let r = evaluate_single_flip(&mut g, 5, &edge);
        assert_eq!(r.destroyed, 1);
        assert_eq!(r.created, 0);
        assert_eq!(r.delta, -1);
        // Graph must be restored to its original state.
        assert_eq!(get_cliques_comprehensive(&mut g, 5), 1);
    }

    #[test]
    fn empty_graph_single_flip_destroys_blue_clique() {
        // The empty 5v graph is a blue K5 (1 blue 5-clique). Flipping any
        // edge to red destroys it.
        let mut g = Graph::from_bitstring(&"0".repeat(10), 5);
        let edge = WorkUnitEdge { vertex_one: 2, vertex_two: 4 };
        let r = evaluate_single_flip(&mut g, 5, &edge);
        assert_eq!(r.destroyed, 1);
        assert_eq!(r.created, 0);
        assert_eq!(r.delta, -1);
    }

    #[test]
    fn single_flip_delta_matches_full_recount_on_small_graphs() {
        // Gold test: for every edge of several fixed 6v graphs at clique_size 4,
        // the incremental delta must exactly equal the full-recount difference.
        // Mirrors evaluate_pair_delta_matches_full_recount in tabu.rs.
        let cases = [
            "000000000000000",
            "111111111111111",
            "101010101010101",
            "110011001100110",
            "111000111000111",
            "010101010101010",
        ];
        for bits in cases {
            let mut g = Graph::from_bitstring(bits, 6);
            let base = get_cliques_comprehensive(&mut g, 4);
            for i in 0..6u16 {
                for j in (i + 1)..6u16 {
                    let edge = WorkUnitEdge { vertex_one: i, vertex_two: j };
                    let r = evaluate_single_flip(&mut g, 4, &edge);
                    g.flip_edges(std::slice::from_ref(&edge));
                    let flipped = get_cliques_comprehensive(&mut g, 4);
                    g.flip_edges(std::slice::from_ref(&edge));
                    assert_eq!(
                        base + r.delta,
                        flipped,
                        "bits={bits} edge=({i},{j}): base={base} delta={} recount={flipped}",
                        r.delta
                    );
                    assert_eq!(r.delta, r.created - r.destroyed);
                }
            }
        }
    }
}
```

- [ ] **Step 3: Run the tests to verify they fail**

```bash
cd ramsey/ramsey-worker-rust
cargo test --bin single_flip_assessment 2>&1 | tail -20
```

Expected: **compile error** — `cannot find function evaluate_single_flip in this scope` (and `SingleFlipResult` not found). This is the failing-test state.

---

### Task 2: Implement `evaluate_single_flip`

**Files:**
- Modify: `ramsey-worker-rust/src/bin/single_flip_assessment.rs`

- [ ] **Step 1: Add the result struct and function**

Insert between the `const` declarations and `fn main()`:

```rust
/// Exact effect of flipping a single edge on the monochromatic clique count.
struct SingleFlipResult {
    destroyed: i32,
    created: i32,
    delta: i32,
}

/// Exact single-flip delta via two edge-seeded Bron-Kerbosch calls — the
/// 1-edge reduction of `evaluate_pair_delta` in tabu.rs. Pre-flip call counts
/// cliques containing the edge in its current color (destroyed by flipping);
/// post-flip call counts cliques containing it in its new color (created).
/// The graph is restored before returning.
fn evaluate_single_flip(
    graph: &mut Graph,
    clique_size: usize,
    edge: &WorkUnitEdge,
) -> SingleFlipResult {
    let edges = std::slice::from_ref(edge);
    let destroyed = get_new_cliques(graph, clique_size, edges);
    graph.flip_edges(edges);
    let created = get_new_cliques(graph, clique_size, edges);
    graph.flip_edges(edges);
    SingleFlipResult {
        destroyed,
        created,
        delta: created - destroyed,
    }
}
```

- [ ] **Step 2: Run the tests to verify they pass**

```bash
cargo test --bin single_flip_assessment
```

Expected: `test result: ok. 3 passed; 0 failed` (tests `k5_single_flip_destroys_the_only_5_clique`, `empty_graph_single_flip_destroys_blue_clique`, `single_flip_delta_matches_full_recount_on_small_graphs`).

- [ ] **Step 3: Run the full crate test suite to confirm no regressions**

```bash
cargo test 2>&1 | tail -5
```

Expected: all pre-existing tests (32+) still pass; 3 new tests added; 0 failures.

- [ ] **Step 4: Commit**

```bash
git add src/bin/single_flip_assessment.rs
git commit -m "feat: single-flip delta evaluation with exact-recount tests

Co-Authored-By: Claude Fable 5 <noreply@anthropic.com>"
```

---

### Task 3: Implement the main orchestration (census loop, CSV, summary, self-checks)

**Files:**
- Modify: `ramsey-worker-rust/src/bin/single_flip_assessment.rs` (replace the `fn main()` stub)

- [ ] **Step 1: Replace the entire `fn main()` stub with the real implementation**

```rust
struct FlipRow {
    v1: usize,
    v2: usize,
    is_red: bool,
    destroyed: i32,
    created: i32,
    delta: i32,
}

fn main() {
    let args: Vec<String> = env::args().collect();
    if args.len() < 3 {
        eprintln!(
            "Usage: {} <edge_data_file> <output_csv> [vertex_count] [clique_size]",
            args[0]
        );
        std::process::exit(1);
    }
    let edge_file = &args[1];
    let out_file = &args[2];
    let vertex_count: usize = args
        .get(3)
        .map(|s| s.parse().expect("vertex_count must be an integer"))
        .unwrap_or(DEFAULT_VERTEX_COUNT);
    let clique_size: usize = args
        .get(4)
        .map(|s| s.parse().expect("clique_size must be an integer"))
        .unwrap_or(DEFAULT_CLIQUE_SIZE);

    let edge_data = fs::read_to_string(edge_file)
        .unwrap_or_else(|e| panic!("failed to read {}: {}", edge_file, e))
        .trim()
        .to_string();
    let expected_len = vertex_count * (vertex_count - 1) / 2;
    assert_eq!(
        edge_data.len(),
        expected_len,
        "expected edge_data length {} for {}v, got {}",
        expected_len,
        vertex_count,
        edge_data.len()
    );

    let red_edges = edge_data.chars().filter(|&c| c == '1').count();
    eprintln!(
        "Graph: {}v, clique_size={}, red={}, blue={}",
        vertex_count,
        clique_size,
        red_edges,
        expected_len - red_edges
    );

    let mut graph = Graph::from_bitstring(&edge_data, vertex_count);

    eprintln!("Computing base clique count (comprehensive BK)...");
    let t0 = std::time::Instant::now();
    let base_count = get_cliques_comprehensive(&mut graph, clique_size);
    eprintln!(
        "  base_count={} in {:.1}s",
        base_count,
        t0.elapsed().as_secs_f64()
    );

    // Census: evaluate every single-edge flip.
    let mut rows: Vec<FlipRow> = Vec::with_capacity(expected_len);
    let mut destroyed_sum: i64 = 0;
    let t1 = std::time::Instant::now();
    for i in 0..vertex_count {
        for j in (i + 1)..vertex_count {
            let is_red = graph.adjacency[i].get(j);
            let edge = WorkUnitEdge {
                vertex_one: i as u16,
                vertex_two: j as u16,
            };
            let r = evaluate_single_flip(&mut graph, clique_size, &edge);
            destroyed_sum += r.destroyed as i64;
            rows.push(FlipRow {
                v1: i,
                v2: j,
                is_red,
                destroyed: r.destroyed,
                created: r.created,
                delta: r.delta,
            });
            if rows.len() % 5000 == 0 {
                eprintln!(
                    "  {}/{} edges evaluated ({:.1}s)",
                    rows.len(),
                    expected_len,
                    t1.elapsed().as_secs_f64()
                );
            }
        }
    }
    eprintln!(
        "Census complete: {} edges in {:.1}s",
        rows.len(),
        t1.elapsed().as_secs_f64()
    );

    // Self-check 1: every k-clique contains C(k,2) same-colored edges, so the
    // sum of per-edge destroyed counts must equal C(k,2) * base_count exactly.
    let edges_per_clique = (clique_size * (clique_size - 1) / 2) as i64;
    let expected_sum = edges_per_clique * base_count as i64;
    if destroyed_sum == expected_sum {
        eprintln!(
            "Invariant PASS: sum(destroyed)={} == {}*base_count",
            destroyed_sum, edges_per_clique
        );
    } else {
        eprintln!(
            "Invariant FAIL: sum(destroyed)={} != expected {}",
            destroyed_sum, expected_sum
        );
    }

    // CSV sorted by delta ascending (best flips first).
    rows.sort_by_key(|r| r.delta);
    let mut out = fs::File::create(out_file).expect("create output csv");
    writeln!(out, "vertex_one,vertex_two,color,destroyed,created,delta").unwrap();
    for r in &rows {
        writeln!(
            out,
            "{},{},{},{},{},{}",
            r.v1,
            r.v2,
            if r.is_red { "R" } else { "B" },
            r.destroyed,
            r.created,
            r.delta
        )
        .unwrap();
    }

    // Summary.
    let neg = rows.iter().filter(|r| r.delta < 0).count();
    let zero = rows.iter().filter(|r| r.delta == 0).count();
    let pos = rows.iter().filter(|r| r.delta > 0).count();
    let pct = |p: f64| rows[((rows.len() - 1) as f64 * p) as usize].delta;
    eprintln!("\n=== Single-flip landscape at base_count={} ===", base_count);
    eprintln!("improving (delta<0): {}", neg);
    eprintln!("neutral   (delta=0): {}", zero);
    eprintln!("worsening (delta>0): {}", pos);
    eprintln!(
        "delta: min={} p1={} p5={} p25={} median={} p75={} max={}",
        rows[0].delta,
        pct(0.01),
        pct(0.05),
        pct(0.25),
        pct(0.50),
        pct(0.75),
        rows[rows.len() - 1].delta
    );
    eprintln!("\nTop 20 flips by delta:");
    for r in rows.iter().take(20) {
        eprintln!(
            "  ({},{}) {} destroyed={} created={} delta={:+}",
            r.v1,
            r.v2,
            if r.is_red { "R" } else { "B" },
            r.destroyed,
            r.created,
            r.delta
        );
    }

    // Self-check 2: apply the best flip and verify with a full recount.
    let best = &rows[0];
    let best_edge = WorkUnitEdge {
        vertex_one: best.v1 as u16,
        vertex_two: best.v2 as u16,
    };
    graph.flip_edges(std::slice::from_ref(&best_edge));
    let recount = get_cliques_comprehensive(&mut graph, clique_size);
    graph.flip_edges(std::slice::from_ref(&best_edge));
    let expected_best = base_count + best.delta;
    if recount == expected_best {
        eprintln!(
            "\nBest-flip verification PASS: flipping ({},{}) -> {} (base {} {:+})",
            best.v1, best.v2, recount, base_count, best.delta
        );
    } else {
        eprintln!(
            "\nBest-flip verification FAIL: recount={} expected={}",
            recount, expected_best
        );
    }
    eprintln!("CSV written to {}", out_file);
    eprintln!("Total wall time: {:.1}s", t0.elapsed().as_secs_f64());
}
```

Also delete the now-unused placeholder line `let _ = (&args, fs::read_to_string, Write::flush::<fs::File>);` if it survived the replacement (the new `main` above must not contain it), and remove the `todo!`.

- [ ] **Step 2: Verify it compiles and all tests still pass**

```bash
cargo test --bin single_flip_assessment
```

Expected: `3 passed; 0 failed`, no warnings about unused imports (all of `env`, `fs`, `Write` are used by `main`).

- [ ] **Step 3: End-to-end smoke test on a tiny graph (n=6, k=4 — runs in milliseconds)**

```bash
printf '111000111000111' > /tmp/smoke_6v.txt
cargo run --bin single_flip_assessment -- /tmp/smoke_6v.txt /tmp/smoke_6v.csv 6 4
head -5 /tmp/smoke_6v.csv
```

Expected: runs to completion in under a second; output includes `Invariant PASS` and `Best-flip verification PASS` (these two lines are the self-validating success criteria — exact counts don't matter for the smoke); CSV has header `vertex_one,vertex_two,color,destroyed,created,delta` plus 15 data rows.

- [ ] **Step 4: Commit**

```bash
git add src/bin/single_flip_assessment.rs
git commit -m "feat: single-flip census orchestration with CSV, summary, and self-checks

Co-Authored-By: Claude Fable 5 <noreply@anthropic.com>"
```

---

### Task 4: Run the real assessment against graph 8319

**Files:** none created in-repo (artifacts land in `/tmp`; findings recorded in Task 5)

- [ ] **Step 1: Export graph 8319's bitstring from MySQL and sanity-check it**

```bash
mysql -h 127.0.0.1 -P 36001 -u root -pqazxsw12 -N -B \
  -e "SELECT edge_data FROM \`ramsey-dev\`.graph WHERE graph_id = 8319" \
  > /tmp/graph_8319_edge_data.txt
wc -c /tmp/graph_8319_edge_data.txt
tr -cd '1' < /tmp/graph_8319_edge_data.txt | wc -c
```

Expected: `39622` bytes (39,621 chars + trailing newline; the binary trims it) and exactly `19810` ones (red edges). If MySQL isn't reachable, start the local stack's DB container first (`ramsey-db-mysql` must be up).

- [ ] **Step 2: Build the release binary (LTO fat — expect a few minutes of compile time)**

```bash
cargo build --release --bin single_flip_assessment
```

Expected: clean build, no warnings for the new bin.

- [ ] **Step 3: Run the census (expect ~5–10 minutes total)**

```bash
./target/release/single_flip_assessment \
  /tmp/graph_8319_edge_data.txt /tmp/single_flip_8319.csv \
  2>&1 | tee /tmp/single_flip_8319_summary.txt
```

Hard success criteria, in order of appearance:
1. `Graph: 282v, clique_size=8, red=19810, blue=19811`
2. `base_count=775842` — **must equal the MySQL `clique_count` for graph 8319 exactly.** If it doesn't, stop: either the export grabbed the wrong row or there is a counting bug. Do not interpret deltas from a run whose base count is wrong.
3. `Invariant PASS: sum(destroyed)=21723576 == 28*base_count` (28 × 775,842 = 21,723,576)
4. `Best-flip verification PASS`

- [ ] **Step 4: Capture the headline numbers**

From `/tmp/single_flip_8319_summary.txt` record: improving/neutral/worsening counts, the delta percentiles line, the top-20 list, and total wall time. Keep both `/tmp` artifacts for Task 5.

---

### Task 5: Record findings in the investigations docs

**Files:**
- Create: `ramsey-mw/docs/investigations/single-flip-assessment.md` (separate repo — note the `cd`)

- [ ] **Step 1: Create a docs branch in ramsey-mw**

```bash
cd ramsey/ramsey-mw
git checkout main && git pull
git checkout -b docs/single-flip-assessment
```

- [ ] **Step 2: Write the findings doc**

Create `docs/investigations/single-flip-assessment.md` from this template, replacing every `«…»` with the actual values from `/tmp/single_flip_8319_summary.txt`:

```markdown
# Single-Edge-Flip Assessment — Graph 8319

**Date:** «run date, e.g. 2026-06-09»
**Author:** the owner + Claude
**Status:** Complete — one-time census of the 1-flip neighborhood at the campaign 2 convergence point

**Related documents:**
- `may-2026-next-steps.md` — roadmap context
- `tabu-search-investigation.md` — retirement of the last trajectory-based method
- Tool: `ramsey-worker-rust/src/bin/single_flip_assessment.rs`

---

## Why

Campaign 2 converged to a balanced-pair 2-flip local minimum at stage 8319
(775,842 cliques; May 24 produced six full ~392M-pair exhaustions with zero
improvements). The engine's move space is structurally red×blue pairs
(`totalPairs = redCount × blueCount`), so the 39,621 single-edge flips have
never been evaluated. The balance invariant (|R−B| ∈ {0,1}) is a heuristic
prior, not a problem constraint — and since graph 8319 has one more blue edge
than red, any **blue→red** single flip keeps |R−B| = 1, staying inside the
system's own balance convention.

## Method

Standalone offline binary (`single_flip_assessment`), exact per-edge delta via
two edge-seeded Bron-Kerbosch calls (the 1-edge reduction of tabu's
`evaluate_pair_delta`). Self-validated: sum-of-destroyed invariant
(= 28 × base count) and full-recount verification of the best flip. Base count
verified equal to MySQL's stored clique_count (775,842).

## Results

| Metric | Value |
|--------|-------|
| Edges evaluated | 39,621 |
| Improving (delta < 0) | «n» |
| Neutral (delta = 0) | «n» |
| Worsening (delta > 0) | «n» |
| Min delta | «n» |
| Delta percentiles (p1/p5/p25/median/p75/max) | «…» |
| Invariant / best-flip verification | «PASS/PASS» |
| Wall time | «n s» |

Top flips by delta:

«paste the top-20 block from the run summary»

## Interpretation

«Pick the branch that matches the data and delete the others:»

- **Improvements found:** the balanced-pair constraint was hiding progress.
  Immediate follow-ups: (a) if any improving flip is blue→red it can be applied
  directly without violating the balance convention; (b) prioritize adding
  SINGLE_FLIP and same-color-pair enumeration to the engine before restarting
  the fleet.
- **No improvements, but neutral flips exist:** the minimum is strict but sits
  on a plateau with «n» free sideways moves (blue→red ones preserve balance).
  These are candidate diversification moves and starting points for
  neutral-walk exploration.
- **All deltas positive:** graph 8319 is a strict local minimum in the full
  1-flip neighborhood. The wall is real even without the balance constraint at
  radius 1; proceed to same-color pairs, vertex-row re-optimization, and
  windowed MaxSAT per the June path-forward discussion.

## Artifacts

- Full census CSV: «where you archived /tmp/single_flip_8319.csv, e.g. copied next to this doc or into MySQL»
- Run summary: «where you archived /tmp/single_flip_8319_summary.txt»
```

- [ ] **Step 3: Commit the doc**

```bash
git add docs/investigations/single-flip-assessment.md
git commit -m "docs: single-flip census of graph 8319 (1-flip neighborhood assessment)

Co-Authored-By: Claude Fable 5 <noreply@anthropic.com>"
```

---

## Self-review notes

- **Spec coverage:** one-time check ✓ (no engine/compose/Redis changes anywhere); single flips ✓ (all 39,621); graph 8319 ✓ (export step pins the id and cross-checks count and balance).
- **Correctness anchors:** unit tests prove delta == full-recount on every edge of 6 small graphs; the real run independently re-proves itself via the invariant (28 × base) and the best-flip recount, and pins `base_count` to the MySQL value.
- **Type consistency:** `SingleFlipResult { destroyed, created, delta }` (Task 2) is consumed by `main` (Task 3) with those exact field names; `evaluate_single_flip(&mut Graph, usize, &WorkUnitEdge)` signature identical in tests and main.
- **The `«…»` markers in Task 5 are run-result recording slots**, fillable only after Task 4 executes — not implementation placeholders.
- **Deliberately out of scope (YAGNI):** parallelism (run is ~minutes single-threaded), CliqueCollection reuse, MySQL driver, applying any found improvement to the live system, PR creation (use superpowers:finishing-a-development-branch when done).
