# Windowed MaxSAT — Phase 3 (Through-F Speedup) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: superpowers:subagent-driven-development. Steps use checkbox (`- [ ]`) syntax.

**Goal:** Make `wmaxsat_pilot` ~100–400× faster per window by enumerating only the cliques *through* the window (not all ~5.98M then filtering), and computing the per-window delta from the clause set — running the authoritative full recount **only to confirm a candidate hit**.

**Architecture:** Add a through-F clause enumerator that works purely on the optimistic bitstring (so it depends only on `edge_index` + `optimistic_bitstring` + `clique_free_vars`, all existing — no new `BitMatrix` API surface), proven clause-identical to the existing `enumerate_clauses` by differential test. Add a `solve_base_window_fast` that screens from clauses and confirms hits with `count_mono_k`. Rewire `run_base_sweep` to it. The slow path stays as the oracle and for the anchors.

**Tech Stack:** Rust (edition 2024), `ramsey_worker_rust` path-dep, z3 on PATH.

## Global Constraints

- `single-flip-check` is **NOT a git repo** — no `git`, no commits. Per-task checkpoint = `cargo test --bin wmaxsat_pilot` green.
- Do **not** modify anything outside `single-flip-check/`. Reuse existing functions verbatim: `edge_index`, `optimistic_bitstring`, `clique_free_vars`, `Clause{vars,color_red,hard}`, `enumerate_clauses`, `enumerate_base_clauses`, `to_smtlib2`, `solve_z3`, `apply_assignment`, `count_mono_k`, `solve_base_window`, `paley_bitstring`, `VarMap`, `run_base_sweep`.
- **Keep the slow path** (`enumerate_clauses`, `solve_base_window`) intact — the anchors use it and it is the differential-test oracle.
- **Recount-as-truth preserved:** a saved hit must still be gated by a full `count_mono_k` recount (`mono8_after == 0 && mono7_after < base_soft`). The fast path only *screens*; it must call the full recount before reporting any improvement.
- Run cargo from the crate dir: `cd ramsey/single-flip-check && cargo test --bin wmaxsat_pilot`. Plain `cargo` for tests. A detached |F| ladder may be running in the background — `cargo test` is fine; don't launch heavy jobs.

---

### Task 1: Restricted clique collector (`collect_cliques_in_subset`)

**Files:** Modify `single-flip-check/src/bin/wmaxsat_pilot.rs`; inline tests.

**Interfaces:**
- Produces:
  - `fn is_adj_c(opt_bytes: &[u8], n: usize, u: usize, v: usize, red: bool) -> bool` — color-`red` adjacency in an optimistic bitstring (`red`: bit=='1'; blue: bit=='0').
  - `fn collect_cliques_in_subset(candidates: &[usize], opt_bytes: &[u8], n: usize, red: bool, size: usize) -> Vec<Vec<usize>>` — all `size`-cliques (color `red`) among `candidates` (ascending-sorted vertices each).

- [ ] **Step 1: Write the failing test**

```rust
// inside mod tests
#[test]
fn collect_cliques_in_subset_matches_brute_force() {
    let n = 13; // prime ≡ 1 mod 4
    let bits = paley_bitstring(n);
    let ob = bits.as_bytes();
    let cands: Vec<usize> = (0..n).collect();

    for red in [true, false] {
        let got = collect_cliques_in_subset(&cands, ob, n, red, 3);
        // brute-force triangles of this color
        let mut bf = 0usize;
        for i in 0..n {
            for j in (i + 1)..n {
                for l in (j + 1)..n {
                    if is_adj_c(ob, n, i, j, red)
                        && is_adj_c(ob, n, i, l, red)
                        && is_adj_c(ob, n, j, l, red)
                    {
                        bf += 1;
                    }
                }
            }
        }
        assert_eq!(got.len(), bf, "triangle count mismatch (red={red})");
        for c in &got {
            assert_eq!(c.len(), 3);
            assert!(c[0] < c[1] && c[1] < c[2], "cliques must be ascending");
            assert!(is_adj_c(ob, n, c[0], c[1], red) && is_adj_c(ob, n, c[0], c[2], red) && is_adj_c(ob, n, c[1], c[2], red));
        }
    }
}
```

