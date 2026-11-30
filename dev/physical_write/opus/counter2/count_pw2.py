"""opus, 2026-11-30: the lists of the physical-write counter pwn02 (make_pw_counter2.py) from the receipts of its runs.
Only the printed lines are used; the verdicts of a counter run are no evidence.

- PW-REF-KIND, PW-REF-PLACE, PW-GROUP, PW-EMIT-INT: counted as printed, per source and mode.
- The int branch of a path write: PW-INT-BEGIN <act> <form> ... PW-INT-END <act> <status>. A PW-INT-VIA-* or
  PW-INT-RESULT line belongs to the innermost open write with the same activation <act>; a line without one is a read
  outside the int branch of a path write and is dropped. At the END of a write its own line is kept by the form of its
  right side: form 2 (a name) its PW-INT-VIA-NAMED line; form 4 (a path or an index) its last PW-INT-VIA-PATH line;
  form 3 (a call) its last PW-INT-VIA-FOREIGN or PW-INT-RESULT line -- the reception of the call's result comes last in
  the read; a numeric sub-call of an argument at the same activation could stand there too, so such a row is read by
  hand. The kept line is listed as "INT <form> <status> <line>"; a write with no kept line is not listed.

    python -I count_pw2.py OUT_TSV DIR...

Each DIR is a receipts directory of s2_graph_part.sh (graph-rows/<row>/...) or of s2_selftests.sh; every *.log and
*.txt file under it is read (also *.out and *.err for the self-tests). OUT_TSV: source, mode, tag, count.
"""
import collections
import sys
from pathlib import Path

out = Path(sys.argv[1])
counts = collections.Counter()
FORMS = {"1": "literal", "2": "name", "3": "call", "4": "path", "5": "expr", "0": "other"}


def scan(source, mode, path):
    try:
        data = path.read_bytes().decode("utf-8", "replace")
    except OSError:
        return
    stack = []
    for raw in data.splitlines():
        at = raw.find("PW-")
        if at < 0:
            continue
        tag = raw[at:].strip()
        parts = tag.split()
        head = parts[0]
        if head == "PW-INT-BEGIN" and len(parts) == 3:
            stack.append({"act": parts[1], "form": parts[2], "lines": []})
            continue
        if head == "PW-INT-END" and len(parts) == 3:
            for i in range(len(stack) - 1, -1, -1):
                if stack[i]["act"] == parts[1]:
                    w = stack.pop(i)
                    form, lines = w["form"], w["lines"]
                    want = {"2": ("PW-INT-VIA-NAMED",), "4": ("PW-INT-VIA-PATH",),
                            "3": ("PW-INT-VIA-FOREIGN", "PW-INT-RESULT")}.get(form, ())
                    kept = [x for x in lines if x.split()[0] in want]
                    if kept:
                        counts[(source, mode, "INT %s %s %s" % (FORMS.get(form, form), parts[2], kept[-1]))] += 1
                    break
            continue
        if head.startswith("PW-INT-VIA-") or head == "PW-INT-RESULT":
            act = parts[-1]
            for i in range(len(stack) - 1, -1, -1):
                if stack[i]["act"] == act:
                    stack[i]["lines"].append(" ".join(parts[:-1]))
                    break
            continue
        if head == "PW-EMIT-INT" and len(parts) == 5 and parts[1] != "4":
            # The count of fields is read only for a node (kind 4); for any other right side it is no number.
            parts[3] = "-"
            tag = " ".join(parts)
        counts[(source, mode, tag)] += 1
    for w in stack:
        counts[(source, mode, "INT-UNCLOSED %s" % FORMS.get(w["form"], w["form"]))] += 1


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
    key = " ".join(tag.split()[:3]) if tag.startswith("INT ") else tag
    by_tag[key] += n
    sources[key].add(source)
for tag in sorted(by_tag):
    print("%-44s lines %6d  sources %4d" % (tag, by_tag[tag], len(sources[tag])))
print("sources with any line: %d" % len({k[0] for k in counts}))
