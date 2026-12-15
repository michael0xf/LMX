"""opus, 2026-11-30: the lists of the physical-write counter (make_pw_counter.py) from the receipts of its runs: for every
row of the graph set and every self-test, the "PW-<tag>" lines its logs carry. A "PW-SLOT ..." line is attributed to
the route of the last "PW-ROUTE ..." line before it in the same log (path or index); without one it belongs to
publication or a direct call of a self-test ("other"). Only the printed lines are used; the verdicts of a counter run are
no evidence.

    python -I count_pw.py OUT_TSV DIR...

Each DIR is a receipts directory of s2_graph_part.sh (graph-rows/<row>/...) or of s2_selftests.sh; every *.log and *.txt
file under it is read. OUT_TSV: source, mode, tag, count -- one row per distinct tag of a source and mode.
"""
import collections
import sys
from pathlib import Path

out = Path(sys.argv[1])
counts = collections.Counter()


def scan(source, mode, path):
    try:
        data = path.read_bytes().decode("utf-8", "replace")
    except OSError:
        return
    route = "other"
    for raw in data.splitlines():
        at = raw.find("PW-")
        if at < 0:
            continue
        tag = raw[at:].strip()
        if tag.startswith("PW-ROUTE "):
            route = tag.split(" ", 1)[1]
            continue
        if tag.startswith("PW-SLOT "):
            tag = tag + " @" + route
        counts[(source, mode, tag)] += 1


for d in sys.argv[2:]:
    base = Path(d)
    rows = base / "graph-rows"
    if rows.is_dir():
        for row in sorted(p for p in rows.iterdir() if p.is_dir()):
            for f in sorted(row.rglob("*")):
                if f.is_file() and f.suffix in (".log", ".txt"):
                    rel = f.relative_to(row).as_posix()
                    mode = rel.split("/")[0] if "/" in rel else rel.rsplit(".", 1)[0]
                    scan("graph/" + row.name, mode, f)
    else:
        for f in sorted(base.rglob("*")):
            if f.is_file() and f.suffix in (".log", ".txt", ".out", ".err"):
                scan("selftests/" + f.relative_to(base).as_posix(), "suite", f)

with out.open("w", encoding="utf-8", newline="\n") as w:
    w.write("source\tmode\ttag\tcount\n")
    for (source, mode, tag), n in sorted(counts.items()):
        w.write("%s\t%s\t%s\t%d\n" % (source, mode, tag, n))
by_tag = collections.Counter()
sources = collections.defaultdict(set)
for (source, mode, tag), n in counts.items():
    by_tag[tag] += n
    sources[tag].add(source)
for tag in sorted(by_tag):
    print("%-40s lines %6d  sources %4d" % (tag, by_tag[tag], len(sources[tag])))
print("sources with any line: %d" % len({k[0] for k in counts}))
