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
    summary = (f"So {closed:,} are closed, {total['tree-sample']:,} are certified on a 5% sample, "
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

**{closed:,} of {sum(total.values()):,} families closed** under their recorded symmetry assumptions. Another **{total['tree-sample']:,}** are certified on a 5% sample of their proofs. **{total['none']:,}** remain open, including **{by_order[282]['none']:,}** at the target order of 282.

These families use one cyclic symmetry acting on groups of vertices of unequal sizes. Each row counts named families, including equivalent presentations. The percentages of families finished do not measure the fraction of all colourings explored.

| Vertices | Families | Direct proof | Full tree | Restriction | Certified (5% sample) | Open |
|---:|---:|---:|---:|---:|---:|---:|
{table}
{line('**Wave 3**', total)}

**Closed** adds the first three evidence columns. A full tree has a proof for every leaf and a coverage check. Restriction transfers a certified result by deleting fixed vertices. **Certified (5% sample)** is a tree whose coverage is checked completely and whose proofs are checked on a random 5% sample. It has its own column so the caveat stays visible. All 91 sampled trees that were later checked in full, about 263,000 proofs, passed.

## Wider public index

The [public index](results-readmes/results/ledger/family-index.tsv) includes wave 3 plus selected other screens and trees. The following row already contains the wave 3 counts above.

| Scope | Families | Direct proof | Full tree | Restriction | Certified (5% sample) | Open |
|---|---:|---:|---:|---:|---:|---:|
{line('All indexed names', all_rows)}

## Research priorities

Follow the [30-day plan](docs/2026-12-18-plan-claude.md) through January 16, 2027. Revision 4 (December 21–22) at its top is the current version, and the next review comes when the test below 282 ends.

1. **Now (December 21–23): the last whole-family pass at 283–286**, with one CPU-hour per family still open there. Whole-family solves with CaDiCaL's `sat` configuration refuted 34 of the 259 families then open at 282, for 1.6, 4.3 and 73 CPU-hours per refutation at limits of 300, 1,200 and 3,600 seconds. At 283–286 the first two limits refuted 52 of 951, for 6.0 and 7.6 CPU-hours each. No pass has found a K8-free colouring. Dates and tables are in the [pass report](results-readmes/results/zerohunt-20261220/README.md).
2. **Next, on every machine: do families of this kind have K8-free colourings below 282 vertices, and where do they stop?** All 60,839 families with at most 100 parts on 140–281 vertices, and a random sample of about 3,500 larger ones, get up to 300 CPU-seconds each. The answer decides whether more work on the remaining 282 families is worth its cost. See the [test below 282](results-readmes/results/below282-20261221/README.md).
3. **Then, by that result:** either extend a colouring found near 281, or decide between the remaining 282 trees, longer limits, and new kinds of families. The cube trees at 282 are paused meanwhile; their cost had risen above 100 CPU-hours per closure.
4. **Waiting:** distance (Toeplitz) colourings, whose tools are built and tested, and a better way to split the stalled trees.
5. **Paused in the backlog:** a proof certificate for the unrestricted Paley completion case. The result stands on complete solver runs with checked coverage, and a certificate would not change the search.

Trees are certified on a 5% sample of their proofs, and no further full tree checks are planned.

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
