"""Write STATUS.md and its chart from the tables in ledgers/, or verify them with --check. Standard library only.

    python3 scripts/status.py            # rewrite STATUS.md and docs/img/wave-3.svg
    python3 scripts/status.py --check    # fail if they are stale, if the ledgers disagree, or if a local link is broken
"""
import csv
import hashlib
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
LEDGER = ROOT / "ledgers"
CHART = ROOT / "docs/img/wave-3.svg"
# evidence level in the index -> what we may say about the family
STATES = {"certified": "closed", "tree-full": "closed", "restriction": "closed",
          "tree-sample": "solved", "none": "open"}
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
RULED_OUT, SAMPLE, OPEN, INK, MUTED, GRID = "#1757ac", "#519ced", "#dedede", "#191919", "#666666", "#efefef"


def records(filename):
    with (LEDGER / filename).open(encoding="utf-8", newline="") as f:
        result = {}
        for row in csv.DictReader(f, delimiter="\t"):
            name = row["family"]
            if not name or name in result or None in row or None in row.values():
                raise ValueError(f"{filename}: duplicate or malformed entry for {name}")
            result[name] = row
    return result


def tally():
    """(wave 3 by number of vertices, all indexed names, index time stamp), after cross-checking the ledgers."""
    rows = records("family-index.tsv")
    guide = (LEDGER / "family-index-guide.md").read_text(encoding="utf-8")
    stamp = re.search(r"^# Family index \((\d{4}-\d\d-\d\d \d\d:\d\dZ)", guide)[1]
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
    return by_order, all_rows, stamp


def closed(counts):
    return counts["certified"] + counts["tree-full"] + counts["restriction"]


def chart(by_order):
    """One stacked bar per number of vertices: ruled out, certified on a 5% sample, open."""
    left, top, width, row, thick = 104, 74, 560, 38, 22
    top_value = 800
    scale = width / 850
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 {top + 5 * row + 40}" width="720" role="img" '
           'font-family="-apple-system, BlinkMacSystemFont, Segoe UI, Helvetica, Arial, sans-serif">',
           "<title>Wave 3 families by number of vertices: ruled out, certified on a 5% sample, open</title>",
           f'<rect width="720" height="{top + 5 * row + 40}" rx="8" fill="#ffffff"/>',
           f'<text x="24" y="30" font-size="15" font-weight="600" fill="{INK}">Wave 3 families, by number of vertices</text>']
    x = 24
    for colour, name in ((RULED_OUT, "Ruled out"), (SAMPLE, "Certified on a 5% sample"), (OPEN, "Open")):
        out.append(f'<rect x="{x}" y="44" width="12" height="12" rx="3" fill="{colour}"/>'
                   f'<text x="{x + 18}" y="54" font-size="12" fill="{MUTED}">{name}</text>')
        x += 40 + 6.6 * len(name)
    bottom = top + 5 * row
    for v in range(0, top_value + 1, 200):
        gx = left + v * scale
        out.append(f'<line x1="{gx:.1f}" y1="{top}" x2="{gx:.1f}" y2="{bottom}" stroke="{GRID if v else "#c8c8c8"}"/>'
                   f'<text x="{gx:.1f}" y="{bottom + 18}" font-size="12" fill="{MUTED}" text-anchor="middle">{v}</text>')
    for i, (n, c) in enumerate(by_order.items()):
        y = top + i * row + (row - thick) / 2
        out.append(f'<text x="{left - 12}" y="{y + 15.5}" font-size="13" fill="{INK}" text-anchor="end">{n} vertices</text>')
        parts = [(closed(c), RULED_OUT, "#ffffff"), (c["tree-sample"], SAMPLE, INK), (c["none"], OPEN, INK)]
        parts = [p for p in parts if p[0]]
        gx = left
        for j, (v, colour, ink) in enumerate(parts):
            w = v * scale - (2 if j < len(parts) - 1 else 0)
            if j < len(parts) - 1:
                out.append(f'<rect x="{gx:.1f}" y="{y}" width="{max(w, 1):.1f}" height="{thick}" fill="{colour}"/>')
            else:                                       # the data end is rounded, the baseline square
                r = min(4, w / 2)
                out.append(f'<path d="M{gx:.1f} {y}h{w - r:.1f}a{r} {r} 0 0 1 {r} {r}v{thick - 2 * r}a{r} {r} 0 0 1 -{r} {r}h-{w - r:.1f}z" '
                           f'fill="{colour}"/>')
            if w > 8 * len(str(v)) + 12:
                out.append(f'<text x="{gx + 8:.1f}" y="{y + 15.5}" font-size="12" fill="{ink}">{v}</text>')
            gx += v * scale
    return "\n".join(out + ["</svg>"]) + "\n"


