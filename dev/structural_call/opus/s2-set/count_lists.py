"""opus, 2026-11-29: the two lists of the S2 counter (Fable, section 23.4 and FABLE-OPUS-S2-COUNTER-20261129-01) from the
receipts of the counter build of the accepted S1 kernel (dev/structural_call/opus/s2-kernel/counter-tree/): the rows of
the graph set and the kernel self-tests whose launches print "S2-NULL-PARENT <code>" (lmx_graph_callee_data, the
parent-0 branch) or "S2-RECORD-PARENT <code> <record>" (the data returned is a record of modifiers). Only the printed
lines are used; the verdicts of the counter run are no evidence (its stderr differs).

    python -I count_lists.py GRAPH_ROWS SELFTESTS_DIR OUT_TSV

GRAPH_ROWS is the graph-rows directory of s2_graph_set.sh (one directory per row: interp.log, native/, forced/);
SELFTESTS_DIR the receipts of s2_selftests.sh (every file under it is read). OUT_TSV: source, mode, line, code, record,
count -- one row per distinct printed line of a source and mode.
"""
import collections
import sys
from pathlib import Path

rows, selftests, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
counts = collections.Counter()


def scan(source, mode, path):
    try:
        data = path.read_bytes().decode("utf-8", "replace")
    except OSError:
        return
    for line in data.splitlines():
        line = line.strip()
        for kind in ("S2-NULL-PARENT", "S2-RECORD-PARENT"):
            at = line.find(kind + " ")
            if at >= 0:
                parts = line[at:].split()
                code = parts[1] if len(parts) > 1 else "-"
                record = parts[2] if len(parts) > 2 else ""
                counts[(source, mode, kind, code, record)] += 1


for row in sorted(p for p in rows.iterdir() if p.is_dir()):
    for f in sorted(row.rglob("*")):
        if f.is_file() and f.suffix in (".log", ".txt"):
            rel = f.relative_to(row).as_posix()
            mode = rel.split("/")[0] if "/" in rel else rel.rsplit(".", 1)[0]
            scan("graph/" + row.name, mode, f)
if selftests.is_dir():
    for f in sorted(selftests.rglob("*")):
        if f.is_file() and f.suffix in (".log", ".txt", ".out", ".err"):
            scan("selftests/" + f.relative_to(selftests).as_posix(), "suite", f)

with out.open("w", encoding="utf-8", newline="\n") as w:
    w.write("source\tmode\tline\tcode\trecord\tcount\n")
    for (source, mode, kind, code, record), n in sorted(counts.items()):
        w.write("%s\t%s\t%s\t%s\t%s\t%d\n" % (source, mode, kind, code, record, n))
sources = {k[0] for k in counts}
print("lines %d, sources %d (graph %d, selftests %d), NULL %d, RECORD %d" % (
    sum(counts.values()), len(sources), len([s for s in sources if s.startswith("graph/")]),
    len([s for s in sources if s.startswith("selftests/")]),
    sum(n for k, n in counts.items() if k[2] == "S2-NULL-PARENT"),
    sum(n for k, n in counts.items() if k[2] == "S2-RECORD-PARENT")))
