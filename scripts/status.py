"""Regenerate STATUS.md from the published family index, or verify it with --check."""
import csv
import hashlib
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
LEDGER = ROOT / "results-readmes/results/ledger"
STATES = {"certified": "closed", "tree-full": "closed", "restriction": "closed",
          "tree-sample": "solved", "none": "open"}


def records(filename):
    with (LEDGER / filename).open(encoding="utf-8", newline="") as f:
        result = {}
        for row in csv.DictReader(f, delimiter="\t"):
            name = row["family"]
            if not name or name in result or None in row or None in row.values():
                raise ValueError(f"{filename}: duplicate or malformed entry for {name}")
            result[name] = row
    return result


def render():
    rows = records("family-index.tsv")
    guide = (LEDGER / "README-family-index.md").read_text()
    stamp = re.search(r"^# Family index \((\d{4}-\d\d-\d\d \d\d:\d\dZ)", guide)[1]
    digest = hashlib.sha256((LEDGER / "family-index.tsv").read_bytes()).hexdigest()
    by_order = {n: Counter() for n in range(282, 287)}
    all_rows = Counter()
    evidence = {"tree-full": records("cube-tree-closures.tsv"),
                "tree-sample": records("cube-tree-sampled.tsv"),
                "restriction": records("implied-fixedpoint-all.tsv")}
    for kind in ("tree-full", "tree-sample"):
        if evidence[kind].keys() - rows.keys():
            raise ValueError(f"Missing {kind} entries in the public index")
    if evidence["tree-full"].keys() & evidence["tree-sample"].keys():
        raise ValueError("Overlapping full and sampled tree ledgers")
    for name, row in rows.items():
        level = row["certification"].split(":")[0].split(" of ")[0]
        if STATES[level] != row["status"] or (level != "none" and not row["evidence"]):
            raise ValueError(f"Inconsistent certification for {name}")
        if level in evidence and name not in evidence[level]:
            raise ValueError(f"Missing {level} ledger entry for {name}")
        if row["class"] == "wave 3":
            by_order[int(row["dots"])][level] += 1
        all_rows[level] += 1
    total = sum(by_order.values(), Counter())
    expected = [int(v.strip().replace(",", "")) for v in
                next(line for line in guide.splitlines() if line.startswith("| wave 3 |")).split("|")[2:-1]]
    if expected != [total[k] for k in ("certified", "tree-full", "tree-sample", "restriction", "none")] + [sum(total.values())]:
        raise ValueError("Wave 3 totals disagree with the family index guide")
    if any(not counts for counts in by_order.values()) or sum(total.values()) != 2674:
        raise ValueError("Incomplete wave 3 cohort")
    closed = total["certified"] + total["tree-full"] + total["restriction"]

    note = (ROOT / "docs/2026-12-07-note-r88-draft.md").read_text()
    summary = (f"So {closed:,} are closed, {total['tree-sample']:,} are solved with a 5% sample check only, "
               f"and {total['none']:,} are open ({by_order[282]['none']:,} at 282)")
    if summary not in note:
        raise ValueError("The research note and the family index report different wave 3 totals")

    def line(label, counts):
        values = [sum(counts.values())] + [counts[k] for k in STATES]
        return f"| {label} | " + " | ".join(f"{v:,}" for v in values) + " |"

    table = "\n".join(line(n, counts) for n, counts in by_order.items())
    return f"""# Search status

[Overview](README.md) · [Results and evidence](RESULTS.md) · [Primer](docs/PRIMER.md) · [Archive](docs/README.md)

**Ledger snapshot · {stamp}** (UTC)

## Wave 3 · 282–286 vertices

**{closed:,} of {sum(total.values()):,} families closed** under their recorded symmetry assumptions. Another **{total['tree-sample']:,}** have sampled proof checks. **{total['none']:,}** remain open, including **{by_order[282]['none']:,}** at the target order of 282.

These families use one cyclic symmetry acting on groups of vertices of unequal sizes. Each row counts named families, including equivalent presentations. The percentages of families finished do not measure the fraction of all colourings explored.

| Vertices | Families | Direct proof | Full tree | Restriction | 5% sample | Open |
|---:|---:|---:|---:|---:|---:|---:|
{table}
{line('**Wave 3**', total)}

**Closed** adds the first three evidence columns. A full tree has a proof for every leaf and a coverage check. Restriction transfers a certified result by deleting fixed vertices. Sampled trees have coverage checked and only a subset of proofs verified. They remain separate until full verification.

## Wider public index

The [public index](results-readmes/results/ledger/family-index.tsv) includes wave 3 plus selected other screens and trees. The following row already contains the wave 3 counts above.

| Scope | Families | Direct proof | Full tree | Restriction | 5% sample | Open |
|---|---:|---:|---:|---:|---:|---:|
{line('All indexed names', all_rows)}

## Research priorities

Follow the [30-day plan](docs/2026-12-18-plan-claude.md) through January 16, 2027. Its midpoint review is January 4–5.

1. Since December 20, whole-family solves come first for every open 282-vertex family: one SAT run on the whole family with CaDiCaL's `sat` configuration, at rising CPU limits of 300, 1,200 and 3,600 seconds, each limit only on the families the previous one left open. The 300- and 1,200-second passes refuted 13 + 18 = 31 families at 1.6–4.3 CPU-hours per refutation, about 30 times less than the trees then spent per closure; 18 of the 31 were trees that had stalled. All 31 passed independent proof checks by 03:03 UTC on December 21. Neither pass found a K8-free colouring. Later passes, including the 3,600-second pass at 282, are reported with their dates in the [zero-hunt report](results-readmes/results/zerohunt-20261220/README.md).
2. Then the trees: finish the fresh 282-vertex families, then the parked trees. Since December 19 every tree on the main machine and the rented ones runs with CPU-time limits and one rerun with a new random seed before a stalled case is split. On two test trees this used 24% and 48% less solver CPU than splitting at once; both passed full proof checks on December 19. Its effect in production is being measured. Once the fresh queue is empty, parked trees get rising budgets: every one reaches 24 CPU-hours in total before any gets 48, then 96. Cheap rented ARM machines also solve parked trees; their results count only after local checks.
3. Done December 20: all 81 sampled 282-vertex trees from the December 18 plan were fully certified on local machines, with no failures. Each also certifies the 283–284 families that restrict to it. Trees closed since then are sample-checked first and fully certified later. See [evidence by claim](RESULTS.md).
4. Next in the plan: a better split choice for the parked trees, the unrestricted Paley completion pilot, and distance (Toeplitz) colourings within a fixed time limit.

## Where the numbers come from

Local bookkeeping refreshes the [family index and guide](results-readmes/results/ledger/README-family-index.md) every six hours from run files, checker verdicts and ledgers. The private SQLite inventory rebuilds daily from those records and includes the public index plus millions of other names. Its snapshot can lag the ledger. Publication is a separate step.

This page uses the published index so the totals are reproducible without private data. Run `python3 scripts/status.py --check` from the repository root to verify the page and local Markdown links. Run `python3 scripts/status.py` to regenerate it. Priorities are editorial.

Index SHA-256 · `{digest}`
"""


def check_links():
    missing = []
    for path in ROOT.rglob("*.md"):
        fenced = False
        for i, line in enumerate(path.read_text().splitlines(), 1):
            if line.lstrip().startswith(("```", "~~~")):
                fenced = not fenced
                continue
            if fenced:
                continue
            for link in re.findall(r"\]\(([^()\s]+)\)", line):
                dest = unquote(re.split(r"[?#]", link)[0])
                if dest and ":" not in dest and not (path.parent / dest).exists():
                    missing.append(f"{path.relative_to(ROOT)}:{i} {link}")
    if missing:
        raise ValueError("Missing local link targets\n" + "\n".join(missing))


if __name__ == "__main__":
    page = ROOT / "STATUS.md"
    text = render()
    if sys.argv[1:] == ["--check"]:
        if page.read_text() != text:
            raise SystemExit("STATUS.md is stale. Run python3 scripts/status.py")
        check_links()
        print("Status, ledger counts and local Markdown links verified.")
    elif len(sys.argv) == 1:
        page.write_text(text)
    else:
        raise SystemExit("Usage: python3 scripts/status.py [--check]")
