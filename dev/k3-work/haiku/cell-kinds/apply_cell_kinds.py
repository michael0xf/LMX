#!/usr/bin/env python3
# apply_cell_kinds.py TREE  (haiku, 30 December 2026; for fifth: the mechanical move of three entities of Builder into a new file)
#
# TREE is a tree extracted from `git archive refs/opus/233D lmx-dev/kernel-3 tools`: its root holds lmx-dev/kernel-3 and tools/.
# The script does, and writes nothing outside TREE:
#   1. moves builder.lm2 lines 3097..3162 (the `---` before `cells:`, the constants cells, arena_word_to_int, list_place_to_int,
#      up to `return: Builder\cells\call`) into the new file lmx-dev/kernel-3/kernel/cell_kinds.lm2 as the group `CellKinds:`
#      (the same frame as builder.lm2: include, immutable:, the group at four spaces, its members at eight);
#   2. renames in every .lm2 under lmx-dev/kernel-3/kernel and lmx-dev/kernel-3/tests (the new file included):
#        Builder\cells\                       -> CellKinds\cells\
#        Builder\list_place_to_int\           -> CellKinds\list_place_to_int\
#        Builder\arena_word_to_int\statement  -> CellKinds\arena_word_to_int\statement
#   3. adds cell_kinds to the graph component in tools/layout_src.sh (the list of the files the layout checks);
#   4. checks: the anchors of step 1 (asserted before anything is written), no old name left (grep without a remainder),
#      and the layout script on the tree (every file in a component, every listed file present).
# The run prints one report: the counts, the files changed, the check results. Exit 0 only when every check is clean.
import os
import re
import subprocess
import sys

MOVE_FROM = 3097   # 1-based: the `---` line before `cells:`
MOVE_TO = 3162     # 1-based: `return: Builder\cells\call`, the last line of the moved block
NEW_NAME = "cell_kinds.lm2"
RENAMES = [
    ("Builder\\cells\\", "CellKinds\\cells\\"),
    ("Builder\\list_place_to_int\\", "CellKinds\\list_place_to_int\\"),
    ("Builder\\arena_word_to_int\\statement", "CellKinds\\arena_word_to_int\\statement"),
]
HEADER = [
    'include: "<stddef.h>"',
    "",
    "# The kinds of the cells of code, moved out of Builder with their text unchanged: the cells (constants), the word of a",
    "# statement and the cell of a list place. The group is CellKinds; the names of its members are the same as before.",
    "immutable:",
    "    CellKinds:",
    "        import: @layout",
]


def read_lines(path):
    with open(path, encoding="utf-8", newline="") as f:
        raw = f.read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    return raw.split(nl), nl


def write_lines(path, lines, nl):
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(nl.join(lines))


def lm2_files(*roots):
    out = []
    for root in roots:
        for dirpath, _dirs, files in os.walk(root):
            for name in files:
                if name.endswith(".lm2"):
                    out.append(os.path.join(dirpath, name))
    return sorted(out)


def main(argv):
    if len(argv) != 2:
        print("usage: python apply_cell_kinds.py TREE")
        return 2
    tree = os.path.abspath(argv[1])
    kdir = os.path.join(tree, "lmx-dev", "kernel-3", "kernel")
    tdir = os.path.join(tree, "lmx-dev", "kernel-3", "tests")
    builder = os.path.join(kdir, "builder.lm2")
    new_path = os.path.join(kdir, NEW_NAME)
    layout = os.path.join(tree, "tools", "layout_src.sh")
    for p in (builder, layout):
        if not os.path.isfile(p):
            print("missing:", p)
            return 3
    if os.path.exists(new_path):
        print("the new file already exists; stop:", new_path)
        return 3

    lines, nl = read_lines(builder)
    # 1. anchors, asserted before anything is written
    assert lines[MOVE_FROM - 1] == "        ---", ("first line", lines[MOVE_FROM - 1])
    assert lines[MOVE_FROM].startswith("        # WHAT A CELL OF CODE IS"), ("comment line", lines[MOVE_FROM][:60])
    assert lines[MOVE_FROM + 1] == "        cells:", ("cells line", lines[MOVE_FROM + 1])
    assert lines[MOVE_TO - 1] == "                return: Builder\\cells\\call", ("last line", lines[MOVE_TO - 1])
    assert lines[MOVE_TO] == "        ---", ("separator after the block", lines[MOVE_TO])
    block = lines[MOVE_FROM - 1:MOVE_TO]
    assert any(l == "        arena_word_to_int:" for l in block), "arena_word_to_int missing in the block"
    assert any(l == "        list_place_to_int:" for l in block), "list_place_to_int missing in the block"
    for p in lm2_files(kdir, tdir):
        with open(p, encoding="utf-8", newline="") as f:
            if "CellKinds" in f.read():
                print("the name CellKinds is already used in", os.path.relpath(p, tree), "; stop")
                return 3

    # write the new file (its text is renamed with the rest in step 2)
    new_lines = HEADER + block + [""]
    write_lines(new_path, new_lines, nl)
    # remove the block from builder.lm2 (lines MOVE_FROM..MOVE_TO), keeping the separator that follows it
    del lines[MOVE_FROM - 1:MOVE_TO]
    write_lines(builder, lines, nl)
    print("moved %d lines to %s (block %d..%d of builder.lm2)" % (len(block), os.path.relpath(new_path, tree), MOVE_FROM, MOVE_TO))

    # 2. renames in every .lm2 of the kernel and the tests
    changed = []
    total = 0
    for p in lm2_files(kdir, tdir):
        with open(p, encoding="utf-8", newline="") as f:
            text = f.read()
        n = 0
        for old, new in RENAMES:
            c = text.count(old)
            if c:
                text = text.replace(old, new)
                n += c
        if n:
            with open(p, "w", encoding="utf-8", newline="") as f:
                f.write(text)
            changed.append((os.path.relpath(p, tree), n))
            total += n
    for rel, n in changed:
        print("renamed %3d in %s" % (n, rel))
    print("files changed by the renames: %d; replacements: %d" % (len(changed), total))

    # 3. the component list of the layout script
    with open(layout, encoding="utf-8", newline="") as f:
        src = f.read()
    old_line = 'graph) echo "graph builder fold'
    assert src.count(old_line) == 1, "graph component line not found once"
    src = src.replace(old_line, 'graph) echo "graph builder cell_kinds fold', 1)
    with open(layout, "w", encoding="utf-8", newline="") as f:
        f.write(src)
    print("tools/layout_src.sh: cell_kinds added to the graph component")

    # 4. checks
    left = []
    for p in lm2_files(kdir, tdir):
        with open(p, encoding="utf-8", newline="") as f:
            t = f.read()
        for old, _new in RENAMES:
            if old in t:
                left.append((os.path.relpath(p, tree), old))
    print("old names left: %d" % len(left))
    for rel, old in left[:20]:
        print("   ", rel, old)
    ok = not left
    flat = os.path.join(tree, "lmx-dev", "kernel-3")
    out = os.path.join(tree, "layout-check-out")
    r = subprocess.run(["sh", layout, flat, out], capture_output=True, text=True)
    print("layout check exit %d" % r.returncode)
    for line in (r.stdout + r.stderr).splitlines()[-12:]:
        print("   layout:", line[:200])
    ok = ok and r.returncode == 0
    print("RESULT:", "clean" if ok else "NOT clean")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
