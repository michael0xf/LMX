#!/usr/bin/env python3
"""Apply a closers table (file, line, levels, closer) to the kernel draft and prove that the parse tree does not change.

    apply_closers.py REPO TABLE [--apply]

The closer goes before the original line; `--- at depth N, M` is one line `---` at depth N, then one at depth M, each indented
by four spaces per depth (the form of old_p0_closers.build). The bootstrap parse tree of every file, with the fence lines left
out, must be the same before and after.
"""
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

repo = Path(sys.argv[1])
table = Path(sys.argv[2])
apply = "--apply" in sys.argv
sys.path.insert(0, str(repo / "lmx-dev/bootstrap"))
from syntax import parse_source, BootstrapError


def fence(statement):
    return bool(statement.tokens) and all(t.text.startswith("-") and set(t.text) <= {"-"} for t in statement.tokens)


def dump(text, name):
    out = []

    def walk(items, level):
        for st in items:
            if fence(st) or not st.tokens:
                continue
            out.append((level, tuple(t.text for t in st.tokens)))
            walk(st.children, level + 1)

    walk(parse_source(text, name), 0)
    return out


rows = defaultdict(dict)
for line in table.read_text(encoding="utf-8").splitlines()[1:]:
    file, number, levels, closer = line.split("\t")
    assert closer.startswith("--- at depth "), (file, number, closer)
    depths = [int(x) for x in closer[len("--- at depth "):].split(",")]
    assert int(number) not in rows[file]
    rows[file][int(number)] = depths
problems = 0
inserted = 0
for file, places in sorted(rows.items()):
    path = repo / file
    original = path.read_text(encoding="utf-8")
    lines = original.split("\n")
    out = []
    for index, raw in enumerate(lines, start=1):
        for depth in places.get(index, []):
            out.append("    " * depth + "---")
            inserted += 1
        out.append(raw)
    new = "\n".join(out)
    try:
        same = dump(original, str(path)) == dump(new, str(path))
    except BootstrapError as error:
        same = False
        print("PARSE", file, error)
    if not same:
        problems += 1
        print("TREE CHANGED", file)
    if apply:
        path.write_bytes(new.encode("utf-8"))
print("files:", len(rows), "| fence lines:", inserted, "| tree problems:", problems)
