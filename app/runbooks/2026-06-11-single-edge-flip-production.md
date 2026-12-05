# Single-Edge-Flip Production Support Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Make every exhaustive stage evaluate all single-edge flips (in addition to the existing red×blue pair flips) so improvements like the four blue→red flips found at stage 8319 are captured by the production system instead of being invisible to it.

**Architecture:** A new enumeration strategy `DUAL_EDGE_CARDINALITY_WITH_SINGLES` prepends single-flip work units (indices `[0, S)`) to the existing dual-cardinality pair space (indices `[S, S + R×B)`). Singles are restricted to the **majority color** (both colors when tied), which provably keeps `|R−B| ∈ {0,1}` forever — no downstream balance assumptions change. The work-unit shape becomes a two-variant enum (`SingleFlip` / `PairFlip`); everything downstream of enumeration (delta evaluation, top-N, stage advancement, graph derivation) is already list-generic and verified to need no change except one enum value in the middleware.

**Tech Stack:** Rust (ramsey-worker-rust), Java/Spring Boot (ramsey-queue-manager, ramsey-mw), MySQL + Redis for rollout. Three separate repos, three separate PRs to `develop`, each independently mergeable and dormant until the rollout task activates the strategy.

---

## Why this design (decisions locked in)

1. **Integrated enumeration, not a separate worker mode.** Singles ride the existing Redis counter, early-termination threshold, top-N, and stage-advancement machinery. A stage's first ~20K indices are the singles census (sub-second across the fleet, 0.005% of stage cost); the rest is the normal pair sweep. Rejected alternatives: dedicated single-flip stages (new stage-type semantics for no benefit) and a side worker mode like SA/VDS (results wouldn't gate stage advancement cleanly).
2. **Majority-color singles only.** Graph 8319 has 19,810 red / 19,811 blue. Flipping a majority-color edge flips the sign of R−B but keeps |R−B| = 1. Flipping a minority edge would drift to |R−B| = 3. Majority-only preserves the system's balance invariant class with zero configuration. When R == B (impossible at 282v where edge count 39,621 is odd, but the code must be total), both colors are enumerated (|R−B| goes 0 → 1, still in class).
3. **Singles first in index order.** `DUAL_EDGE_CARDINALITY` exists to find improvements early; singles are the cheapest-per-unit, currently-known-most-valuable units. Workers claim from index 0 upward, so the entire singles census lands in the first batch claimed.
4. **Strategy string is the single coupling point.** The exact string `DUAL_EDGE_CARDINALITY_WITH_SINGLES` must match in: Rust `WorkEnumerationStrategy` serde enum, MW `Stage.WorkEnumerationStrategy` Java enum, QM's totalPairs branch, and the compose env var. A worker-side guard (Task 4) turns any mismatch into a hard error instead of silent work-map corruption.

## Verified integration facts (read before implementing)

- `worker.rs::cycle_counter_based` builds `edges_to_flip: Vec<WorkUnitEdge>` from the enumerator and everything downstream takes a slice — single-element vecs flow through delta evaluation, `CliqueCollection` lookups, early termination, and `WorkResult` unchanged. The merged regression suite already proves single-edge deltas are exact (`tests/regression_algorithm.rs::single_edge_delta_matches_full_recount_on_every_edge`) and that there is no same-color double-count concern for a lone edge.
- QM `StageProgressionMonitor.formatEdgesForUrl` is stream-generic: a 1-element list renders `{{17:170}}`.
- MW `GraphService.deriveGraph` parses edges with a per-edge regex (`\{(\d+):(\d+)\}`) — already handles any edge count. **No parser change needed.**
- MW `Stage.java` has `@Enumerated(EnumType.STRING) WorkEnumerationStrategy` (enum: BASIC, SINGLE_EDGE_CARDINALITY, DUAL_EDGE_CARDINALITY). QM sends the strategy as a string when creating stages → Jackson will reject the new value until the enum gains it. **This is the only MW change.** Column is VARCHAR (EnumType.STRING) → no DB migration.
- QM's `Stage` model holds the strategy as a **String**; `RamseyConfig.defaultWorkEnumerationStrategy` comes from env `WORK_ENUMERATION_STRATEGY` and is applied to **newly created stages only** (StageProgressionMonitor.java:215-219).
- QM `ensureActiveStageInitialized` (every 5s) re-initializes Redis for the active stage **if `stage_config:{id}` is missing**, using the **stage's persisted strategy from MySQL** (StageProgressionMonitor.java:253-296). Rollout exploits this: update stage 8319's strategy in MySQL, delete its two Redis keys, and QM re-seeds with the new strategy within 5 seconds.
- Neither Java repo has any `src/test` directory today. Task 6 introduces QM's first unit test (plain JUnit via `spring-boot-starter-test`) for the one correctness-critical pure function. MW's change is a bare enum value — no test infrastructure added there.
- Worker CI (`docker-image.yml`) runs `cargo check && cargo test --verbose` on every push to `feature/**` and `develop`, then publishes images. Java repos build Docker images on push; merges to develop produce fresh `:develop` images automatically.

