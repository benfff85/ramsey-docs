# Windowed MaxSAT — Phase 2 (281-Base Hunt) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: superpowers:subagent-driven-development. Steps use checkbox (`- [ ]`) syntax.

**Goal:** Add `base-*` modes to `wmaxsat_pilot` that minimize mono-7 on a mono-8-FREE 281-base (Paley(281)) while keeping mono-8 = 0 — hunting a non-circulant base with fewer than Paley's 5,979,680 mono-7s.

**Architecture:** Extend the existing Phase-1 engine in `single-flip-check/src/bin/wmaxsat_pilot.rs`. Constraint flip: the k=8 clauses become **hard** (forbid creating any mono-8 through the window), and k=7 clauses are **soft** (minimize). Everything else (clause enumeration, SMT emit with its hard path, z3 solve, apply, recount) is reused unchanged.

**Tech Stack:** Rust (edition 2024), `ramsey_worker_rust` path-dep, `rand` (already a dep), z3 on PATH.

## Global Constraints

- `single-flip-check` is **NOT a git repo** — no `git`, no commits. Per-task checkpoint = `cargo test --bin wmaxsat_pilot` green.
- Do **not** modify anything outside `single-flip-check/`. Worker crate reused read-only.
- **Recount-as-truth, including the constraint:** a hit requires **`mono8_after == 0` AND `mono7_after < mono7_before`, both from `count_mono_k` (full recount)**. z3 only proposes; a model that violates the hard constraint must be rejected by the `mono8_after == 0` recount, never saved.
- Reuse existing Phase-1 functions verbatim — do **not** reimplement: `enumerate_clauses(bits,n,vm,k)` (returns `Clause{hard:false}`), `Clause{vars,color_red,hard}`, `to_smtlib2` (already emits `(assert …)` for `hard==true`), `solve_z3`, `apply_assignment`, `count_mono_k(bits,n,k)`, `paley_bitstring(p)`, `VarMap`, `parse_f_spec`, and the `rand` imports (`StdRng`, `SeedableRng`, `RngExt`).
- Start base for real runs = **Paley(281)** (mono-8-free). Phase 2 windows are **small** (`|F|≈8` to start) because mono-7 is ~200× denser than mono-8; `|F|` is the compute knob.
- z3 model output is multi-line (4.16.0) — the existing `solve_z3` already handles it.
- Run cargo from the crate dir: `cd ramsey/single-flip-check && cargo test --bin wmaxsat_pilot`. Plain `cargo` for tests.

---

### Task 1: Combined hard+soft solve (`enumerate_base_clauses`, `solve_base_window`)

**Files:** Modify `single-flip-check/src/bin/wmaxsat_pilot.rs`; inline tests.

**Interfaces:**
- Consumes: `enumerate_clauses`, `to_smtlib2`, `solve_z3`, `apply_assignment`, `count_mono_k`, `paley_bitstring`, `VarMap`, `edge_index`.
- Produces:
  - `fn enumerate_base_clauses(base_bits: &str, n: usize, vm: &VarMap, k_hard: usize, k_soft: usize) -> Vec<Clause>`
  - `fn solve_base_window(base_bits: &str, n: usize, k_hard: usize, k_soft: usize, vm: &VarMap) -> (String, i32, i32, i32)` returning `(new_bits, mono_hard_after, mono_soft_before, mono_soft_after)`.

- [ ] **Step 1: Write the failing test**

