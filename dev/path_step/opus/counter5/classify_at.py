r"""opus, 2026-11-30: the pointer declarations of the rows with PS-DECL @ lines of pwn05c, by program text.

    python -I classify_at.py LINES_TSV TESTS_DIR

For each graph row with a PS-DECL @ line, prints every declaration `@: name value` of its .lm3 program with the form of
its value: "written Structure" (a bracket group holding a declaration), "none" (no value), "null" (the literal 0), or
"computed" (a name, a path, a call, an expression, a group holding one expression).
"""
import re
import sys
from pathlib import Path

lines, tests = Path(sys.argv[1]), Path(sys.argv[2])
rows = {}
for raw in lines.read_text(encoding="utf-8").splitlines()[1:]:
    source, mode, tag, count = raw.split("\t")
    if tag.startswith("PS-DECL @") and source.startswith("graph/"):
        rows.setdefault(source[6:], set()).add(tag)

DECL = re.compile(r"^\s*@:\s+(\S+)\s*(.*)$")
DECLARES = re.compile(r"(^|[\s(;])(@|[A-Za-z_][A-Za-z0-9_.]*):(\s|$)")
# An address: a name, a path of names and occurrence or index steps, or @name; optionally after a type word
# (`@: p int @i`).
ADDRESS = re.compile(r"^([A-Za-z_][A-Za-z0-9_.]*\s+)?@?[A-Za-z_][A-Za-z0-9_]*(\\(\[[0-9]+\])?[A-Za-z_][A-Za-z0-9_]*|\[[0-9]+\])*$")


def form(value):
    v = value.strip()
    if not v:
        return "none"
    if v == "0":
        return "null"
    if v.startswith("(") and DECLARES.search(v):
        return "written Structure"
    if ADDRESS.match(v):
        return "address"
    return "computed"


for row in sorted(rows):
    program = tests / (row + ".lm3")
    if not program.is_file():
        print("%s\t%s\tno program" % (row, ",".join(sorted(rows[row]))))
        continue
    found = []
    for n, text in enumerate(program.read_text(encoding="utf-8").splitlines(), 1):
        m = DECL.match(text)
        if m:
            found.append("%d %s=%s" % (n, m.group(1), form(m.group(2))))
    print("%s\t%s\t%s" % (row, ",".join(sorted(rows[row])), "; ".join(found)))