## Expected production effect (acceptance anchor)

At rollout, stage 8319 re-seeds with `totalPairs = 19,811 + 392,455,910 = 392,475,721`. The first claimed batch evaluates all 19,811 blue singles; four are improvements (known from the 2026-06-10 census, verified by full recount): `(17,170) −4`, `(193,222) −4`, `(234,279) −3`, `(162,238) −2`. The queue manager's next 30s tick advances to a graph with `clique_count = 775,838`. Subsequent stages re-census singles automatically and should harvest the surviving improvers in quick succession.

---

# Repo 1: ramsey-worker-rust

### Task 1: `WorkUnit` enum and trait migration (no behavior change)

**Files:**
- Modify: `ramsey-worker-rust/src/enumeration.rs`
- Modify: `ramsey-worker-rust/src/worker.rs` (one call site)
- Modify: `ramsey-worker-rust/tests/regression_enumeration.rs` (call sites)

- [ ] **Step 1: Create the branch**

```bash
cd ramsey/ramsey-worker-rust
git checkout develop && git pull
git checkout -b feature/single-flip-enumeration
```

- [ ] **Step 2: Add the `WorkUnit` enum and migrate the trait in `src/enumeration.rs`**

Replace the current trait definition (lines 8-15):

```rust
/// A unit of work: either a single edge flip or a (red, blue) pair flip.
#[derive(Clone, Debug, PartialEq)]
pub enum WorkUnit {
    SingleFlip(WorkUnitEdge),
    /// (red_edge, blue_edge)
    PairFlip(WorkUnitEdge, WorkUnitEdge),
}

/// Trait for work enumeration strategies
pub trait WorkEnumerator {
    /// Convert a work index to the corresponding work unit
    fn index_to_work_unit(&self, index: i64) -> WorkUnit;

    /// Get total number of work units
    fn total_work_units(&self) -> i64;
}
```

`WorkUnitEdge` derives `Clone, Debug, Serialize, Deserialize` today but not `PartialEq` — add `PartialEq` to its derive list in `src/graph.rs`:

```rust
#[derive(Clone, Debug, Serialize, Deserialize, PartialEq)]
pub struct WorkUnitEdge {
```

- [ ] **Step 3: Migrate `BasicEnumerator` and `DualCardinalityEnumerator` impls**

In both `impl WorkEnumerator for BasicEnumerator` and `impl WorkEnumerator for DualCardinalityEnumerator`, rename the methods and wrap the return value (bodies otherwise unchanged — shown here for Basic; apply the same mechanical change to DualCardinality):

```rust
impl WorkEnumerator for BasicEnumerator {
    fn index_to_work_unit(&self, index: i64) -> WorkUnit {
        let blue_count = self.blue_edges.len() as i64;
        let red_idx = (index / blue_count) as usize;
        let blue_idx = (index % blue_count) as usize;

        let red_edge = &self.red_edges[red_idx];
        let blue_edge = &self.blue_edges[blue_idx];

        WorkUnit::PairFlip(
            WorkUnitEdge {
                vertex_one: red_edge.vertex_one,
                vertex_two: red_edge.vertex_two,
            },
            WorkUnitEdge {
                vertex_one: blue_edge.vertex_one,
                vertex_two: blue_edge.vertex_two,
            },
        )
    }

    fn total_work_units(&self) -> i64 {
        self.total_pairs
    }
}
```

(The private struct field `total_pairs` keeps its name; only the trait surface changes.)

- [ ] **Step 4: Update the single worker call site in `src/worker.rs`**

Replace:

```rust
let (red_edge, blue_edge) = enumerator.index_to_edge_pair(idx);
let edges_to_flip = vec![red_edge, blue_edge];
```

with:

```rust
let edges_to_flip = match enumerator.index_to_work_unit(idx) {
    WorkUnit::SingleFlip(edge) => vec![edge],
    WorkUnit::PairFlip(red_edge, blue_edge) => vec![red_edge, blue_edge],
};
```

and add `WorkUnit` to the existing `use crate::enumeration::...` import in `worker.rs`.

- [ ] **Step 5: Update the in-module unit tests in `src/enumeration.rs`**

In the `#[cfg(test)] mod tests`, `assert_enumerator_bijective` and `basic_enumerator_total_pairs_matches_red_times_blue` use the old method names. Update:

```rust
fn assert_enumerator_bijective(enumerator: &dyn WorkEnumerator) {
    let total = enumerator.total_work_units();
    assert!(total > 0);
    let mut seen: HashSet<((u16, u16), (u16, u16))> = HashSet::new();
    for i in 0..total {
        let WorkUnit::PairFlip(red, blue) = enumerator.index_to_work_unit(i) else {
            panic!("pair-only enumerator emitted a non-pair unit at index {i}");
        };
        let key = normalize_pair(red, blue);
        assert!(seen.insert(key), "duplicate at index {i}");
    }
    assert_eq!(seen.len() as i64, total, "no gaps allowed in enumeration");
}
```

and in `basic_enumerator_total_pairs_matches_red_times_blue` change `enumerator.total_pairs()` to `enumerator.total_work_units()`.

- [ ] **Step 6: Update `tests/regression_enumeration.rs` call sites**

Mechanical updates (the test logic is unchanged):
- Add `WorkUnit` to the `use ramsey_worker_rust::enumeration::...` import.
- Everywhere `let (r, b) = enumerator.index_to_edge_pair(i)` appears, replace with:

```rust
let WorkUnit::PairFlip(r, b) = enumerator.index_to_work_unit(i) else {
    panic!("expected pair at index {i}");
};
```

(In `enumerators_are_deterministic_across_independent_instances` the bindings are `(ar, ab)` / `(br, bb)`; keep those names.)
- Every `.total_pairs()` call on an enumerator becomes `.total_work_units()`.

- [ ] **Step 7: Verify the whole suite still passes (pure refactor — no test semantics changed)**

```bash
cargo test
```

Expected: 71 passed, 0 failed.

- [ ] **Step 8: Commit**

```bash
git add src/enumeration.rs src/graph.rs src/worker.rs tests/regression_enumeration.rs
git commit -m "refactor: WorkUnit enum replaces pair tuple in enumerator trait

Prepares for single-flip work units. Pure refactor: BASIC and
DUAL_EDGE_CARDINALITY emit PairFlip exactly as before; all 71 tests
unchanged and passing.

Co-Authored-By: Claude Fable 5 <noreply@anthropic.com>"
```

---

### Task 2: `DualCardinalityWithSinglesEnumerator` (TDD)

**Files:**
- Modify: `ramsey-worker-rust/src/enumeration.rs` (new struct + tests)
- Modify: `ramsey-worker-rust/src/model.rs` (enum variant)

- [ ] **Step 1: Write the failing tests in `src/enumeration.rs`'s test module**

```rust
/// 6-vertex fixture: 8 red, 7 blue → majority red, singles = 8, pairs = 56.
const HYBRID_FIXTURE: &str = "110101101010101";
/// 5-vertex tie fixture (10 edges): 5 red, 5 blue → singles = 10 (both colors), pairs = 25.
const TIE_FIXTURE: &str = "1110011000";

#[test]
fn hybrid_singles_prefix_is_majority_color_each_exactly_once() {
    let g = Graph::from_bitstring(HYBRID_FIXTURE, 6);
    let e = DualCardinalityWithSinglesEnumerator::new(&g);
    let singles_count = 8; // red majority
    assert_eq!(e.total_work_units(), singles_count + 8 * 7);

    let mut seen: HashSet<(u16, u16)> = HashSet::new();
    for i in 0..singles_count {
        match e.index_to_work_unit(i) {
            WorkUnit::SingleFlip(edge) => {
                // Majority color is red: every single must be a red edge.
                assert!(
                    g.adjacency[edge.vertex_one as usize].get(edge.vertex_two as usize),
                    "single at index {i} is not red"
                );
                let key = if edge.vertex_one < edge.vertex_two {
                    (edge.vertex_one, edge.vertex_two)
                } else {
                    (edge.vertex_two, edge.vertex_one)
                };
                assert!(seen.insert(key), "duplicate single at index {i}");
            }
            other => panic!("expected SingleFlip at index {i}, got {other:?}"),
        }
    }
    assert_eq!(seen.len() as i64, singles_count);
}

#[test]
fn hybrid_pair_region_matches_plain_dual_enumerator() {
    let g = Graph::from_bitstring(HYBRID_FIXTURE, 6);
    let hybrid = DualCardinalityWithSinglesEnumerator::new(&g);
    let plain = DualCardinalityEnumerator::new(&g);
    let singles_count = 8;
    for k in 0..plain.total_work_units() {
        assert_eq!(
            hybrid.index_to_work_unit(singles_count + k),
            plain.index_to_work_unit(k),
            "pair region diverges at offset {k}"
        );
    }
}

#[test]
fn hybrid_singles_are_sorted_by_cardinality_descending() {
    let g = Graph::from_bitstring(HYBRID_FIXTURE, 6);
    let e = DualCardinalityWithSinglesEnumerator::new(&g);
    let mut prev = i32::MAX;
    for i in 0..8 {
        let WorkUnit::SingleFlip(edge) = e.index_to_work_unit(i) else {
            panic!("expected single at {i}");
        };
        // Recompute cardinality independently (red edge: same-colored
        // neighbors of both endpoints, excluding the edge's own vertices).
        let (v1, v2) = (edge.vertex_one as usize, edge.vertex_two as usize);
        let mut c = 0;
        for endpoint in [v1, v2] {
            for k in 0..g.vertex_count {
                if k != v1 && k != v2 && g.adjacency[endpoint].get(k) {
                    c += 1;
                }
            }
        }
        assert!(c <= prev, "cardinality increased at index {i}");
        prev = c;
    }
}

#[test]
fn hybrid_enumerates_both_colors_when_tied() {
    let g = Graph::from_bitstring(TIE_FIXTURE, 5);
    let e = DualCardinalityWithSinglesEnumerator::new(&g);
    // 5 red + 5 blue → 10 singles, then 25 pairs.
    assert_eq!(e.total_work_units(), 10 + 25);
    let mut reds = 0;
    let mut blues = 0;
    for i in 0..10 {
        let WorkUnit::SingleFlip(edge) = e.index_to_work_unit(i) else {
            panic!("expected single at {i}");
        };
        if g.adjacency[edge.vertex_one as usize].get(edge.vertex_two as usize) {
            reds += 1;
        } else {
            blues += 1;
        }
    }
    assert_eq!((reds, blues), (5, 5));
}
```