```rust
// inside mod tests
#[test]
fn solve_base_window_keeps_mono_hard_zero_and_doesnt_worsen_soft() {
    let n = 17; let k_hard = 4; let k_soft = 3;
    let bits = paley_bitstring(n);
    assert_eq!(count_mono_k(&bits, n, k_hard), 0, "Paley(17) must be mono-4-free");
    let vm = VarMap::new(vec![(0, 1), (0, 2), (1, 2), (3, 4), (5, 6)]);

    let (new_bits, mono_hard_after, soft_before, soft_after) =
        solve_base_window(&bits, n, k_hard, k_soft, &vm);

    assert_eq!(mono_hard_after, 0, "result must remain mono-4-free");
    assert!(soft_after <= soft_before, "soft (mono-3) must not increase: {soft_after} > {soft_before}");
    assert_eq!(soft_after, count_mono_k(&new_bits, n, k_soft));
    assert_eq!(soft_before, count_mono_k(&bits, n, k_soft));
    for u in 0..n {
        for v in (u + 1)..n {
            if vm.var(u, v).is_none() {
                assert_eq!(new_bits.as_bytes()[edge_index(u, v, n)], bits.as_bytes()[edge_index(u, v, n)]);
            }
        }
    }
}
```

- [ ] **Step 2: Run test to verify it fails**

Run: `cargo test --bin wmaxsat_pilot` → FAIL (`cannot find function solve_base_window`).

- [ ] **Step 3: Write minimal implementation**

```rust
/// Hard k_hard clauses (forbid creating any mono-k_hard through F) + soft k_soft clauses.
fn enumerate_base_clauses(base_bits: &str, n: usize, vm: &VarMap, k_hard: usize, k_soft: usize) -> Vec<Clause> {
    let mut clauses = enumerate_clauses(base_bits, n, vm, k_hard);
    for c in &mut clauses {
        c.hard = true;
    }
    clauses.extend(enumerate_clauses(base_bits, n, vm, k_soft));
    clauses
}

/// Re-optimize a window: minimize mono-k_soft subject to mono-k_hard == 0.
/// Returns (new_bits, mono_hard_after, mono_soft_before, mono_soft_after); all
/// counts are full recounts (the source of truth — including the constraint).
fn solve_base_window(base_bits: &str, n: usize, k_hard: usize, k_soft: usize, vm: &VarMap) -> (String, i32, i32, i32) {
    let mono_soft_before = count_mono_k(base_bits, n, k_soft);
    if vm.len() == 0 {
        let mono_hard = count_mono_k(base_bits, n, k_hard);
        return (base_bits.to_string(), mono_hard, mono_soft_before, mono_soft_before);
    }
    let clauses = enumerate_base_clauses(base_bits, n, vm, k_hard, k_soft);
    let smt = to_smtlib2(&clauses, vm.len());
    let model = solve_z3(&smt);
    let new_bits = apply_assignment(base_bits, n, vm, &model);
    let mono_hard_after = count_mono_k(&new_bits, n, k_hard);
    let mono_soft_after = count_mono_k(&new_bits, n, k_soft);
    (new_bits, mono_hard_after, mono_soft_before, mono_soft_after)
}
```

- [ ] **Step 4: Run tests to verify they pass**

Run: `cargo test --bin wmaxsat_pilot` → PASS (11 tests). If `mono_hard_after != 0`, the hard constraint isn't being honored — debug `enumerate_base_clauses`/`to_smtlib2`'s hard path; do NOT weaken the test.

- [ ] **Step 5: Checkpoint** — `cargo test --bin wmaxsat_pilot` green.

---

### Task 2: `base-anchor` (brute-force validation) + `base-window` mode

**Files:** Modify `single-flip-check/src/bin/wmaxsat_pilot.rs`; inline test.

**Interfaces:**
- Consumes: Task 1 + `parse_f_spec`.
- Produces: `fn brute_force_base_window(base_bits, n, k_hard, k_soft, vm) -> i32`; `fn run_base_anchor()`; `fn run_base_window(bits_path, n, k_hard, k_soft, f_spec)`; `base-anchor` and `base-window` arms in `main`.

- [ ] **Step 1: Write the failing test**

