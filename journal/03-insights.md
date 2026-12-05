# Structural and mathematical lessons

These are the findings most likely to transfer. Each states the claim, the evidence, and where to verify it.

## 1. Local search does not find structured Ramsey colourings near the bound

**Claim.** At the edge of Ramsey territory, good colourings are rare and highly structured (Paley, Mathon doubles).
Local search, plain or restricted to a structured subspace, does not rediscover them from scratch.

**Evidence.**
- SA, VDS and tabu all gave 0 improvements at 282 (`02-approaches.md` A2–A4).
- A doubled local search at k = 6 on 76 vertices stalls near 1,700, although the Mathon double D(P37+∞) has 0 K6;
  plain search there reaches 386 (`dead/README.md`).
- The literature's diagonal records since 1989 came from **near-miss structured colourings plus deletion and
  repair**, never from search starting cold (lit scan, 2026-10-19).

**So:** use exact solvers on structured families for big steps, and local search only for the last few conflicts of
a near-miss.

## 2. Paley(281) is isolated

- **No one-vertex extension:** QR is the unique K8-free completion of Paley(281) − v (`02-approaches.md` B6). Paley+1
  floors at ~24.9–25.8K K8, and that floor is characteristic of the construction (6 seeds within 3.2%).
- **Local rigidity:** Paley(281) is locked to windowed moves of up to 128 edges, and every row is locked.
- **Its colour neighbourhoods are 140-vertex K7-free sets** (a K7 there plus v would be a K8). P(281) has 5,979,680
  mono K7: every one is a potential K8 through a new vertex.

## 3. Dead basins: one rigid conflict can trap a search forever (2026-11-30)

**Claim.** In a "core + extras" colouring, extras whose rows are heavy in one colour must be pairwise joined in the
*other* colour.
- Two red-heavy rows share a red neighbourhood full of red K6s, so a red edge between them would create thousands of
  K8s.
- So the red-heavy extras form a blue clique, which can hold at most 7 (K8-free). Likewise the blue-heavy extras form
  red cliques.
- Once such a K7 is full, any vertex joined to all of it in that colour closes a K8 that costs ≥ 4,000 to break.
- Descent loves this trap: one unbreakable conflict counts the same as one easy conflict, and accepting it sheds
  dozens of others.

**Evidence** (c204 ladder at K244/K245; `dead/README.md`):
- the red-heavy class CL = {15, 44, 79, 136, 223, 230, 242}, red to 154–170 of 202 core vertices;
- 85% of rung-245 tries ended dead, including **every** state below ~100 conflicts;
- break costs were measured exactly: 4,000–116,000 per edge.

**Remedy:**
- forbid completing rigid K7s (`repair --guard-file`);
- never start a try already complete (`repair_ladder.py --avoid`).

**General lesson:** score states by whether their conflicts are breakable (`rigid.py` gives each conflict's cheapest
net break cost), not by count alone. Both mutants in the December kernel work also reported *better-looking* counts.
Low counts lie.

## 4. Capacity of the c204 core: why the ladder cannot reach 282 (2026-11-30)

**Claim.** In a ladder state, every mono K8 contains **≥ 2 extras**. c204 has no mono K7: its 102-point two-graph has
no complete or empty 7-set.

**The kinds of extras, measured on K246:**

| kind | count | what it is | why it is capped |
|---|---|---|---|
| copies | ~20 | a core row within distance 0–6 of one core vertex | doubling constraints: every core edge except the anti-twins lies in ~1,656 mono K6s, so each colour's copied set is a clique of the other colour, about 6 at most |
| red-heavy | 7 | red to 154–170 core vertices | at most 7 (§3) |
| blue-heavy | ~14 | red to 47–98 | at most 7 per red K7 class |
| the ∞ pair | 2 | Mathon's | — |

- **Copies are free against the core** (a core vertex's neighbourhood holds no K6), but capped against each other as
  shown.
- **Generic new two-graph points are pairwise incompatible:** 0 of 12 random pairs could take either edge colour,
  sharing 70–1,369 red and 50–1,131 blue K6s.

**So:** this construction saturates near K246–250. Reaching 282 needs ~78 extras against caps of ~35–40. **A new rung
needs a new kind of vertex or a new core.** [`dead/README.md`, "Why the core saturates"]

## 5. Mathon doubling: special to k = 7 at 204

- D(P(q)+∞) has 0 mono K_k:
  - k = 5 for q = 13, 17;
  - k = 6 for q = 29, 37 (not 41);
  - k = 7 for q = 73, 89, 101 (not 97).
- At k = 8: D(P137+∞) has 1.93M and D(P149+∞) 1.65M mono K8, ~7× better than random but useless.
- The largest Q_p with ω = 6 is p = 109, which gives only 221.

[`dead/mathon/dpaley.py`]

## 6. Rung cost and seed quality

- Ladder rung cost grew 5–6× per rung (241 → 244).
- **Seed quality dominates, by 5–10×.** Some K24x seeds extend far more easily than others.
- An extend-1000 proxy is a **null** seed screen: it ranks the 242 seeds opposite to their yield.
- One-row extensions near n ≈ 243 need hours of CDCL (one del64 instance: CaDiCaL 11,455 s). WalkSAT solves
  many-solution rows in seconds but stalls on isolated ones.

[raw `project_thirty_day_plan_nov2026.md`]

## 7. Verification culture (what kept results honest)

- **Every claimed zero is recounted by independent counters** (`05-tools.md` §1).
- **Every kernel optimisation is checked against recorded output from the previous build:** end lines with memo
  counters, plus output md5s. Each check is mutation-tested.
  - December compress mutant: 394 → 3,102, 48 → **45**, 1,838 → **23**.
  - December guard-index mutant: 394 → 277.
  - Wrong kernels report *better* numbers.
- **Measure performance A/B alternating,** on the same input and seed, with a noise floor (skill
  `measuring-performance-changes`). Identical builds drift 1.5–5% between windows.