- [ ] **Step 3: Run to verify they fail to compile**

```bash
cargo test --lib enumeration
```

Expected: compile error — `DualCardinalityWithSinglesEnumerator` not found.

- [ ] **Step 4: Implement the enumerator in `src/enumeration.rs`**

Place after `DualCardinalityEnumerator`'s impl block (same module, so private fields are accessible):

```rust
/// DUAL_EDGE_CARDINALITY_WITH_SINGLES: single flips of the majority color
/// first (indices [0, S), cardinality-descending), then the full
/// DUAL_EDGE_CARDINALITY pair space shifted by S.
///
/// Majority-color-only singles keep |red − blue| ∈ {0, 1} across stage
/// advancement: flipping a majority edge flips the sign of the imbalance but
/// never grows it. When red and blue are exactly tied, both colors are
/// enumerated (red block first, matching the pair ordering convention).
pub struct DualCardinalityWithSinglesEnumerator {
    singles: Vec<ScoredEdge>,
    pairs: DualCardinalityEnumerator,
    total: i64,
}

impl DualCardinalityWithSinglesEnumerator {
    pub fn new(graph: &Graph) -> Self {
        let pairs = DualCardinalityEnumerator::new(graph);
        let red_len = pairs.red_edges.len();
        let blue_len = pairs.blue_edges.len();

        // Reuse the already cardinality-sorted lists from the pair enumerator.
        let singles: Vec<ScoredEdge> = if red_len > blue_len {
            pairs.red_edges.clone()
        } else if blue_len > red_len {
            pairs.blue_edges.clone()
        } else {
            let mut both = pairs.red_edges.clone();
            both.extend(pairs.blue_edges.iter().cloned());
            both
        };

        let total = singles.len() as i64 + pairs.total_work_units();
        DualCardinalityWithSinglesEnumerator {
            singles,
            pairs,
            total,
        }
    }
}

impl WorkEnumerator for DualCardinalityWithSinglesEnumerator {
    fn index_to_work_unit(&self, index: i64) -> WorkUnit {
        let singles_count = self.singles.len() as i64;
        if index < singles_count {
            let e = &self.singles[index as usize];
            WorkUnit::SingleFlip(WorkUnitEdge {
                vertex_one: e.vertex_one,
                vertex_two: e.vertex_two,
            })
        } else {
            self.pairs.index_to_work_unit(index - singles_count)
        }
    }

    fn total_work_units(&self) -> i64 {
        self.total
    }
}
```

- [ ] **Step 5: Add the strategy variant and dispatch**

`src/model.rs` — extend the enum (serde serializes variant names verbatim, so the wire string is exactly the variant name):

```rust
#[derive(Debug, Clone, Serialize, Deserialize, PartialEq)]
pub enum WorkEnumerationStrategy {
    BASIC,
    SINGLE_EDGE_CARDINALITY,
    DUAL_EDGE_CARDINALITY,
    DUAL_EDGE_CARDINALITY_WITH_SINGLES,
}
```

`src/enumeration.rs` — add the `create_enumerator` arm:

```rust
crate::model::WorkEnumerationStrategy::DUAL_EDGE_CARDINALITY_WITH_SINGLES => {
    Box::new(DualCardinalityWithSinglesEnumerator::new(graph))
}
```

- [ ] **Step 6: Run the tests**

```bash
cargo test --lib enumeration
```

Expected: all enumeration tests pass, including the 4 new ones.