```rust
// inside mod tests
#[test]
fn base_anchor_z3_matches_brute_force_paley17() {
    let n = 17; let k_hard = 4; let k_soft = 3;
    let bits = paley_bitstring(n);
    let vm = VarMap::new(vec![(0, 1), (0, 2), (1, 2), (3, 4)]); // |F|=4
    let brute = brute_force_base_window(&bits, n, k_hard, k_soft, &vm);
    let (_nb, mono_hard_after, _sb, soft_after) = solve_base_window(&bits, n, k_hard, k_soft, &vm);
    assert_eq!(mono_hard_after, 0, "z3 result must be mono-4-free");
    assert_eq!(soft_after, brute, "z3 optimum (min mono-3 s.t. mono-4=0) must equal brute force");
}
```

- [ ] **Step 2: Run test to verify it fails**

Run: `cargo test --bin wmaxsat_pilot` → FAIL (`cannot find function brute_force_base_window`).

- [ ] **Step 3: Write minimal implementation**

```rust
/// Exhaustive: min mono-k_soft over all 2^|F| colorings that keep mono-k_hard == 0.
fn brute_force_base_window(base_bits: &str, n: usize, k_hard: usize, k_soft: usize, vm: &VarMap) -> i32 {
    let f = vm.len();
    assert!(f <= 20, "brute force only for small windows");
    let mut best = i32::MAX;
    for mask in 0u32..(1u32 << f) {
        let assign: Vec<Option<bool>> = (0..f).map(|i| Some((mask >> i) & 1 == 1)).collect();
        let bits = apply_assignment(base_bits, n, vm, &assign);
        if count_mono_k(&bits, n, k_hard) == 0 {
            best = best.min(count_mono_k(&bits, n, k_soft));
        }
    }
    best
}

fn run_base_anchor() {
    let n = 17; let k_hard = 4; let k_soft = 3;
    let bits = paley_bitstring(n);
    let vm = VarMap::new(vec![(0, 1), (0, 2), (1, 2), (3, 4)]);
    let brute = brute_force_base_window(&bits, n, k_hard, k_soft, &vm);
    let (_nb, mono_hard_after, _sb, soft_after) = solve_base_window(&bits, n, k_hard, k_soft, &vm);
    if mono_hard_after == 0 && soft_after == brute {
        eprintln!("BASE ANCHOR PASS: Paley(17) min mono-{k_soft} s.t. mono-{k_hard}=0 -> z3 {soft_after} == brute {brute}");
    } else {
        eprintln!("BASE ANCHOR FAIL: z3 (mono_hard={mono_hard_after}, soft={soft_after}) vs brute {brute}");
        std::process::exit(1);
    }
}

fn run_base_window(bits_path: &str, n: usize, k_hard: usize, k_soft: usize, f_spec: &str) {
    let bits = std::fs::read_to_string(bits_path).expect("read bits file").trim().to_string();
    let base_hard = count_mono_k(&bits, n, k_hard);
    if base_hard != 0 {
        eprintln!("ABORT: base is not mono-{k_hard}-free (mono-{k_hard} = {base_hard})");
        std::process::exit(1);
    }
    let vm = VarMap::new(parse_f_spec(f_spec));
    let (new_bits, mono_hard_after, soft_before, soft_after) = solve_base_window(&bits, n, k_hard, k_soft, &vm);
    let delta = soft_after - soft_before;
    eprintln!(
        "base-window |F|={} | mono-{k_hard} after={mono_hard_after} | mono-{k_soft} {soft_before} -> {soft_after} (delta {delta})",
        vm.len()
    );
    if delta < 0 && mono_hard_after == 0 {
        eprintln!("IMPROVEMENT: mono-{k_soft} delta {delta}, still mono-{k_hard}-free");
        if let Ok(path) = std::env::var("WMAXSAT_SAVE") {
            std::fs::write(&path, &new_bits).expect("write WMAXSAT_SAVE");
            eprintln!("saved improved base to {path}");
        }
    } else {
        eprintln!("locked (no mono-{k_soft} reduction at this F)");
    }
}
```