- [ ] **Step 2: Run test to verify it fails**

Run: `cargo test --bin wmaxsat_pilot` → FAIL (`cannot find function collect_cliques_in_subset`).

- [ ] **Step 3: Write minimal implementation**

```rust
/// Color-`red` adjacency in an optimistic bitstring (red: '1'; blue: '0').
fn is_adj_c(opt_bytes: &[u8], n: usize, u: usize, v: usize, red: bool) -> bool {
    if u == v {
        return false;
    }
    (opt_bytes[edge_index(u, v, n)] == b'1') == red
}

/// All `size`-cliques (color `red`) among `candidates`. Candidates need not be
/// mutually adjacent — pairwise adjacency is checked during extension.
fn collect_cliques_in_subset(
    candidates: &[usize],
    opt_bytes: &[u8],
    n: usize,
    red: bool,
    size: usize,
) -> Vec<Vec<usize>> {
    let mut out = Vec::new();
    let mut r: Vec<usize> = Vec::with_capacity(size);
    cliques_rec(candidates, opt_bytes, n, red, size, 0, &mut r, &mut out);
    out
}

fn cliques_rec(
    cands: &[usize],
    opt_bytes: &[u8],
    n: usize,
    red: bool,
    size: usize,
    start: usize,
    r: &mut Vec<usize>,
    out: &mut Vec<Vec<usize>>,
) {
    if r.len() == size {
        out.push(r.clone());
        return;
    }
    if r.len() + (cands.len() - start) < size {
        return; // not enough remaining candidates to reach `size`
    }
    for i in start..cands.len() {
        let v = cands[i];
        if r.iter().all(|&u| is_adj_c(opt_bytes, n, u, v, red)) {
            r.push(v);
            cliques_rec(cands, opt_bytes, n, red, size, i + 1, r, out);
            r.pop();
        }
    }
}
```
(Note: `candidates` must be ascending for the emitted cliques to be ascending; callers pass an ascending common-neighborhood list.)

- [ ] **Step 4: Run tests to verify they pass**

Run: `cargo test --bin wmaxsat_pilot` → PASS (14 tests).

- [ ] **Step 5: Checkpoint** — `cargo test --bin wmaxsat_pilot` green.

---

### Task 2: `enumerate_clauses_through_f` ≡ `enumerate_clauses` (the keystone)

**Files:** Modify `single-flip-check/src/bin/wmaxsat_pilot.rs`; inline tests.

**Interfaces:**
- Consumes: Task 1 + `optimistic_bitstring`, `clique_free_vars`, `Clause`.
- Produces: `fn enumerate_clauses_through_f(base_bits: &str, n: usize, vm: &VarMap, k: usize) -> Vec<Clause>` — same clause multiset as `enumerate_clauses`.

- [ ] **Step 1: Write the failing test**

```rust
// inside mod tests
// Compare clause MULTISETS (sorted), so multiplicity (distinct cliques sharing
// the same free-edge set) is checked, not just the set of distinct clauses.
fn clause_multiset(clauses: &[Clause]) -> Vec<(Vec<usize>, bool, bool)> {
    let mut v: Vec<(Vec<usize>, bool, bool)> = clauses
        .iter()
        .map(|c| {
            let mut vars = c.vars.clone();
            vars.sort_unstable();
            (vars, c.color_red, c.hard)
        })
        .collect();
    v.sort();
    v
}

#[test]
fn through_f_matches_full_census_clauses() {
    // (bits, n, k, free_edges)
    let p17 = paley_bitstring(17);
    let p13 = paley_bitstring(13);
    let rnd = sample_bits(12); // from the Task-2(Phase1) test fixture
    let cases: Vec<(&str, usize, usize, Vec<(usize, usize)>)> = vec![
        (&p17, 17, 3, vec![(0, 1)]),                       // single edge
        (&p17, 17, 3, vec![(0, 1), (0, 2)]),               // shared vertex
        (&p17, 17, 3, vec![(0, 1), (2, 3)]),               // disjoint
        (&p17, 17, 3, vec![(0, 1), (0, 2), (1, 2)]),       // all-free triangle
        (&p17, 17, 4, vec![(0, 1), (3, 4), (5, 6)]),
        (&p13, 13, 3, vec![(0, 1), (1, 2), (4, 7)]),
        (&rnd, 12, 4, vec![(0, 1), (1, 2), (3, 4), (5, 6)]),
    ];
    for (bits, n, k, free) in cases {
        let vm = VarMap::new(free.clone());
        let slow = enumerate_clauses(bits, n, &vm, k);
        let fast = enumerate_clauses_through_f(bits, n, &vm, k);
        assert_eq!(
            clause_multiset(&fast),
            clause_multiset(&slow),
            "through-F clause multiset diverges for n={n} k={k} free={free:?}"
        );
    }
}
```