- [ ] **Step 7: Commit**

```bash
git add src/enumeration.rs src/model.rs
git commit -m "feat: DUAL_EDGE_CARDINALITY_WITH_SINGLES enumeration strategy

Prepends majority-color single flips (cardinality-descending) to the
dual-cardinality pair space. Majority-only singles preserve the
|R-B| <= 1 balance class across stage advancement.

Co-Authored-By: Claude Fable 5 <noreply@anthropic.com>"
```

---

### Task 3: Extend the merged regression suite to cover the hybrid enumerator

**Files:**
- Modify: `ramsey-worker-rust/tests/regression_enumeration.rs`

- [ ] **Step 1: Add hybrid bijectivity + determinism tests**

Append to `tests/regression_enumeration.rs`:

```rust
#[test]
fn hybrid_enumerator_is_bijective_and_deterministic_at_scale() {
    use ramsey_worker_rust::enumeration::DualCardinalityWithSinglesEnumerator;

    let bits = random_bitstring(SEED, N);
    let g1 = Graph::from_bitstring(&bits, N);
    let g2 = Graph::from_bitstring(&bits, N);
    let a = DualCardinalityWithSinglesEnumerator::new(&g1);
    let b = DualCardinalityWithSinglesEnumerator::new(&g2);

    let red = red_count(&bits) as i64;
    let blue = (bits.len() - red_count(&bits)) as i64;
    let singles = if red == blue { red + blue } else { red.max(blue) };
    assert_eq!(a.total_work_units(), singles + red * blue);

    // Bijectivity over the full index space, treating singles and pairs as
    // distinct key spaces; plus instance determinism at every index.
    let mut seen_singles: HashSet<(u16, u16)> = HashSet::new();
    let mut seen_pairs: HashSet<((u16, u16), (u16, u16))> = HashSet::new();
    for i in 0..a.total_work_units() {
        let ua = a.index_to_work_unit(i);
        let ub = b.index_to_work_unit(i);
        assert_eq!(ua, ub, "instances diverge at index {i}");
        match ua {
            WorkUnit::SingleFlip(e) => {
                assert!(i < singles, "single appeared in pair region at {i}");
                assert!(seen_singles.insert(pair_key(&e)), "dup single at {i}");
            }
            WorkUnit::PairFlip(r, bl) => {
                assert!(i >= singles, "pair appeared in singles region at {i}");
                assert!(
                    seen_pairs.insert((pair_key(&r), pair_key(&bl))),
                    "dup pair at {i}"
                );
            }
        }
    }
    assert_eq!(seen_singles.len() as i64, singles);
    assert_eq!(seen_pairs.len() as i64, red * blue);
}
```

- [ ] **Step 2: Extend the strategy-dispatch test**

In `create_enumerator_dispatches_all_strategies_with_consistent_totals`, the three existing strategies assert `total == red * blue`. Add the fourth with its different total after the existing loop:

```rust
    let singles = if red == blue { red + blue } else { red.max(blue) };
    let hybrid = create_enumerator(&WorkEnumerationStrategy::DUAL_EDGE_CARDINALITY_WITH_SINGLES, &g);
    assert_eq!(hybrid.total_work_units(), singles + red * blue);
```

- [ ] **Step 3: Run the full suite**

```bash
cargo test
```

Expected: 76 passed (71 + 4 in-module from Task 2 + 1 here... totals printed by cargo; the invariant is 0 failed).

- [ ] **Step 4: Commit**

```bash
git add tests/regression_enumeration.rs
git commit -m "test: hybrid enumerator bijectivity, determinism, dispatch totals

Co-Authored-By: Claude Fable 5 <noreply@anthropic.com>"
```

---

### Task 4: Worker guard — fail fast on worker/QM totalPairs disagreement

The queue manager computes `totalPairs` in Java (Task 6); the worker computes it independently in Rust. If they ever disagree, index→work-unit mapping silently corrupts. Make disagreement a hard error.

**Files:**
- Modify: `ramsey-worker-rust/src/worker.rs` (enumerator creation block in `cycle_counter_based`)

- [ ] **Step 1: Add the guard where the enumerator is created**

In `cycle_counter_based`, the current code is:

```rust
let graph = self.graph_cache.get(&config.base_graph_id).unwrap();
self.enumerator = Some(create_enumerator(&config.strategy, graph));
self.stage_config = Some(config);
```

Replace with:

```rust
let graph = self.graph_cache.get(&config.base_graph_id).unwrap();
let enumerator = create_enumerator(&config.strategy, graph);
if enumerator.total_work_units() != config.total_pairs {
    return Err(format!(
        "Enumerator total_work_units {} != stage config totalPairs {} for stage {} (strategy {:?}) — worker and queue manager disagree on the work space; refusing to process",
        enumerator.total_work_units(),
        config.total_pairs,
        stage_id,
        config.strategy
    )
    .into());
}
self.enumerator = Some(enumerator);
self.stage_config = Some(config);
```