def passes():
    with (LEDGER / "passes.tsv").open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def pass_tables(rows):
    """Markdown for the passes in progress and for the finished ones."""
    limit = lambda r: f"{int(r['limit_cpu_s']):,} s"
    what = {"282": "Wave 3, 282 vertices", "283–286": "Wave 3, 283–286 vertices"}
    name = lambda r: what.get(r["vertices"]) or r["pass"].rsplit(",", 1)[0].replace("140–281, ", "Below 282: ")
    found = lambda r: f"{r['colourings']} (largest: {r['largest']} vertices)" if r["largest"] else r["colourings"]
    per = lambda h: f'{h:.1f}' if h >= 0.05 else f'{h * 3600:.0f} s'          # the fast census: seconds, not 0.0 hours
    live = ["| Search | Limit per family | Families | Tried | Ruled out | K8-free colourings found | State |",
            "|---|---:|---:|---:|---:|---:|---|"]
    done = ["| Search | Limit per family | Families | Ruled out | K8-free colourings | CPU-hours | CPU-hours per family ruled out | Ended |",
            "|---|---:|---:|---:|---:|---:|---:|---|"]
    for r in rows:
        n = int(r["families"])
        if r["state"] == "finished":
            k, cpu = int(r["ruled_out"]), float(r["cpu_hours"])
            year, month, day = r["to"].split("-")
            ended = f"{day}\u00a0{MONTHS[int(month) - 1]}\u00a0{year}"
            done.append(f"| {name(r)} | {limit(r)} | {n:,} | {k:,} | {found(r)} | {cpu:,.0f} | {per(cpu / k) if k else '–'} | {ended} |")
        else:
            live.append(f"| {name(r)} | {limit(r)} | {n:,} | {int(r['tried']):,} | {int(r['ruled_out']):,} | {found(r)} | {r['state']} |")
    if len(live) == 2:                     # no pass is running: say so instead of an empty table
        live = ["No pass over whole families is running. The [plan](PLAN.md) says what the machines are doing."]
    return "\n".join(live), "\n".join(done)