- [ ] **Step 2: Run test to verify it fails**

Run: `cargo test --bin wmaxsat_pilot` → FAIL (`cannot find function enumerate_clauses_through_f`).

- [ ] **Step 3: Write minimal implementation**

```rust
/// Same clause multiset as `enumerate_clauses`, but enumerates only cliques
/// THROUGH the window's edges (via common-neighborhood (k-2)-cliques) instead
/// of all mono-k cliques then filtering. Pure on the optimistic bitstring.
fn enumerate_clauses_through_f(base_bits: &str, n: usize, vm: &VarMap, k: usize) -> Vec<Clause> {
    use std::collections::HashSet;
    let mut clauses = Vec::new();
    for color_red in [true, false] {
        let opt = optimistic_bitstring(base_bits, n, &vm.free, color_red);
        let ob = opt.as_bytes();
        let mut seen: HashSet<Vec<usize>> = HashSet::new();
        for &(a, b) in &vm.free {
            // common color-`color_red` neighborhood of a and b (ascending)
            let mut common: Vec<usize> = Vec::new();
            for w in 0..n {
                if w != a
                    && w != b
                    && is_adj_c(ob, n, a, w, color_red)
                    && is_adj_c(ob, n, b, w, color_red)
                {
                    common.push(w);
                }
            }
            // (k-2)-cliques in the common neighborhood → k-cliques through (a,b)
            for q in collect_cliques_in_subset(&common, ob, n, color_red, k - 2) {
                let mut s: Vec<usize> = Vec::with_capacity(k);
                s.push(a);
                s.push(b);
                s.extend_from_slice(&q);
                s.sort_unstable();
                if seen.insert(s.clone()) {
                    let vars = clique_free_vars(&s, vm);
                    clauses.push(Clause { vars, color_red, hard: false });
                }
            }
        }
    }
    clauses
}
```
(Note: `k - 2` requires `k >= 2`; both uses are k=7 and k=8. The `(a,b)` free edge is color `color_red` in the optimistic graph by construction, so `{a,b} ∪ Q` is a genuine mono-`color_red` k-clique touching F; `seen` dedups cliques found via multiple free edges.)

- [ ] **Step 4: Run tests to verify they pass**

Run: `cargo test --bin wmaxsat_pilot` → PASS (15 tests). If `through_f_matches_full_census_clauses` fails, the through-F enumeration diverges from the validated full-census path — debug `enumerate_clauses_through_f`/`collect_cliques_in_subset`; do NOT weaken the test.

- [ ] **Step 5: Checkpoint** — `cargo test --bin wmaxsat_pilot` green.

---

### Task 3: `solve_base_window_fast` (screen-then-confirm) + rewire `run_base_sweep`

**Files:** Modify `single-flip-check/src/bin/wmaxsat_pilot.rs`; inline test.