- [ ] **Step 2: Run the suite, commit**

```bash
cargo test
git add src/worker.rs
git commit -m "feat: refuse stage when enumerator total disagrees with stage config

Co-Authored-By: Claude Fable 5 <noreply@anthropic.com>"
```

---

### Task 5: Worker PR

- [ ] **Step 1: Push and open the PR**

```bash
git push -u origin feature/single-flip-enumeration
gh pr create --base develop \
  --title "Single-edge-flip work units: DUAL_EDGE_CARDINALITY_WITH_SINGLES" \
  --body "Adds single-flip support to the work enumeration layer, motivated by the 2026-06-10 census of graph 8319: four improving single flips (all blue→red, deltas −4/−4/−3/−2) exist at the balanced-pair local minimum but are invisible to red×blue pair enumeration, which taxes every improving blue flip with the cheapest red flip (+10).

- WorkUnit enum (SingleFlip/PairFlip) replaces the pair tuple in the enumerator trait; BASIC and DUAL_EDGE_CARDINALITY behavior unchanged
- New DUAL_EDGE_CARDINALITY_WITH_SINGLES strategy: majority-color singles (cardinality-descending) at indices [0,S), then the existing pair space; majority-only singles provably keep |R−B| ∈ {0,1}
- Worker hard-fails if enumerator.total_work_units() disagrees with stage_config.totalPairs (guards against worker/QM skew)
- Regression suite extended: hybrid bijectivity, cross-instance determinism, region boundaries, tie handling, dispatch totals

Inert until the queue manager initializes a stage with the new strategy (companion PRs in ramsey-mw and ramsey-queue-manager).

🤖 Generated with [Claude Code](https://claude.com/claude-code)"
```

- [ ] **Step 2: Wait for CI green, then merge**

```bash
gh pr checks --watch
gh pr merge --merge
```

---

# Repo 2: ramsey-mw

### Task 6 (MW): Add the enum value

**Files:**
- Modify: `ramsey-mw/src/main/java/com/<private-domain>/ramsey/mw/entity/Stage.java:47-51`

- [ ] **Step 1: Branch, edit, build**

```bash
cd ramsey/ramsey-mw
git checkout develop && git pull
git checkout -b feature/single-flip-strategy-enum
```

Change the enum to:

```java
    public enum WorkEnumerationStrategy {
        BASIC,
        SINGLE_EDGE_CARDINALITY,
        DUAL_EDGE_CARDINALITY,
        DUAL_EDGE_CARDINALITY_WITH_SINGLES
    }
```

```bash
mvn -q package
```

Expected: BUILD SUCCESS (exit 0).

- [ ] **Step 2: Commit, push, PR, merge**

```bash
git add src/main/java/com/<private-domain>/ramsey/mw/entity/Stage.java
git commit -m "feat: accept DUAL_EDGE_CARDINALITY_WITH_SINGLES stage strategy

Stage entity stores the strategy as EnumType.STRING (VARCHAR), so no
migration. GraphService.deriveGraph already handles 1-edge flip lists
(per-edge regex). Companion to ramsey-worker-rust single-flip support.

Co-Authored-By: Claude Fable 5 <noreply@anthropic.com>"
git push -u origin feature/single-flip-strategy-enum
gh pr create --base develop --title "Accept DUAL_EDGE_CARDINALITY_WITH_SINGLES stage strategy" \
  --body "One-line enum addition so stage creation/persistence accepts the new strategy from the queue manager. EnumType.STRING column — no migration. deriveGraph already parses 1-edge flip lists.

🤖 Generated with [Claude Code](https://claude.com/claude-code)"
gh pr merge --merge   # after checks (if any) are green
```

---

# Repo 3: ramsey-queue-manager

### Task 7 (QM): totalWorkUnits computation + first unit test

**Files:**
- Modify: `ramsey-queue-manager/src/main/java/com/<private-domain>/ramsey/qm/controller/StageProgressionMonitor.java:323-334`
- Modify: `ramsey-queue-manager/pom.xml` (add test dependency)
- Create: `ramsey-queue-manager/src/test/java/com/<private-domain>/ramsey/qm/controller/StageProgressionMonitorTest.java`

- [ ] **Step 1: Branch**

```bash
cd ramsey/ramsey-queue-manager
git checkout develop && git pull
git checkout -b feature/single-flip-total-work-units
```

- [ ] **Step 2: Add `spring-boot-starter-test` to `pom.xml`** (inside `<dependencies>`; version managed by the parent)

```xml
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-test</artifactId>
            <scope>test</scope>
        </dependency>
```

- [ ] **Step 3: Write the failing test**

