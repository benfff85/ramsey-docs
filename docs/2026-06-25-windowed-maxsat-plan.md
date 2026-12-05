# Windowed Complete-MaxSAT Move-Finder — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build `wmaxsat_pilot`, a research tool that re-colors a small window of edges on a 282-vertex graph to a *proven* MaxSAT optimum (via z3), to find mono-8-clique improvements local search missed — or certify the window is locked.

**Architecture:** A single Rust binary in the `single-flip-check` research crate, reusing the worker crate's `Graph` / `get_all_cliques` / `get_cliques_comprehensive`. Everything is bitstring-centric. For a window `F` of free edges, build per-color "optimistic" graphs (free edges forced to that color), enumerate the monochromatic K8s that touch `F` via the worker's clique enumerator, emit each as a soft clause in SMT-LIB2, solve to optimum with z3, splice the result back, and confirm with a full clique recount.

**Tech Stack:** Rust (edition 2024), `ramsey_worker_rust` path-dep, `rand` (already a transitive dep via the worker crate; if not resolvable, add `rand = "0.10"` to `single-flip-check/Cargo.toml`), z3 (CLI on PATH; complete weighted MaxSAT via `assert-soft`).

## Global Constraints

- `single-flip-check` is **NOT a git repo** — do **not** run `git` here, do **not** commit. Each task's checkpoint is `cargo test --bin wmaxsat_pilot` green (and a clean `cargo build`), not a commit.
- Do **not** touch any app repo (`ramsey-mw`, `ramsey-worker-rust`, `ramsey-queue-manager`, `ramsey-ui`). Reuse the worker crate read-only via the existing path-dep.
- Reuse, do not reimplement: `ramsey_worker_rust::graph::Graph` (`from_bitstring(&str, usize)`, `pub adjacency: Vec<BitMatrix>`, `pub vertex_count: usize`, `to_bitstring()`), `ramsey_worker_rust::algorithm::{get_all_cliques, get_cliques_comprehensive}`.
- Bitstring layout (upper-triangular, shared with the worker): edge `(u,v)`, `u<v`, is at index `u*(n-1) - u*(u+1)/2 + v - 1`; `'1'` = red (adjacent), `'0'` = blue.
- z3 must be on PATH (`z3 --version` works). Solver output is a cross-check only; the **clique recount is the source of truth** for every reported delta.
- This plan covers **Phase 1 only** (minimize mono-8 on a 282-graph, all-soft clauses). Phase 2 (mono-8-free 281-base hunt: hard mono-8=0 + soft mono-7) is a separate follow-on plan that reuses these same functions.
- Build/run the binary directly (`./target/release/wmaxsat_pilot ...`) for parallel shards; run `nice -n 15` when alongside the live grind. Reference graph: `results/graph8644.txt` (25,840 mono-8).

---

### Task 1: Scaffold binary + window/variable mapping

**Files:**
- Create: `single-flip-check/src/bin/wmaxsat_pilot.rs`
- Test: inline `#[cfg(test)] mod tests` in the same file

**Interfaces:**
- Produces: `fn edge_index(u: usize, v: usize, n: usize) -> usize`; `struct VarMap { free: Vec<(usize,usize)>, index: HashMap<(usize,usize), usize> }` with `VarMap::new(free: Vec<(usize,usize)>) -> VarMap`, `.len() -> usize`, `.var(u: usize, v: usize) -> Option<usize>` (variable index is the position in `free`, 0-based).

- [ ] **Step 1: Write the failing test**

```rust
// at the bottom of single-flip-check/src/bin/wmaxsat_pilot.rs
#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn edge_index_matches_layout() {
        // n=5 upper-triangular order: (0,1)=0,(0,2)=1,(0,3)=2,(0,4)=3,(1,2)=4,...
        assert_eq!(edge_index(0, 1, 5), 0);
        assert_eq!(edge_index(0, 4, 5), 3);
        assert_eq!(edge_index(1, 2, 5), 4);
        assert_eq!(edge_index(3, 4, 5), 9);
    }

    #[test]
    fn varmap_is_bijective_and_order_independent() {
        let vm = VarMap::new(vec![(0, 1), (2, 3), (1, 4)]);
        assert_eq!(vm.len(), 3);
        assert_eq!(vm.var(0, 1), Some(0));
        assert_eq!(vm.var(2, 3), Some(1));
        assert_eq!(vm.var(1, 4), Some(2));
        // lookup is order-independent on the pair
        assert_eq!(vm.var(4, 1), Some(2));
        assert_eq!(vm.var(0, 2), None);
    }
}
```

- [ ] **Step 2: Run test to verify it fails**

Run: `cd single-flip-check && cargo test --bin wmaxsat_pilot`
Expected: FAIL to compile — `cannot find function edge_index` / `cannot find type VarMap`.

- [ ] **Step 3: Write minimal implementation**

