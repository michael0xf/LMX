"""opus, 2026-11-30: the lists of the physical-write counter pwn05 (make_pw_counter5.py) from the receipts of its runs.
Only the printed PS and PW-UNINIT lines are used; the verdicts of a counter run are no evidence. Every PW4 line is counted as
printed, per source and mode.

    python -I count_pw3.py OUT_TSV DIR...

Each DIR is a receipts directory of s2_graph_part.sh (graph-rows/<row>/...) or of s2_selftests.sh; every *.log and
*.txt file under it is read (also *.out and *.err for the self-tests). OUT_TSV: source, mode, tag, count.
"""
import collections
import re

TAGS = re.compile(r"(PS-THROUGH|PS-DECL5|PS-DECL|PS-FN|PS-SERVICE|PS-HEAD|PW-UNINIT)\b")
import sys
from pathlib import Path

out = Path(sys.argv[1])
counts = collections.Counter()


def scan(source, mode, path):
    try:
        data = path.read_bytes().decode("utf-8", "replace")
    except OSError:
        return
    for raw in data.splitlines():
        m = TAGS.search(raw)
        if m:
            counts[(source, mode, raw[m.start():].strip())] += 1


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
    print("%-44s lines %6d  sources %4d" % (tag, by_tag[tag], len(sources[tag])))
print("sources with any line: %d" % len({k[0] for k in counts}))
