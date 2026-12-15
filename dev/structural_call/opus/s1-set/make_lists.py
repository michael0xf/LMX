"""opus, 2026-11-29: the graph row lists of the 665-row set with their full pins, rebuilt from coder's A2 records.

The restored lists dev/acceptance/a4-wide/graph-full-*.tsv (Codex d1550217b) hold one number in the column `pin`; coder's
generator (steps/handoff/coder-20261129/coder-tools-20261129/g12_graph_list.py) wrote `expected_exit runs answer`, and
rows_set.py appends that column as the optional arguments of graph-check (EXPECTED-EXIT RUNS ANSWER [ENTRY]). Given one
number, graph-check takes it for the expected exit: every row is run as an expected refusal.

The pins are read back from the commands of coder's run of the same rows on the accepted A2 set (record.txt of
build2/coder-grammar-20261127/p0mix-a2/a2-05/accept/graph/graph-rows/NAME/): the interpreter's
`graph_trans 0 entry I -- run SOURCE R [E]` gives the answer I, the runs R and the entry E (bld_graph_check,
selfbuild/tools/build.lm2); the expected exit is 0 when I is 0, else 2 when both emit-checks answer I (a refusal of the
construction), 3 when only the native emit-check does (a refusal of the translation), 1 otherwise. The rows and their
order are those of the restored lists; only `pin` and `entry` are rewritten.

    python -I make_lists.py RESTORED_DIR RECORDS_DIR OUT_DIR
"""
import io
import os
import re
import sys

restored, records, out = sys.argv[1], sys.argv[2], sys.argv[3]
RUN = re.compile(r"^\$ \S*graph_trans\S* 0 entry (\d) -- run (\S+) (\d+)(?: (\S+))?\s*$")
EMIT = re.compile(r"^\$ \S*graph_trans\S* 0 entry (\d) -- emit-check (\S+) (\S+)")


def pin_of(name):
    path = os.path.join(records, name, "record.txt")
    lines = io.open(path, encoding="utf-8", errors="replace").read().splitlines()
    if not lines:
        # A row that timed out in coder's run has an empty record: the generator's default pin (g12_graph_list.py).
        print("%s: empty record, the default pin 0 1 0" % name)
        return "0 1 0", ""
    run = [RUN.match(l) for l in lines if RUN.match(l)]
    if len(run) != 1:
        raise SystemExit("%s: %d run commands" % (name, len(run)))
    answer, runs, entry = run[0].group(1), run[0].group(3), run[0].group(4) or ""
    native = forced = None
    for l in lines:
        m = EMIT.match(l)
        if m:
            where = m.group(3).replace("\\", "/")
            if "/native/" in where:
                native = m.group(1)
            elif "/forced/" in where:
                forced = m.group(1)
    if answer == "0":
        exit_ = "0"
    elif native == answer and forced == answer:
        exit_ = "2"
    elif native == answer:
        exit_ = "3"
    else:
        exit_ = "1"
    return "%s %s %s" % (exit_, runs, answer), entry


os.makedirs(out, exist_ok=True)
counts = {}
for k in (1, 2, 3, 4):
    src = os.path.join(restored, "graph-full-%d.tsv" % k)
    rows = io.open(src, encoding="utf-8").read().splitlines()
    made = [rows[0]]
    for line in rows[1:]:
        name, kind, source, pin, entry = line.split("\t")
        new_pin, new_entry = pin_of(name)
        if entry and entry != new_entry:
            raise SystemExit("%s: entry %r in the list, %r in the record" % (name, entry, new_entry))
        made.append("\t".join((name, kind, source, new_pin, new_entry)))
        counts[new_pin.split()[0]] = counts.get(new_pin.split()[0], 0) + 1
    io.open(os.path.join(out, "graph-full-%d.tsv" % k), "w", encoding="utf-8", newline="\n").write("\n".join(made) + "\n")
print("rows by expected exit:", dict(sorted(counts.items())), "total", sum(counts.values()))