```rust
// top of single-flip-check/src/bin/wmaxsat_pilot.rs
use std::collections::HashMap;

/// Upper-triangular index of edge (u,v), matching the worker's bitstring layout.
fn edge_index(u: usize, v: usize, n: usize) -> usize {
    let (a, b) = if u < v { (u, v) } else { (v, u) };
    a * (n - 1) - a * (a + 1) / 2 + b - 1
}

/// Maps free edges <-> dense variable indices (0-based = position in `free`).
struct VarMap {
    free: Vec<(usize, usize)>,
    index: HashMap<(usize, usize), usize>,
}

impl VarMap {
    fn new(free: Vec<(usize, usize)>) -> VarMap {
        let mut index = HashMap::new();
        let norm: Vec<(usize, usize)> = free
            .into_iter()
            .map(|(u, v)| if u < v { (u, v) } else { (v, u) })
            .collect();
        for (i, &e) in norm.iter().enumerate() {
            index.insert(e, i);
        }
        VarMap { free: norm, index }
    }
    fn len(&self) -> usize {
        self.free.len()
    }
    fn var(&self, u: usize, v: usize) -> Option<usize> {
        let key = if u < v { (u, v) } else { (v, u) };
        self.index.get(&key).copied()
    }
}

fn main() {
    let args: Vec<String> = std::env::args().collect();
    eprintln!(
        "wmaxsat_pilot — windowed complete-MaxSAT move-finder\n\
         usage: {} <anchor|window|sweep> ...",
        args.first().map(|s| s.as_str()).unwrap_or("wmaxsat_pilot")
    );
}
```

- [ ] **Step 4: Run tests to verify they pass**

Run: `cargo test --bin wmaxsat_pilot`
Expected: PASS (2 tests). Also run `cargo build --bin wmaxsat_pilot` — compiles clean.

- [ ] **Step 5: Checkpoint**

`cargo test --bin wmaxsat_pilot` green and `cargo build --bin wmaxsat_pilot` clean. (No commit — not a git repo.)

---

### Task 2: Optimistic clause enumeration + f₀ cross-check

This is the correctness core. A clause is one potential monochromatic K-clique touching the window; it must agree exactly with an independent clique count.

**Files:**
- Modify: `single-flip-check/src/bin/wmaxsat_pilot.rs`
- Test: inline tests

**Interfaces:**
- Consumes: `VarMap`, `edge_index`, `ramsey_worker_rust::{graph::Graph, algorithm::get_all_cliques}`.
- Produces:
  - `struct Clause { vars: Vec<usize>, color_red: bool, hard: bool }`
  - `fn optimistic_bitstring(base: &str, n: usize, free: &[(usize,usize)], red: bool) -> String`
  - `fn enumerate_clauses(base_bits: &str, n: usize, vm: &VarMap, k: usize) -> Vec<Clause>`
  - `fn current_violations(base_bits: &str, n: usize, clauses: &[Clause], vm: &VarMap) -> usize`
  - `fn mono_k_touching_free(base_bits: &str, n: usize, vm: &VarMap, k: usize) -> usize`

- [ ] **Step 1: Write the failing test**

```rust
// add inside mod tests
// A 9-vertex graph; we minimize mono-4-cliques (k=4) so counts are small and checkable.
// Build a deterministic graph: edge (u,v) red iff (u*v + u + v) % 3 == 0.
fn sample_bits(n: usize) -> String {
    let mut s = String::new();
    for u in 0..n {
        for v in (u + 1)..n {
            s.push(if (u * v + u + v) % 3 == 0 { '1' } else { '0' });
        }
    }
    s
}

#[test]
fn f0_equals_independent_mono_k_through_window() {
    let n = 9;
    let k = 4;
    let bits = sample_bits(n);
    // Window: a handful of edges.
    let vm = VarMap::new(vec![(0, 1), (1, 2), (3, 4), (5, 6), (2, 7)]);

    let clauses = enumerate_clauses(&bits, n, &vm, k);
    let f0 = current_violations(&bits, n, &clauses, &vm);
    let independent = mono_k_touching_free(&bits, n, &vm, k);

    assert_eq!(
        f0, independent,
        "clauses violated at the current coloring must equal mono-{k} cliques through the window"
    );
}

#[test]
fn flipping_a_window_edge_changes_violations_consistently() {
    // After flipping every free edge to the opposite color, recounting the actual
    // graph's mono-k-through-window must equal the violations of the clause set
    // evaluated at that new assignment (sanity that clauses model both colors).
    let n = 9;
    let k = 4;
    let bits = sample_bits(n);
    let vm = VarMap::new(vec![(0, 1), (1, 2), (3, 4), (5, 6), (2, 7)]);
    let clauses = enumerate_clauses(&bits, n, &vm, k);

    // flip all free edges
    let flipped: Vec<Option<bool>> = (0..vm.len())
        .map(|i| {
            let (u, v) = vm.free[i];
            Some(bits.as_bytes()[edge_index(u, v, n)] != b'1') // opposite of current
        })
        .collect();
    let new_bits = apply_assignment(&bits, n, &vm, &flipped);

    let viol_via_clauses = clauses
        .iter()
        .filter(|c| c.vars.iter().all(|&vi| flipped[vi] == Some(c.color_red)))
        .count();
    let viol_via_recount = mono_k_touching_free(&new_bits, n, &vm, k);
    assert_eq!(viol_via_clauses, viol_via_recount);
}
```

