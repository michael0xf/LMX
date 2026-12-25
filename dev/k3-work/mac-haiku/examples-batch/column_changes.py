#!/usr/bin/env python3
# dev/k3-work/mac-haiku/examples-batch/column_changes.py (mac-haiku, 24 December 2026, for examples): one new kernel column against one
# column of examples' table, program by program. Reads the table (PROGRAMS-BY-KERNEL.md of a commit) and a run output
# (build/mac-haiku/examples-<tag>/run.out), and writes: the counts of the new column; the programs that began to translate; the programs
# whose class changed; the programs whose refusal words changed under the same code; and the programs the book patch changed (headers
# only, from git between the patch's parent and the patch).
#
#   python3 -B dev/k3-work/mac-haiku/examples-batch/column_changes.py <table.md> <base column> <run.out> <patch parent> <patch>
#
# Classes: absent (a blank cell, or no line in the run), a refusal code (digits: 11, 15, ...), VALUE, DIFFERS, ENDED, TCC, PREP.
# Translated: VALUE, DIFFERS, ENDED, TCC (the tool made a product or its C). Not translated: a refusal code, PREP, absent.
import re
import subprocess
import sys
from collections import Counter

TRANSLATED = {"VALUE", "DIFFERS", "ENDED", "TCC"}
REPO = "/Users/mtk0xf/nyahska_planet/git/LMX"


def read_table(path, column):
    lines = open(path, encoding="utf-8").read().split("\n")
    header = [c.strip() for c in next(l for l in lines if l.startswith("| program |")).split("|")]
    idx = header.index(column)
    cells = {}
    for line in lines:
        if re.match(r"^\| [A-Za-z0-9_]+ \|", line):
            parts = line.split("|")
            cells[parts[1].strip()] = parts[idx].strip()
    return cells


def base_class(cell):
    """(class, words) of a table cell"""
    if not cell:
        return "absent", ""
    m = re.match(r"^(\d+)\s*(.*)$", cell)
    if m:
        return m.group(1), m.group(2)
    word = cell.split(" ", 1)[0]
    return word, cell[len(word):].strip()


def run_class(tag, detail):
    """(class, words) of a run line: a refusal's class is its code"""
    if tag == "REFUSED":
        m = re.match(r"^(\d+):\s*(.*)$", detail)
        return (m.group(1), m.group(2)) if m else ("REFUSED", detail)
    return tag, detail


def read_run(path):
    out = {}
    for raw in open(path, encoding="utf-8"):
        line = raw.rstrip("\n")
        parts = line.split(" ", 2)
        if len(parts) < 2 or not re.match(r"^[A-Za-z0-9_]+$", parts[0]):
            continue
        name, tag = parts[0], parts[1]
        if tag in ("VALUE", "DIFFERS", "ENDED", "TCC", "PREP", "REFUSED"):
            detail = parts[2] if len(parts) > 2 else ""
            out[name] = run_class(tag, detail)
    return out


def patch_headers_only(parent, patch):
    names = subprocess.run(["git", "-C", REPO, "diff", "--name-only", parent, patch, "--", "dev/k3-work/examples/programs"],
                           capture_output=True, text=True, check=True).stdout.split()
    only = set()
    for path in names:
        body = subprocess.run(["git", "-C", REPO, "diff", "-U0", parent, patch, "--", path], capture_output=True, text=True,
                              check=True).stdout
        changed = [l for l in body.split("\n") if l[:1] in "+-" and not l.startswith(("+++", "---")) and not l[1:].startswith("# ")]
        if not changed:
            only.add(path.rsplit("/", 1)[-1][:-len(".lm2")])
    return only, len(names)


def main(argv):
    table, column, run_path, parent, patch = argv[:5]
    cells = read_table(table, column)
    run = read_run(run_path)
    counts = Counter(cls for cls, _ in run.values())
    began, changed, words, same = [], [], [], 0
    for name in sorted(run):
        b_cls, b_words = base_class(cells.get(name, ""))
        n_cls, n_words = run[name]
        if b_cls in ("absent", "PREP") or b_cls.isdigit():
            if n_cls in TRANSLATED:
                began.append((name, b_cls, n_cls))
                continue
        if b_cls == n_cls:
            same += 1
            if n_cls.isdigit() and b_words != n_words:
                words.append((name, n_cls, b_words, n_words))
        else:
            changed.append((name, b_cls, n_cls))
    only, patched = patch_headers_only(parent, patch)
    print(f"new column: {len(run)} program lines; " + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())))
    print(f"base column {column}: {sum(1 for v in cells.values() if v)} filled of {len(cells)} rows")
    print(f"same class as the base column: {same}")
    print(f"began to translate: {len(began)}")
    for name, b, n in began:
        print(f"  + {name}: {b} -> {n}")
    print(f"class changed: {len(changed)}")
    for name, b, n in changed:
        print(f"  ~ {name}: {b} -> {n}")
    print(f"same refusal code, other words: {len(words)}")
    for name, code, bw, nw in words:
        print(f"  w {name} ({code}): base {bw[:70]!r} | new {nw[:70]!r}")
    print(f"changed by the book patch {patch[:9]} (header lines only): {len(only)} of {patched} programs in the patch")
    print("  " + ", ".join(sorted(only)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