Create `src/test/java/com/<private-domain>/ramsey/qm/controller/StageProgressionMonitorTest.java`:

```java
package <launchd-label>.ramsey.qm.controller;

import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.assertEquals;

class StageProgressionMonitorTest {

    @Test
    void pairStrategiesCountRedTimesBlue() {
        assertEquals(19810L * 19811L,
                StageProgressionMonitor.computeTotalWorkUnits(19810, 19811, "DUAL_EDGE_CARDINALITY"));
        assertEquals(19810L * 19811L,
                StageProgressionMonitor.computeTotalWorkUnits(19810, 19811, "BASIC"));
    }

    @Test
    void singlesStrategyAddsMajorityColorCount() {
        // Stage 8319 shape: 19,810 red / 19,811 blue -> majority blue.
        assertEquals(19811L + 19810L * 19811L,
                StageProgressionMonitor.computeTotalWorkUnits(19810, 19811, "DUAL_EDGE_CARDINALITY_WITH_SINGLES"));
        // Majority red mirror.
        assertEquals(19811L + 19811L * 19810L,
                StageProgressionMonitor.computeTotalWorkUnits(19811, 19810, "DUAL_EDGE_CARDINALITY_WITH_SINGLES"));
    }

    @Test
    void singlesStrategyCountsBothColorsWhenTied() {
        assertEquals(10L + 25L,
                StageProgressionMonitor.computeTotalWorkUnits(5, 5, "DUAL_EDGE_CARDINALITY_WITH_SINGLES"));
    }

    @Test
    void nullStrategyFallsBackToPairs() {
        assertEquals(25L, StageProgressionMonitor.computeTotalWorkUnits(5, 5, null));
    }
}
```

- [ ] **Step 4: Run to verify it fails**

```bash
mvn -q test
```

Expected: compile error — `computeTotalWorkUnits` does not exist.

- [ ] **Step 5: Implement in `StageProgressionMonitor.java`**

Extract the computation and add the singles branch. Replace `long calculatedTotalPairs = redCount * blueCount;` (line 334) with:

```java
        long calculatedTotalPairs = computeTotalWorkUnits(redCount, blueCount, stage.getWorkEnumerationStrategy());
```

and add the method (package-private static for testability, near `formatEdgesForUrl`):

```java
    /**
     * Total work units for a stage. Pair strategies use redCount * blueCount.
     * DUAL_EDGE_CARDINALITY_WITH_SINGLES prepends one work unit per
     * majority-color edge (both colors when tied) — this MUST match the Rust
     * worker's DualCardinalityWithSinglesEnumerator; the worker refuses the
     * stage if the totals disagree.
     */
    static long computeTotalWorkUnits(long redCount, long blueCount, String strategy) {
        long pairs = redCount * blueCount;
        if ("DUAL_EDGE_CARDINALITY_WITH_SINGLES".equals(strategy)) {
            long singles = (redCount == blueCount) ? redCount + blueCount : Math.max(redCount, blueCount);
            return singles + pairs;
        }
        return pairs;
    }
```

Also update the adjacent log line (336) to log the computed value it already logs — no change needed if it logs `calculatedTotalPairs`.

- [ ] **Step 6: Run tests + package**

```bash
mvn -q test && mvn -q package
```

Expected: tests pass, BUILD SUCCESS.

- [ ] **Step 7: Commit, push, PR, merge**

```bash
git add pom.xml src/main/java/com/<private-domain>/ramsey/qm/controller/StageProgressionMonitor.java src/test/java/com/<private-domain>/ramsey/qm/controller/StageProgressionMonitorTest.java
git commit -m "feat: totalWorkUnits supports DUAL_EDGE_CARDINALITY_WITH_SINGLES

Singles = majority-color edge count (both colors when tied), prepended
to the red*blue pair space. Must stay in lockstep with the Rust
DualCardinalityWithSinglesEnumerator (worker hard-fails on mismatch).
Adds the repo's first unit tests (spring-boot-starter-test).

Co-Authored-By: Claude Fable 5 <noreply@anthropic.com>"
git push -u origin feature/single-flip-total-work-units
gh pr create --base develop --title "Stage totalWorkUnits for DUAL_EDGE_CARDINALITY_WITH_SINGLES" \
  --body "Queue-manager half of single-flip support: stage initialization computes totalPairs = majorityColorCount + red*blue for the new strategy. Logic extracted to a static method with the repo's first unit tests. Inert until WORK_ENUMERATION_STRATEGY is switched.

🤖 Generated with [Claude Code](https://claude.com/claude-code)"
gh pr merge --merge   # after checks (if any) are green
```

---

# Task 8: Rollout (local stack — no Portainer push without the owner's explicit go)

**Files:**
- Modify: `ramsey-mw/docker/main/ramsey-compose.yml` (one env line, committed via a small PR or alongside the QM PR)