(`apply_assignment` is defined below in this task's Step 3 and reused by Tasks 4–6.)

- [ ] **Step 2: Run test to verify it fails**

Run: `cargo test --bin wmaxsat_pilot`
Expected: FAIL — `cannot find function enumerate_clauses` etc.

- [ ] **Step 3: Write minimal implementation**

```rust
// add near the top imports
use ramsey_worker_rust::algorithm::get_all_cliques;
use ramsey_worker_rust::graph::Graph;

#[derive(Clone, Debug)]
struct Clause {
    vars: Vec<usize>,   // free-variable indices
    color_red: bool,    // the monochromatic color this clique would take
    hard: bool,         // Phase 1: always false
}

/// Copy of `base`, with every free edge forced to `red` (or blue).
fn optimistic_bitstring(base: &str, n: usize, free: &[(usize, usize)], red: bool) -> String {
    let mut bytes = base.as_bytes().to_vec();
    let c = if red { b'1' } else { b'0' };
    for &(u, v) in free {
        bytes[edge_index(u, v, n)] = c;
    }
    String::from_utf8(bytes).unwrap()
}

fn clique_free_vars(clique: &[usize], vm: &VarMap) -> Vec<usize> {
    let mut vars = Vec::new();
    for i in 0..clique.len() {
        for j in (i + 1)..clique.len() {
            if let Some(vi) = vm.var(clique[i], clique[j]) {
                vars.push(vi);
            }
        }
    }
    vars.sort_unstable();
    vars.dedup();
    vars
}

/// One soft clause per potential monochromatic k-clique that touches the window.
fn enumerate_clauses(base_bits: &str, n: usize, vm: &VarMap, k: usize) -> Vec<Clause> {
    let mut clauses = Vec::new();
    for color_red in [true, false] {
        let opt = optimistic_bitstring(base_bits, n, &vm.free, color_red);
        let mut g = Graph::from_bitstring(&opt, n);
        let cliques = get_all_cliques(&mut g, k); // both colors of the optimistic graph
        for s in &cliques {
            // keep only cliques of THIS color (one edge classifies the whole clique)
            let is_red = g.adjacency[s[0]].get(s[1]);
            if is_red != color_red {
                continue;
            }
            let vars = clique_free_vars(s, vm);
            if vars.is_empty() {
                continue; // doesn't touch the window -> constant
            }
            clauses.push(Clause { vars, color_red, hard: false });
        }
    }
    clauses
}

/// How many clauses are violated at the graph's *current* coloring.
fn current_violations(base_bits: &str, n: usize, clauses: &[Clause], vm: &VarMap) -> usize {
    let bytes = base_bits.as_bytes();
    clauses
        .iter()
        .filter(|c| {
            c.vars.iter().all(|&vi| {
                let (u, v) = vm.free[vi];
                (bytes[edge_index(u, v, n)] == b'1') == c.color_red
            })
        })
        .count()
}

/// Independent count: actual monochromatic k-cliques of the graph that touch the window.
fn mono_k_touching_free(base_bits: &str, n: usize, vm: &VarMap, k: usize) -> usize {
    let mut g = Graph::from_bitstring(base_bits, n);
    let cliques = get_all_cliques(&mut g, k);
    cliques
        .iter()
        .filter(|s| !clique_free_vars(s, vm).is_empty())
        .count()
}

/// Apply a (possibly partial) assignment to the free edges; unset vars keep
/// their current color. Returns the new bitstring. (Defined here; reused by Tasks 4–6.)
fn apply_assignment(base_bits: &str, n: usize, vm: &VarMap, assign: &[Option<bool>]) -> String {
    let mut bytes = base_bits.as_bytes().to_vec();
    for (vi, &(u, v)) in vm.free.iter().enumerate() {
        if let Some(red) = assign.get(vi).copied().flatten() {
            bytes[edge_index(u, v, n)] = if red { b'1' } else { b'0' };
        }
    }
    String::from_utf8(bytes).unwrap()
}
```

- [ ] **Step 4: Run tests to verify they pass**

Run: `cargo test --bin wmaxsat_pilot`
Expected: PASS (4 tests total). If `f0_equals_independent...` fails, the enumerator and the independent recount disagree — debug the enumerator before proceeding (do not weaken the test).

- [ ] **Step 5: Checkpoint**

`cargo test --bin wmaxsat_pilot` green.

---

### Task 3: SMT-LIB2 emission + z3 solve + model parse

**Files:**
- Modify: `single-flip-check/src/bin/wmaxsat_pilot.rs`
- Test: inline tests (one pure unit test for the string; one integration test that shells out to z3)

**Interfaces:**
- Consumes: `Clause`.
- Produces:
  - `fn to_smtlib2(clauses: &[Clause], nvars: usize) -> String`
  - `fn solve_z3(smt: &str) -> Vec<Option<bool>>` (length `nvars`; `None` = z3 left it unconstrained)

- [ ] **Step 1: Write the failing test**

```rust
// add inside mod tests
#[test]
fn smtlib2_has_decls_and_soft_clauses() {
    let clauses = vec![
        Clause { vars: vec![0, 2], color_red: true, hard: false },  // (or (not x1) (not x3))
        Clause { vars: vec![1], color_red: false, hard: false },     // (assert-soft x2 ...)
    ];
    let s = to_smtlib2(&clauses, 3);
    assert!(s.contains("(declare-const x1 Bool)"));
    assert!(s.contains("(declare-const x3 Bool)"));
    assert!(s.contains("(assert-soft (or (not x1) (not x3)) :weight 1)"));
    assert!(s.contains("(assert-soft x2 :weight 1)"));
    assert!(s.contains("(check-sat)"));
    assert!(s.contains("(get-model)"));
}

#[test]
fn z3_minimizes_a_tiny_instance() {
    // Two soft clauses both want x1 = blue (false): (assert-soft (not x1)) twice.
    // Optimum: x1 = false, zero penalty.
    let clauses = vec![
        Clause { vars: vec![0], color_red: true, hard: false },
        Clause { vars: vec![0], color_red: true, hard: false },
    ];
    let s = to_smtlib2(&clauses, 1);
    let model = solve_z3(&s);
    assert_eq!(model.len(), 1);
    assert_eq!(model[0], Some(false), "z3 should set x1 = blue to satisfy both soft clauses");
}
```

- [ ] **Step 2: Run test to verify it fails**

Run: `cargo test --bin wmaxsat_pilot`
Expected: FAIL — `cannot find function to_smtlib2` / `solve_z3`.

- [ ] **Step 3: Write minimal implementation**

```rust
// add near imports
use std::io::Write;
use std::process::Command;

/// SMT-LIB2 with one assert-soft per clause. A clause for color red over vars
/// {i,j} forbids "all those edges red" -> (or (not xi) (not xj)); for blue it
/// forbids "all blue" -> (or xi xj). Penalty 1 when the clause is false (i.e.
/// the clique is monochromatic), so minimizing = minimizing mono-k through F.
fn to_smtlib2(clauses: &[Clause], nvars: usize) -> String {
    let mut s = String::new();
    s.push_str("(set-option :produce-models true)\n");
    for i in 0..nvars {
        s.push_str(&format!("(declare-const x{} Bool)\n", i + 1));
    }
    for c in clauses {
        let lits: Vec<String> = c
            .vars
            .iter()
            .map(|&vi| {
                if c.color_red {
                    format!("(not x{})", vi + 1)
                } else {
                    format!("x{}", vi + 1)
                }
            })
            .collect();
        let body = if lits.len() == 1 {
            lits[0].clone()
        } else {
            format!("(or {})", lits.join(" "))
        };
        if c.hard {
            s.push_str(&format!("(assert {})\n", body));
        } else {
            s.push_str(&format!("(assert-soft {} :weight 1)\n", body));
        }
    }
    s.push_str("(check-sat)\n(get-model)\n");
    s
}

/// Write the SMT-LIB2 to a temp file, run z3, parse the model.
fn solve_z3(smt: &str) -> Vec<Option<bool>> {
    let nvars = smt.matches("(declare-const x").count();
    let path = std::env::temp_dir().join(format!(
        "wmaxsat_{}_{}.smt2",
        std::process::id(),
        std::time::SystemTime::now()
            .duration_since(std::time::UNIX_EPOCH)
            .unwrap()
            .as_nanos()
    ));
    {
        let mut f = std::fs::File::create(&path).expect("create temp smt2");
        f.write_all(smt.as_bytes()).expect("write smt2");
    }
    let out = Command::new("z3")
        .arg(path.to_str().unwrap())
        .output()
        .expect("run z3 (is it on PATH?)");
    let _ = std::fs::remove_file(&path);
    let text = String::from_utf8_lossy(&out.stdout);

    let mut model = vec![None; nvars];
    // lines look like: (define-fun x5 () Bool true)
    for line in text.lines() {
        let l = line.trim();
        if let Some(rest) = l.strip_prefix("(define-fun x") {
            // rest = "5 () Bool true)"
            if let Some((num, tail)) = rest.split_once(' ') {
                if let Ok(idx) = num.parse::<usize>() {
                    if idx >= 1 && idx <= nvars {
                        if tail.contains("true") {
                            model[idx - 1] = Some(true);
                        } else if tail.contains("false") {
                            model[idx - 1] = Some(false);
                        }
                    }
                }
            }
        }
    }
    model
}
```

- [ ] **Step 4: Run tests to verify they pass**

Run: `cargo test --bin wmaxsat_pilot`
Expected: PASS (6 tests). The `z3_minimizes_a_tiny_instance` test actually invokes z3; if it errors with "run z3 (is it on PATH?)", install/verify z3 first (`z3 --version`).

- [ ] **Step 5: Checkpoint**

`cargo test --bin wmaxsat_pilot` green (z3 exercised).

---

### Task 4: `window` mode — apply, recount, save

**Files:**
- Modify: `single-flip-check/src/bin/wmaxsat_pilot.rs`
- Test: inline tests

**Interfaces:**
- Consumes: everything above, incl. `apply_assignment` (Task 2).
- Produces:
  - `fn count_mono_k(bits: &str, n: usize, k: usize) -> i32`
  - `fn solve_window(base_bits: &str, n: usize, k: usize, vm: &VarMap) -> (String, i32, i32)` — returns `(new_bits, before_count, after_count)` using a full recount for both counts.
  - `fn run_window(bits_path: &str, n: usize, k: usize, f_spec: &str)` (CLI mode; parses `f_spec` = `"u,v;u,v;..."`).

- [ ] **Step 1: Write the failing test**

```rust
// add inside mod tests
#[test]
fn apply_assignment_sets_free_edges_and_leaves_rest() {
    let n = 5;
    let bits = sample_bits(n);
    let vm = VarMap::new(vec![(0, 1), (2, 4)]);
    let assign = vec![Some(true), Some(false)]; // (0,1)->red, (2,4)->blue
    let out = apply_assignment(&bits, n, &vm, &assign);
    assert_eq!(out.as_bytes()[edge_index(0, 1, n)], b'1');
    assert_eq!(out.as_bytes()[edge_index(2, 4, n)], b'0');
    // a non-free edge is unchanged
    assert_eq!(out.as_bytes()[edge_index(1, 3, n)], bits.as_bytes()[edge_index(1, 3, n)]);
}

#[test]
fn solve_window_never_increases_count_and_recount_is_consistent() {
    let n = 9;
    let k = 4;
    let bits = sample_bits(n);
    let vm = VarMap::new(vec![(0, 1), (1, 2), (3, 4), (5, 6), (2, 7), (4, 8)]);

    let (new_bits, before, after) = solve_window(&bits, n, k, &vm);
    // The exact optimum can never be worse than the incumbent.
    assert!(after <= before, "after {after} must be <= before {before}");
    // `after` must equal an independent recount of the returned graph.
    assert_eq!(after, count_mono_k(&new_bits, n, k));
    // `before` must equal an independent recount of the input graph.
    assert_eq!(before, count_mono_k(&bits, n, k));
    // Only free edges may have changed.
    for u in 0..n {
        for v in (u + 1)..n {
            if vm.var(u, v).is_none() {
                assert_eq!(
                    new_bits.as_bytes()[edge_index(u, v, n)],
                    bits.as_bytes()[edge_index(u, v, n)]
                );
            }
        }
    }
}
```

- [ ] **Step 2: Run test to verify it fails**

Run: `cargo test --bin wmaxsat_pilot`
Expected: FAIL — `cannot find function apply_assignment` / `solve_window` / `count_mono_k`.

- [ ] **Step 3: Write minimal implementation**

```rust
// add import
use ramsey_worker_rust::algorithm::get_cliques_comprehensive;

// `apply_assignment` is already defined in Task 2 — do not redefine it here.

/// Total monochromatic k-cliques (both colors), the source-of-truth recount.
fn count_mono_k(bits: &str, n: usize, k: usize) -> i32 {
    let mut g = Graph::from_bitstring(bits, n);
    get_cliques_comprehensive(&mut g, k)
}

/// Build clauses, solve the window to optimum, splice, and recount both ends.
fn solve_window(base_bits: &str, n: usize, k: usize, vm: &VarMap) -> (String, i32, i32) {
    let before = count_mono_k(base_bits, n, k);
    if vm.len() == 0 {
        return (base_bits.to_string(), before, before);
    }
    let clauses = enumerate_clauses(base_bits, n, vm, k);
    let smt = to_smtlib2(&clauses, vm.len());
    let model = solve_z3(&smt);
    let new_bits = apply_assignment(base_bits, n, vm, &model);
    let after = count_mono_k(&new_bits, n, k);
    (new_bits, before, after)
}

fn parse_f_spec(spec: &str) -> Vec<(usize, usize)> {
    spec.split(';')
        .filter(|s| !s.trim().is_empty())
        .map(|pair| {
            let mut it = pair.split(',');
            let u: usize = it.next().unwrap().trim().parse().expect("edge u");
            let v: usize = it.next().unwrap().trim().parse().expect("edge v");
            (u, v)
        })
        .collect()
}

fn run_window(bits_path: &str, n: usize, k: usize, f_spec: &str) {
    let bits = std::fs::read_to_string(bits_path)
        .expect("read bits file")
        .trim()
        .to_string();
    let vm = VarMap::new(parse_f_spec(f_spec));
    let f0 = {
        let clauses = enumerate_clauses(&bits, n, &vm, k);
        current_violations(&bits, n, &clauses, &vm)
    };
    let (new_bits, before, after) = solve_window(&bits, n, k, &vm);
    let delta = after - before;
    eprintln!(
        "window |F|={} | mono-{k} through-window f0={f0} | total {before} -> {after} (delta {delta})",
        vm.len()
    );
    if delta < 0 {
        eprintln!("IMPROVEMENT: delta {delta}");
        if let Ok(path) = std::env::var("WMAXSAT_SAVE") {
            std::fs::write(&path, &new_bits).expect("write WMAXSAT_SAVE");
            eprintln!("saved improved graph to {path}");
        }
    } else {
        eprintln!("window locked (no improvement at this F)");
    }
}
```

Wire `window` into `main`:

```rust
// in main(), replace the usage-only body with:
let args: Vec<String> = std::env::args().collect();
match args.get(1).map(|s| s.as_str()) {
    Some("window") => {
        // window <bits_file> <n> <k> <"u,v;u,v;...">
        let bits_path = &args[2];
        let n: usize = args[3].parse().expect("n");
        let k: usize = args[4].parse().expect("k");
        let f_spec = &args[5];
        run_window(bits_path, n, k, f_spec);
    }
    _ => {
        eprintln!("usage: wmaxsat_pilot <anchor|window|sweep> ...");
    }
}
```

- [ ] **Step 4: Run tests to verify they pass**

Run: `cargo test --bin wmaxsat_pilot`
Expected: PASS (8 tests).

Then a manual smoke test on the real best graph (window = edges of vertex 281 to a few others, where the live engine keeps wiggling):
Run: `cargo build --release --bin wmaxsat_pilot && ./target/release/wmaxsat_pilot window results/graph8644.txt 282 8 "16,281;134,281;58,281"`
Expected: prints an `f0`, a `before -> after` with `before == 25840`, and either `window locked` or an `IMPROVEMENT`.

- [ ] **Step 5: Checkpoint**

`cargo test --bin wmaxsat_pilot` green; manual `window` run on `graph8644.txt` produces a recount-verified verdict.

---

### Task 5: `anchor` mode — Paley(17) exactness vs brute force

**Files:**
- Modify: `single-flip-check/src/bin/wmaxsat_pilot.rs`
- Test: inline test

**Interfaces:**
- Produces: `fn paley_bitstring(p: usize) -> String`; `fn brute_force_window(base_bits: &str, n: usize, k: usize, vm: &VarMap) -> i32` (exhaustive 2^|F| min count); `fn run_anchor()`.

- [ ] **Step 1: Write the failing test**

```rust
// add inside mod tests
#[test]
fn z3_window_optimum_matches_brute_force_on_paley17() {
    let n = 17;
    let k = 3; // Paley(17) is K4-free; triangles give a non-trivial objective
    let bits = paley_bitstring(n);
    let vm = VarMap::new(vec![(0, 1), (0, 2), (1, 2), (3, 4)]); // |F|=4 -> 16 assignments

    let brute = brute_force_window(&bits, n, k, &vm);
    let (_new, _before, after) = solve_window(&bits, n, k, &vm);
    assert_eq!(after, brute, "z3 window optimum must equal the brute-force optimum");
}
```

- [ ] **Step 2: Run test to verify it fails**

Run: `cargo test --bin wmaxsat_pilot`
Expected: FAIL — `cannot find function paley_bitstring` / `brute_force_window`.

- [ ] **Step 3: Write minimal implementation**

```rust
/// Paley graph on p vertices: edge (i,j) red iff (i-j) mod p is a quadratic residue.
/// p must be prime and ≡ 1 (mod 4).
fn paley_bitstring(p: usize) -> String {
    let mut is_qr = vec![false; p];
    for a in 1..p {
        is_qr[(a * a) % p] = true;
    }
    let mut s = String::with_capacity(p * (p - 1) / 2);
    for i in 0..p {
        for j in (i + 1)..p {
            let d = (j + p - i) % p; // (j - i) mod p
            s.push(if is_qr[d] { '1' } else { '0' });
        }
    }
    s
}

/// Exhaustively try all 2^|F| colorings of the window; return the minimum total
/// mono-k count (recount each). Only for small |F| (<= ~20).
fn brute_force_window(base_bits: &str, n: usize, k: usize, vm: &VarMap) -> i32 {
    let f = vm.len();
    assert!(f <= 20, "brute force only for small windows");
    let mut best = i32::MAX;
    for mask in 0u32..(1u32 << f) {
        let assign: Vec<Option<bool>> = (0..f).map(|i| Some((mask >> i) & 1 == 1)).collect();
        let bits = apply_assignment(base_bits, n, vm, &assign);
        best = best.min(count_mono_k(&bits, n, k));
    }
    best
}

fn run_anchor() {
    let n = 17;
    let k = 3;
    let bits = paley_bitstring(n);
    let vm = VarMap::new(vec![(0, 1), (0, 2), (1, 2), (3, 4)]);
    let brute = brute_force_window(&bits, n, k, &vm);
    let (_nb, before, after) = solve_window(&bits, n, k, &vm);
    if after == brute {
        eprintln!("ANCHOR PASS: Paley(17) k={k} window optimum {after} == brute force {brute} (incumbent {before})");
    } else {
        eprintln!("ANCHOR FAIL: z3 {after} != brute {brute}");
        std::process::exit(1);
    }
}
```

Wire `anchor` into `main`'s match:

```rust
    Some("anchor") => run_anchor(),
```

- [ ] **Step 4: Run tests to verify they pass**

Run: `cargo test --bin wmaxsat_pilot`
Expected: PASS (9 tests).
Run: `./target/release/wmaxsat_pilot anchor` (after `cargo build --release --bin wmaxsat_pilot`)
Expected: `ANCHOR PASS: ...`

- [ ] **Step 5: Checkpoint**

`cargo test --bin wmaxsat_pilot` green; `anchor` prints PASS.

---

### Task 6: Window builder + `sweep` mode (sharded)

**Files:**
- Modify: `single-flip-check/src/bin/wmaxsat_pilot.rs`
- Test: inline test

**Interfaces:**
- Consumes: everything above; `rand` (`StdRng`, `SeedableRng`, `Rng`).
- Produces:
  - `fn select_window(bits: &str, n: usize, k: usize, win_size: usize, seed: u64) -> Vec<(usize,usize)>` — seeds from a random current mono-k clique's edges, pads with random edges to `win_size`; deterministic in `seed`.
  - `fn run_sweep(bits_path: &str, n: usize, k: usize, win_size: usize, count: usize, seed: u64, shard: usize, shards: usize, budget_s: u64)`.

- [ ] **Step 1: Write the failing test**

```rust
// add inside mod tests
#[test]
fn select_window_is_deterministic_and_right_sized() {
    let n = 30;
    let k = 4;
    let bits = sample_bits(n);
    let a = select_window(&bits, n, k, 12, 777);
    let b = select_window(&bits, n, k, 12, 777);
    let c = select_window(&bits, n, k, 12, 778);
    assert_eq!(a, b, "same seed -> same window");
    assert_eq!(a.len(), 12, "window has the requested size");
    assert_ne!(a, c, "different seed -> different window (overwhelmingly likely)");
    // all edges are valid, distinct, normalized
    let mut seen = std::collections::HashSet::new();
    for &(u, v) in &a {
        assert!(u < v && v < n);
        assert!(seen.insert((u, v)), "no duplicate edges in a window");
    }
}
```

- [ ] **Step 2: Run test to verify it fails**

Run: `cargo test --bin wmaxsat_pilot`
Expected: FAIL — `cannot find function select_window`.

- [ ] **Step 3: Write minimal implementation**

```rust
// add imports
use rand::rngs::StdRng;
use rand::{Rng, SeedableRng};

/// Build a window: seed from the edges of one random current mono-k clique
/// (that's where improving moves live), then pad with random distinct edges.
fn select_window(bits: &str, n: usize, k: usize, win_size: usize, seed: u64) -> Vec<(usize, usize)> {
    let mut rng = StdRng::seed_from_u64(seed);
    let mut edges: Vec<(usize, usize)> = Vec::new();
    let mut seen = std::collections::HashSet::new();

    // seed from a random monochromatic k-clique, if any
    let mut g = Graph::from_bitstring(bits, n);
    let cliques = get_all_cliques(&mut g, k);
    if !cliques.is_empty() {
        let s = &cliques[rng.random_range(0..cliques.len())];
        for i in 0..s.len() {
            for j in (i + 1)..s.len() {
                let (u, v) = (s[i].min(s[j]), s[i].max(s[j]));
                if edges.len() < win_size && seen.insert((u, v)) {
                    edges.push((u, v));
                }
            }
        }
    }
    // pad with random distinct edges
    let mut guard = 0;
    while edges.len() < win_size && guard < win_size * 1000 {
        guard += 1;
        let u = rng.random_range(0..n);
        let v = rng.random_range(0..n);
        if u == v {
            continue;
        }
        let (a, b) = (u.min(v), u.max(v));
        if seen.insert((a, b)) {
            edges.push((a, b));
        }
    }
    edges
}

fn run_sweep(
    bits_path: &str,
    n: usize,
    k: usize,
    win_size: usize,
    count: usize,
    seed: u64,
    shard: usize,
    shards: usize,
    budget_s: u64,
) {
    let bits = std::fs::read_to_string(bits_path)
        .expect("read bits file")
        .trim()
        .to_string();
    let base = count_mono_k(&bits, n, k);
    eprintln!("sweep shard {shard}/{shards}: base mono-{k} = {base}, |F|={win_size}, count={count}");
    let start = std::time::Instant::now();
    let mut improved = 0usize;
    let mut best_delta = 0i32;
    let mut tried = 0usize;
    for i in 0..count {
        if i % shards != shard {
            continue; // disjoint sharding
        }
        if start.elapsed().as_secs() >= budget_s {
            break;
        }
        tried += 1;
        let win_seed = seed.wrapping_add(i as u64);
        let free = select_window(&bits, n, k, win_size, win_seed);
        let vm = VarMap::new(free);
        let (new_bits, before, after) = solve_window(&bits, n, k, &vm);
        let delta = after - before;
        if delta < 0 {
            improved += 1;
            if delta < best_delta {
                best_delta = delta;
                if let Ok(path) = std::env::var("WMAXSAT_SAVE") {
                    std::fs::write(&path, &new_bits).expect("write WMAXSAT_SAVE");
                }
            }
            eprintln!("  [win {i}] IMPROVEMENT delta {delta} ({before} -> {after})");
        }
    }
    eprintln!(
        "sweep shard {shard}/{shards} done: {improved}/{tried} windows improved, best delta {best_delta}, {:.1}s",
        start.elapsed().as_secs_f64()
    );
}
```

Wire `sweep` into `main`'s match:

```rust
    Some("sweep") => {
        // sweep <bits_file> <n> <k> <win_size> <count> <seed> <shard> <shards> [budget_s]
        let bits_path = &args[2];
        let n: usize = args[3].parse().expect("n");
        let k: usize = args[4].parse().expect("k");
        let win_size: usize = args[5].parse().expect("win_size");
        let count: usize = args[6].parse().expect("count");
        let seed: u64 = args[7].parse().expect("seed");
        let shard: usize = args[8].parse().expect("shard");
        let shards: usize = args[9].parse().expect("shards");
        let budget_s: u64 = args.get(10).map(|s| s.parse().unwrap()).unwrap_or(600);
        run_sweep(bits_path, n, k, win_size, count, seed, shard, shards, budget_s);
    }
```

If `cargo build` reports `rand` unresolved, add to `single-flip-check/Cargo.toml` under `[dependencies]`: `rand = "0.10"` (matches the worker crate's version), then rebuild.

- [ ] **Step 4: Run tests to verify they pass**

Run: `cargo test --bin wmaxsat_pilot`
Expected: PASS (10 tests).
Manual sharded run alongside the grind:
Run: `cargo build --release --bin wmaxsat_pilot && for s in 0 1 2; do nice -n 15 ./target/release/wmaxsat_pilot sweep results/graph8644.txt 282 8 32 60 20260625 $s 3 300 > results/wmaxsat_s$s.log 2>&1 & done; wait`
Expected: each shard logs base `25840`, per-window verdicts, and a final `improved/tried` summary. Any `IMPROVEMENT` is recount-verified; a saved graph (if `WMAXSAT_SAVE` set) can be re-counted with `clique_census` for independent confirmation.

- [ ] **Step 5: Checkpoint**

`cargo test --bin wmaxsat_pilot` green; sharded `sweep` runs niced on `graph8644.txt` and reports an improve-or-locked verdict at |F|=32.

---

## Self-Review

**Spec coverage:**
- §3 small free-edge windows → Tasks 2 (clauses), 6 (`select_window`, |F| knob). ✓
- §4 exact encoding (optimistic graph, per-color clauses, Phase-1 all-soft) → Task 2; SMT emission → Task 3. ✓
- §5 components: window builder → Task 6; encoder → Tasks 2–3; solver shim → Task 3; applier+verifier → Task 4; sweep driver → Task 6. ✓
- §5 modes anchor/window/sweep → Tasks 5/4/6. ✓
- §6 validation: Paley(17) anchor → Task 5; f₀ cross-check → Task 2; recount-every-hit → Tasks 4/6 (`count_mono_k`); save-on-improvement → Tasks 4/6 (`WMAXSAT_SAVE`). ✓
- §7 scale/ops: |F| arg, sharding, nice, z3 swappable (WCNF deferred) → Task 6 + Global Constraints. ✓
- Phase 2 (§2/§4 hard mono-8=0 + soft mono-7): **intentionally out of scope** for this plan — `Clause.hard` and the SMT `(assert ...)` path are already built (Task 3) so the follow-on plan only adds mono-8 hard-clause enumeration + a mono-7 soft pass. ✓

**Placeholder scan:** No TBD/TODO; every step has complete code, exact commands, and expected output. ✓

**Type consistency:** `Clause { vars: Vec<usize>, color_red: bool, hard: bool }`, `VarMap` with `.var(u,v)`/`.free`/`.len()`, and the `apply_assignment`/`solve_window`/`count_mono_k`/`enumerate_clauses` signatures are used identically across Tasks 2–6. `apply_assignment` is introduced in Task 4 but referenced by a Task 2 test — Task 2 Step 3 note says to add it then; its definition is identical in both places (no divergence). ✓