Wire into `main`'s match:
```rust
    Some("base-anchor") => run_base_anchor(),
    Some("base-window") => {
        // base-window <bits_file> <n> <k_hard> <k_soft> <"u,v;...">
        let bits_path = &args[2];
        let n: usize = args[3].parse().expect("n");
        let k_hard: usize = args[4].parse().expect("k_hard");
        let k_soft: usize = args[5].parse().expect("k_soft");
        let f_spec = &args[6];
        run_base_window(bits_path, n, k_hard, k_soft, f_spec);
    }
```

- [ ] **Step 4: Run tests to verify they pass**

Run: `cargo test --bin wmaxsat_pilot` → PASS (12 tests).
Then: `cargo build --release --bin wmaxsat_pilot && ./target/release/wmaxsat_pilot base-anchor` → prints `BASE ANCHOR PASS`.

- [ ] **Step 5: Checkpoint** — tests green; `base-anchor` prints PASS.

---

### Task 3: `random_window` + `base-sweep` mode (sharded)

**Files:** Modify `single-flip-check/src/bin/wmaxsat_pilot.rs`; inline test.

**Interfaces:**
- Consumes: Task 1–2 + the `rand` imports.
- Produces: `fn random_window(n, win_size, seed) -> Vec<(usize,usize)>`; `fn run_base_sweep(bits_path, n, k_hard, k_soft, win_size, count, seed, shard, shards, budget_s)`; `base-sweep` arm in `main`.

- [ ] **Step 1: Write the failing test**

```rust
// inside mod tests
#[test]
fn random_window_is_deterministic_and_sized() {
    let a = random_window(50, 10, 999);
    let b = random_window(50, 10, 999);
    let c = random_window(50, 10, 1000);
    assert_eq!(a, b, "same seed -> same window");
    assert_eq!(a.len(), 10);
    assert_ne!(a, c, "different seed -> different window");
    let mut seen = std::collections::HashSet::new();
    for &(u, v) in &a {
        assert!(u < v && v < 50);
        assert!(seen.insert((u, v)), "no duplicate edges");
    }
}
```

- [ ] **Step 2: Run test to verify it fails**

Run: `cargo test --bin wmaxsat_pilot` → FAIL (`cannot find function random_window`).

- [ ] **Step 3: Write minimal implementation**

```rust
/// Distinct random edges, deterministic in `seed`. (Paley is vertex-transitive,
/// so uniform random windows are as good as clique-seeded ones for Phase 2.)
fn random_window(n: usize, win_size: usize, seed: u64) -> Vec<(usize, usize)> {
    let mut rng = StdRng::seed_from_u64(seed);
    let mut edges = Vec::new();
    let mut seen = std::collections::HashSet::new();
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

fn run_base_sweep(
    bits_path: &str, n: usize, k_hard: usize, k_soft: usize,
    win_size: usize, count: usize, seed: u64, shard: usize, shards: usize, budget_s: u64,
) {
    let bits = std::fs::read_to_string(bits_path).expect("read bits file").trim().to_string();
    let base_hard = count_mono_k(&bits, n, k_hard);
    if base_hard != 0 {
        eprintln!("ABORT: base not mono-{k_hard}-free (mono-{k_hard} = {base_hard})");
        std::process::exit(1);
    }
    let base_soft = count_mono_k(&bits, n, k_soft);
    eprintln!("base-sweep shard {shard}/{shards}: mono-{k_hard}=0, base mono-{k_soft}={base_soft}, |F|={win_size}, count={count}");
    let start = std::time::Instant::now();
    let mut improved = 0usize;
    let mut best_delta = 0i32;
    let mut tried = 0usize;
    for i in 0..count {
        if i % shards != shard {
            continue;
        }
        if start.elapsed().as_secs() >= budget_s {
            break;
        }
        tried += 1;
        let free = random_window(n, win_size, seed.wrapping_add(i as u64));
        let vm = VarMap::new(free);
        let (new_bits, mono_hard_after, soft_before, soft_after) =
            solve_base_window(&bits, n, k_hard, k_soft, &vm);
        let delta = soft_after - soft_before;
        if delta < 0 && mono_hard_after == 0 {
            improved += 1;
            if delta < best_delta {
                best_delta = delta;
                if let Ok(path) = std::env::var("WMAXSAT_SAVE") {
                    std::fs::write(&path, &new_bits).expect("write WMAXSAT_SAVE");
                }
            }
            eprintln!("  [win {i}] IMPROVEMENT mono-{k_soft} delta {delta} ({soft_before} -> {soft_after}), mono-{k_hard}=0");
        }
    }
    eprintln!(
        "base-sweep shard {shard}/{shards} done: {improved}/{tried} improved, best delta {best_delta}, {:.1}s",
        start.elapsed().as_secs_f64()
    );
}
```