def render():
    by_order, all_rows, stamp = tally()
    total = sum(by_order.values(), Counter())
    note = (ROOT / "docs/research-note.md").read_text(encoding="utf-8")
    summary = (f"So {closed(total):,} are closed, {total['tree-sample']:,} are certified on a 5% sample, "
               f"and {total['none']:,} are open ({by_order[282]['none']:,} at 282)")
    if summary not in note:
        raise ValueError("The research note and the family index report different wave 3 totals")
    digest = hashlib.sha256((LEDGER / "family-index.tsv").read_bytes()).hexdigest()
    rows = passes()
    live, done = pass_tables(rows)
    as_of = max(r["last_result"] for r in rows if r["last_result"])

    def line(label, counts):
        values = [sum(counts.values())] + [counts[k] for k in STATES]
        return f"| {label} | " + " | ".join(f"{v:,}" for v in values) + " |"

    table = "\n".join(line(n, counts) for n, counts in by_order.items())
    return f"""# Search status

[Home](README.md) · [Results](RESULTS.md) · [Plan](PLAN.md) · [Primer](docs/PRIMER.md) · [Map](MAP.md)

**No K8-free colouring of 282 vertices has been found.** The best has 24,927 one-colour copies of K8. We need zero.

This page is generated from the public [ledgers](ledgers/README.md). Family counts as of {stamp}, searches as of {as_of}
(UTC). A colouring is counted here only after independent programs have recounted it.

## Running now

{live}

A *family* is every colouring that keeps one symmetry. A search either rules a family out, finds a colouring, or reaches
its time limit, which settles nothing.

## Wave 3: the main search at 282–286 vertices

![Wave 3 families by number of vertices](docs/img/wave-3.svg)

**{closed(total):,} of {sum(total.values()):,} families are ruled out.** Another {total['tree-sample']:,} are certified on a 5% sample of their
proofs, and {total['none']:,} are open, {by_order[282]['none']:,} of them at the target of 282 vertices.

| Vertices | Families | Direct proof | Full tree | Restriction | Certified (5% sample) | Open |
|---:|---:|---:|---:|---:|---:|---:|
{table}
{line('**All**', total)}

- **Direct proof:** the whole family was refuted in one run, and an independent checker verified the proof.
- **Full tree:** the family was split into cases, and every case's proof was checked.
- **Restriction:** deleting fixed vertices, or whole orbits, turns the family into one that is already ruled out.
- **Certified (5% sample):** the family was split into cases that provably cover everything, and a random 5% of the proofs
  were checked. All 91 sampled trees that were later checked in full, about 263,000 proofs, passed.

Being ruled out applies to that family only. The share of families finished says nothing about the share of all colourings
explored, and other kinds of colouring remain possible. [More on wave 3](experiments/wave-3/README.md).

## Finished passes over whole families

Each pass gave every family that was still open one attempt, with the time limit shown. At 282 vertices and above, “ruled out” means
that the proof was checked. Below 282 it is the solver's own answer, and a random 5% of those proofs were checked.

{done}

A timeout is weak evidence that a family is empty: in families of 120 or more parts the solver has
[missed colourings known to be there](experiments/below-282.md).

## Everything in the public index

The [family index](ledgers/family-index.tsv) holds wave 3 plus selected families from other searches. This row includes the
wave 3 counts above.

| Scope | Families | Direct proof | Full tree | Restriction | Certified (5% sample) | Open |
|---|---:|---:|---:|---:|---:|---:|
{line('All indexed families', all_rows)}

The other searches, with their own counts, are summarised in [Experiments by topic](experiments/README.md).

---
`python3 scripts/status.py --check` rebuilds this page from the ledgers and verifies it. Index SHA-256 `{digest}`
"""


def check_links():
    missing = []
    for path in ROOT.rglob("*.md"):
        fenced = False
        for i, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if line.lstrip().startswith(("```", "~~~")):
                fenced = not fenced
                continue
            if fenced:
                continue
            for link in re.findall(r"\]\(([^()\s]+)\)", re.sub(r"`[^`]*`", "", line)):
                dest = unquote(re.split(r"[?#]", link)[0])
                if dest and ":" not in dest and not (path.parent / dest).exists():
                    missing.append(f"{path.relative_to(ROOT)}:{i} {link}")
    if missing:
        raise ValueError("Missing local link targets\n" + "\n".join(missing))


if __name__ == "__main__":
    page = ROOT / "STATUS.md"
    text, svg = render(), chart(tally()[0])
    if sys.argv[1:] == ["--check"]:
        if page.read_text(encoding="utf-8") != text or CHART.read_text(encoding="utf-8") != svg:
            raise SystemExit("STATUS.md or its chart is stale. Run python3 scripts/status.py")
        check_links()
        print("Status page, chart, ledger counts and local links verified.")
    elif len(sys.argv) == 1:
        CHART.parent.mkdir(parents=True, exist_ok=True)
        page.write_text(text, encoding="utf-8")
        CHART.write_text(svg, encoding="utf-8")
    else:
        raise SystemExit("Usage: python3 scripts/status.py [--check]")