**Interfaces:**
- Consumes: Task 2 + `to_smtlib2`, `solve_z3`, `apply_assignment`, `count_mono_k`, `solve_base_window` (oracle).
- Produces:
  - `fn count_violations(clauses: &[Clause], assignment: &[bool], hard: bool) -> i32`
  - `fn solve_base_window_fast(base_bits: &str, n: usize, k_hard: usize, k_soft: usize, vm: &VarMap, base_soft: i32) -> (String, i32, i32, i32)` — same return contract as `solve_base_window`: `(new_bits, mono_hard_after, mono_soft_before, mono_soft_after)`.

- [ ] **Step 1: Write the failing test**

```rust
// inside mod tests
#[test]
fn fast_solve_matches_slow_solve_on_paley17() {
    let n = 17;
    let bits = paley_bitstring(n);
    let k_hard = 4;
    let k_soft = 3;
    let base_soft = count_mono_k(&bits, n, k_soft);
    let windows: Vec<Vec<(usize, usize)>> = vec![
        vec![(0, 1), (0, 2), (1, 2), (3, 4)],
        vec![(0, 1), (2, 3), (4, 5)],
        vec![(5, 6), (6, 7), (5, 7)],
        vec![(0, 1)],
    ];
    for free in windows {
        let vm = VarMap::new(free.clone());
        let (_b1, mh_slow, sb_slow, sa_slow) = solve_base_window(&bits, n, k_hard, k_soft, &vm);
        let (_b2, mh_fast, sb_fast, sa_fast) =
            solve_base_window_fast(&bits, n, k_hard, k_soft, &vm, base_soft);
        // Same constraint outcome and same optimal soft DELTA (z3's optimal value
        // is deterministic; the achieving assignment may differ, so compare deltas).
        assert_eq!(mh_fast, mh_slow, "mono_hard mismatch on {free:?}");
        assert_eq!(sb_fast, base_soft, "soft_before should be the precomputed base_soft");
        assert_eq!(
            sa_fast - sb_fast,
            sa_slow - sb_slow,
            "soft delta mismatch on {free:?}"
        );
    }
}
```

- [ ] **Step 2: Run test to verify it fails**

Run: `cargo test --bin wmaxsat_pilot` → FAIL (`cannot find function solve_base_window_fast`).

- [ ] **Step 3: Write minimal implementation**

```rust
/// Count clauses of the given hardness violated under `assignment` (true=red per
/// free var). A clause is violated when all its vars equal its color.
fn count_violations(clauses: &[Clause], assignment: &[bool], hard: bool) -> i32 {
    clauses
        .iter()
        .filter(|c| c.hard == hard)
        .filter(|c| c.vars.iter().all(|&vi| assignment[vi] == c.color_red))
        .count() as i32
}

/// Fast windowed solve: through-F clauses + screen from the clause set; only run
/// the authoritative full recount to CONFIRM a candidate hit. `base_soft` is the
/// base graph's mono-k_soft count (constant across a sweep; computed once).
fn solve_base_window_fast(
    base_bits: &str,
    n: usize,
    k_hard: usize,
    k_soft: usize,
    vm: &VarMap,
    base_soft: i32,
) -> (String, i32, i32, i32) {
    if vm.len() == 0 {
        let mh = count_mono_k(base_bits, n, k_hard);
        return (base_bits.to_string(), mh, base_soft, base_soft);
    }

    // hard k_hard + soft k_soft, via through-F
    let mut clauses = enumerate_clauses_through_f(base_bits, n, vm, k_hard);
    for c in &mut clauses {
        c.hard = true;
    }
    clauses.extend(enumerate_clauses_through_f(base_bits, n, vm, k_soft));

    let smt = to_smtlib2(&clauses, vm.len());
    let model = solve_z3(&smt);

    // base colors of the free vars, and z3's assignment (None → base color)
    let bytes = base_bits.as_bytes();
    let base_assign: Vec<bool> = vm
        .free
        .iter()
        .map(|&(a, b)| bytes[edge_index(a, b, n)] == b'1')
        .collect();
    let model_assign: Vec<bool> = (0..vm.len())
        .map(|i| model.get(i).copied().flatten().unwrap_or(base_assign[i]))
        .collect();

    let soft_base = count_violations(&clauses, &base_assign, false);
    let soft_new = count_violations(&clauses, &model_assign, false);
    let hard_new = count_violations(&clauses, &model_assign, true);
    let delta = soft_new - soft_base;

    if delta < 0 && hard_new == 0 {
        // candidate hit — CONFIRM with the authoritative full recount
        let new_bits = apply_assignment(base_bits, n, vm, &model);
        let mono_hard_after = count_mono_k(&new_bits, n, k_hard);
        let mono_soft_after = count_mono_k(&new_bits, n, k_soft);
        (new_bits, mono_hard_after, base_soft, mono_soft_after)
    } else {
        // locked / no improvement — no full recount (the fast path's whole point)
        (base_bits.to_string(), hard_new, base_soft, base_soft + delta)
    }
}
```