Wire into `main`'s match:
```rust
    Some("base-sweep") => {
        // base-sweep <bits_file> <n> <k_hard> <k_soft> <win_size> <count> <seed> <shard> <shards> [budget_s]
        let bits_path = &args[2];
        let n: usize = args[3].parse().expect("n");
        let k_hard: usize = args[4].parse().expect("k_hard");
        let k_soft: usize = args[5].parse().expect("k_soft");
        let win_size: usize = args[6].parse().expect("win_size");
        let count: usize = args[7].parse().expect("count");
        let seed: u64 = args[8].parse().expect("seed");
        let shard: usize = args[9].parse().expect("shard");
        let shards: usize = args[10].parse().expect("shards");
        let budget_s: u64 = args.get(11).map(|s| s.parse().unwrap()).unwrap_or(600);
        run_base_sweep(bits_path, n, k_hard, k_soft, win_size, count, seed, shard, shards, budget_s);
    }
```

- [ ] **Step 4: Run tests to verify they pass**

Run: `cargo test --bin wmaxsat_pilot` → PASS (13 tests).
Manual (best-effort, only if a Paley(281) bitstring is available — generate with `paley_gen 281 base` if needed): a tiny sweep `./target/release/wmaxsat_pilot base-sweep <paley281.txt> 281 8 7 8 2 20260625 0 1 600` should print `mono-8=0, base mono-7=5979680` and an improved/locked summary. (Each window is slow at k=7 — keep it tiny.)

- [ ] **Step 5: Checkpoint** — tests green; `base-sweep` self-reports base mono-8=0 / mono-7=5,979,680.

---

## Self-Review

**Spec coverage:** §2 constraint flip → Task 1 (`enumerate_base_clauses` hard k8 + soft k7). §3 recount-as-truth incl. mono-8==0 → the `mono_hard_after == 0 && delta < 0` gate in Tasks 2–3 and the `mono_hard_after == 0` assertions in tests. §5 modes base-anchor/base-window/base-sweep → Tasks 2/2/3; `random_window` → Task 3. §6 anchor (Paley(17), k_hard=4/k_soft=3, brute vs z3) → Task 2; hard-constraint-respected test → Task 1. §4 small windows / random selection → Task 3 (`random_window`) + Global Constraints. Through-F enumeration speedup → explicitly out of scope (§7). ✓

**Placeholder scan:** none — every step has complete code, commands, expected output. ✓

**Type consistency:** `solve_base_window` returns `(String, i32, i32, i32)` = `(new_bits, mono_hard_after, mono_soft_before, mono_soft_after)` and all call sites (Tasks 1/2/3) destructure in that order. `enumerate_base_clauses`, `brute_force_base_window`, `random_window`, `run_base_*` signatures are used identically across tasks. Reuses Phase-1 `count_mono_k`/`enumerate_clauses`/`to_smtlib2`/`apply_assignment`/`paley_bitstring`/`parse_f_spec`/`VarMap`/`StdRng` with their existing signatures. ✓