Pre-conditions: all three PRs merged; CI has published fresh `:develop` images for worker, mw, and qm.

- [ ] **Step 1: Compose change (local edit, commit to ramsey-mw via the normal PR flow)**

In the `ramsey-queue-manager` service environment:

```yaml
      WORK_ENUMERATION_STRATEGY: "DUAL_EDGE_CARDINALITY_WITH_SINGLES"
```

This makes every **newly created** stage use the hybrid strategy.

- [ ] **Step 2: Pull images and restart the stack (local Docker on the MacBook)**

```bash
cd ramsey/ramsey-mw
docker compose -f docker/main/ramsey-compose.yml -p ramsey pull ramsey-mw ramsey-queue-manager ramsey-worker-rust
docker compose -f docker/main/ramsey-compose.yml -p ramsey up -d
```

(Worker scale stays at the compose-defined 14. If the stack should remain compute-idle, scale workers to 0 here and only run this rollout as a validation burst.)

- [ ] **Step 3: Switch the ACTIVE stage 8319 to the new strategy**

The persisted stage strategy (not the env default) drives re-initialization, so:

```bash
mysql -h 127.0.0.1 -P 36001 -u root -pqazxsw12 -e \
  "USE \`ramsey-dev\`; UPDATE stage SET work_enumeration_strategy='DUAL_EDGE_CARDINALITY_WITH_SINGLES' WHERE stage_id=8319 AND status='ACTIVE';"
docker exec ramsey-redis-1 redis-cli DEL stage_config:8319 stage_work_index:8319
```

(Verify the column name first with `SHOW COLUMNS FROM stage;` — Spring's default naming maps `workEnumerationStrategy` → `work_enumeration_strategy`.)

Within 5s, `ensureActiveStageInitialized` re-seeds:

```
Initializing counter-based mode for stage 8319: redEdges=19810, blueEdges=19811, totalPairs=392475721, strategy=DUAL_EDGE_CARDINALITY_WITH_SINGLES
```

`totalPairs` MUST be `392,475,721` (= 19,811 + 392,455,910). If workers log the Task-4 mismatch error instead, stop and debug before letting the fleet run.

- [ ] **Step 4: Acceptance — the four known flips get found**

Within the first worker batch (singles occupy indices 0–19,810):

```bash
docker exec ramsey-redis-1 redis-cli ZRANGE best_results:8319 0 3 WITHSCORES
```

Expected: entries with `cliqueCount` 775838 (×2), 775839, 775840 whose `edgesToFlip` lists contain exactly one edge each — (17,170), (193,222), (234,279), (162,238). Within ~30s the QM advances:

```bash
mysql -h 127.0.0.1 -P 36001 -u root -pqazxsw12 -e \
  "USE \`ramsey-dev\`; SELECT s.stage_id, g.clique_count FROM stage s JOIN graph g ON s.base_graph_id=g.graph_id WHERE s.status='ACTIVE';"
```

Expected: new stage with `clique_count = 775838`. The new graph's red count is 19,811 (balance class preserved, sign flipped).

- [ ] **Step 5: Observe 2–3 more advances**

Subsequent stages re-census singles automatically; the surviving improvers (the other blue flips, re-evaluated against the new graph) should produce quick further drops before the pair sweep resumes carrying the load. Record the observed trajectory in `ramsey-mw/docs/workers/exhaustive-worker.md` (enumeration strategies section) and a short addendum in the investigations docs.

- [ ] **Step 6: Portainer deployment — STOP and confirm with the owner**

Per standing instruction, never push compose changes to the Portainer API without explicit confirmation. Present the diff and wait.

---

## Self-review notes

- **Spec coverage:** enumeration (Tasks 1-3), distributed-safety guard (4), worker PR (5), MW enum (6), QM totals + test (7), rollout + acceptance against the four known flips (8). UI needs no change (progress = processed/totalPairs, strategy is display-only).
- **Type consistency:** `WorkUnit::{SingleFlip, PairFlip}` and `index_to_work_unit`/`total_work_units` used consistently across Tasks 1-4; the strategy string `DUAL_EDGE_CARDINALITY_WITH_SINGLES` is identical in Rust enum, Java MW enum, QM branch, SQL UPDATE, and compose.
- **Deploy-order constraint:** MW must be deployed before (or together with) the QM env flip — QM stage creation passes the new strategy string to MW, which rejects unknown enum values. The rollout task restarts the whole stack on fresh images, satisfying this.
- **Deliberately out of scope:** same-color pair enumeration (the delta path double-counts shared cliques for same-color seed pairs — documented by `same_color_seed_pairs_count_shared_cliques_twice` in the merged regression suite — and needs an inclusion-exclusion fix first); vertex-row re-optimization; any Portainer push.