Rewire `run_base_sweep` to use it — `base_soft` is already computed there for the start line; pass it in and swap the call:
```rust
// in run_base_sweep, after `let base_soft = count_mono_k(&bits, n, k_soft);`
// (it currently prints base_soft) and inside the loop, replace
//   let (new_bits, mono_hard_after, soft_before, soft_after) = solve_base_window(&bits, n, k_hard, k_soft, &vm);
// with:
        let (new_bits, mono_hard_after, soft_before, soft_after) =
            solve_base_window_fast(&bits, n, k_hard, k_soft, &vm, base_soft);
```
(The rest of `run_base_sweep` — the `delta < 0 && mono_hard_after == 0` gate and `WMAXSAT_SAVE` — is unchanged; it operates on the returned values, and a hit's values now come from the confirm-recount.)

- [ ] **Step 4: Run tests to verify they pass**

Run: `cargo test --bin wmaxsat_pilot` → PASS (16 tests).
Then a timing sanity check (build, then a tiny sweep — should be ≫ faster per window than the old ~5s):
Run: `cargo build --release --bin wmaxsat_pilot && time ./target/release/wmaxsat_pilot base-sweep results/paley281.txt 281 8 7 8 24 20260704 0 1 600`
Expected: prints `mono-8=0, base mono-7=5979680`, `0/24 improved` (locked), and completes in **a few seconds** (vs ~110s for 24 windows at the old ~4.6s/window) — confirming the ~100× speedup. (If `results/paley281.txt` is absent, generate it: `./target/release/paley_gen 281 base > results/paley281.txt`.)

- [ ] **Step 5: Checkpoint** — `cargo test --bin wmaxsat_pilot` green; the fast base-sweep self-reports `mono-8=0 / mono-7=5,979,680` and runs ≫ faster per window.

---

## Self-Review

**Spec coverage:** §2 through-F enumeration → Task 2 (`enumerate_clauses_through_f`) on Task 1's collector; clause-identity (multiset) → Task 2 keystone test. §3 screen-then-confirm + precomputed `base_soft` + full recount only on candidates → Task 3 (`solve_base_window_fast`); recount-as-truth preserved (confirm-recount gates hits). §4 validation: differential clause test → Task 2; differential solve test → Task 3; seeded collector unit test → Task 1; anchors untouched (slow path retained). §5 components all present. ✓

**Placeholder scan:** none — complete code, commands, expected output throughout. ✓

**Type consistency:** `solve_base_window_fast` mirrors `solve_base_window`'s `(String,i32,i32,i32)` contract `(new_bits, mono_hard_after, mono_soft_before, mono_soft_after)`, used by `run_base_sweep`. `enumerate_clauses_through_f` matches `enumerate_clauses`'s `(&str,usize,&VarMap,usize) -> Vec<Clause>`. `is_adj_c`/`collect_cliques_in_subset`/`count_violations` signatures are used identically across tasks. Reuses existing `edge_index`/`optimistic_bitstring`/`clique_free_vars`/`Clause`/`to_smtlib2`/`solve_z3`/`apply_assignment`/`count_mono_k`/`paley_bitstring`/`sample_bits`/`VarMap` unchanged. ✓
