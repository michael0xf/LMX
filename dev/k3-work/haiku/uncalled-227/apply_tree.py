"""apply_tree.py TREE [EXTRA] (haiku, 27 Dec 2026; opus: remove the 13 uncalled methods of 227 from a TREE in place, all or nothing).
TREE is a folder that holds lmx-dev/kernel-3. Each method of removed.tsv is found by its header: the one line of its name in its file (an error
when there is not exactly one), its body (the lines more indented than the header), its closing fence and the comment lines above it.
Before anything is written, every method name is searched as a whole word in TREE/lmx-dev/kernel-3 (kernel, tests, programs) and in EXTRA
(optional, search only: tools/lm3). A hit outside the methods being removed refuses the whole run. A group whose children are all removed
goes with its header (reported). Writes only when every check passed; the files are read again after the write.
Usage: python3 -I -B apply_tree.py TREE [EXTRA]"""
import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TREE = sys.argv[1]
EXTRA = sys.argv[2] if len(sys.argv) > 2 else None


def read_lines(path):
    with open(path, encoding="utf-8", newline="") as f:
        return f.read().split("\n")


def indent(s):
    return len(s) - len(s.lstrip(" "))


def is_blank(s):
    return s.strip() == ""


def is_comment(s):
    return s.strip().startswith("#")


def is_fence(s, k):
    return s.strip() == "---" and indent(s) == k


def block_of(lines, h):
    k = indent(lines[h])
    j = h + 1
    while j < len(lines) and not is_blank(lines[j]) and indent(lines[j]) > k:
        j += 1
    end = j
    if j < len(lines) and is_fence(lines[j], k):
        end = j + 1
    start = h
    while start - 1 >= 0 and is_comment(lines[start - 1]) and indent(lines[start - 1]) == k:
        start -= 1
    return start, end


def parent_of(lines, h):
    k = indent(lines[h])
    j = h - 1
    while j >= 0:
        s = lines[j]
        if not is_blank(s) and not is_comment(s) and indent(s) < k:
            return j
        j -= 1
    return None


def children_of(lines, p, end):
    kp = indent(lines[p])
    deeper = [indent(lines[i]) for i in range(p + 1, end)
              if not is_blank(lines[i]) and not is_comment(lines[i]) and lines[i].strip() != "---" and indent(lines[i]) > kp]
    if not deeper:
        return []
    kc = min(deeper)
    return [i for i in range(p + 1, end)
            if not is_blank(lines[i]) and not is_comment(lines[i]) and lines[i].strip() != "---" and indent(lines[i]) == kc]


rows = list(csv.DictReader(open(os.path.join(HERE, "removed.tsv"), encoding="utf-8"), delimiter="\t"))
names = [r["name"] for r in rows]

# 1. find every method and its block, file by file, before anything is changed
files = {}
for r in rows:
    files.setdefault(r["file"], []).append(r)

plan = {}          # path -> (lines, taken set, [(name, start, end, label)], emptied groups)
for rel in sorted(files):
    path = os.path.join(TREE, rel)
    lines = read_lines(path)
    taken = set()
    blocks = []
    headers = {}
    for r in files[rel]:
        name = r["name"]
        found = [i for i, s in enumerate(lines) if s.strip() == name + ":"]
        if len(found) != 1:
            raise SystemExit("REFUSED %s: the header %s: is found %d times" % (rel, name, len(found)))
        h = found[0]
        headers[name] = h
        start, end = block_of(lines, h)
        blocks.append((start, end, name))
        taken.update(range(start, end))
    emptied = []
    parents = []
    for name, h in headers.items():
        p = parent_of(lines, h)
        while p is not None and p not in parents:
            parents.append(p)
            p = parent_of(lines, p)
    for p in parents:
        pstart, pend = block_of(lines, p)
        kids = children_of(lines, p, pend)
        if kids and all(i in taken for i in kids):
            blocks.append((pstart, pend, "group " + lines[p].strip()[:-1]))
            taken.update(range(pstart, pend))
            emptied.append(lines[p].strip()[:-1])
    plan[path] = (lines, taken, blocks, emptied, rel, headers)

# 2. nothing else may name a method being removed (whole word), in TREE/lmx-dev/kernel-3 or in EXTRA
pattern = re.compile(r"(?<![A-Za-z0-9_])(" + "|".join(re.escape(n) for n in names) + r")(?![A-Za-z0-9_])")
removed_index = {}
for path, (lines, taken, blocks, emptied, rel, headers) in plan.items():
    removed_index[os.path.normpath(path)] = taken

refusals = []
roots = [(os.path.join(TREE, "lmx-dev", "kernel-3"), TREE)]
if EXTRA:
    roots.append((EXTRA, EXTRA))
checked = 0
for root, _base in roots:
    for dirpath, _dirs, filenames in os.walk(root):
        for fn in filenames:
            full = os.path.normpath(os.path.join(dirpath, fn))
            try:
                with open(full, encoding="utf-8", errors="ignore", newline="") as f:
                    text = f.read().split("\n")
            except OSError:
                continue
            checked += 1
            taken = removed_index.get(full, set())
            for i, s in enumerate(text):
                if i in taken:
                    continue
                for m in pattern.finditer(s):
                    refusals.append("%s:%d %s" % (full, i + 1, s.strip()[:150]))

# the header lines of the methods are not hits: they are the definitions being removed
definitions = set()
for path, (lines, taken, blocks, emptied, rel, headers) in plan.items():
    for name, h in headers.items():
        definitions.add((os.path.normpath(path), h))
refusals = [r for r in refusals if not any(r.startswith("%s:%d " % (p, h + 1)) for p, h in definitions)]

if refusals:
    print("REFUSED: %d names still used outside the removal (files read: %d)" % (len(refusals), checked))
    for r in refusals[:40]:
        print("  " + r)
    raise SystemExit(1)
print("no reference outside the removal (files read: %d)" % checked)

# 3. all checks passed: write every file, then read them again
total_lines = 0
code_lines = 0
comment_lines = 0
report = []
for path, (lines, taken, blocks, emptied, rel, headers) in plan.items():
    new_lines = [s for i, s in enumerate(lines) if i not in taken]
    total_lines += len(lines) - len(new_lines)
    for start, end, label in blocks:
        block = lines[start:end]
        comments = sum(1 for s in block if is_comment(s))
        code_lines += len(block) - comments
        comment_lines += comments
        report.append("%s [%s] lines %d-%d (%d lines, %d comment lines)" % (rel, label, start + 1, end, len(block), comments))
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write("\n".join(new_lines))

for path, (lines, taken, blocks, emptied, rel, headers) in plan.items():
    after = read_lines(path)
    for name in headers:
        if any(s.strip() == name + ":" for s in after):
            raise SystemExit("ERROR after the write: %s still in %s" % (name, rel))

with open(os.path.join(HERE, "apply_tree.log"), "w", encoding="utf-8", newline="\n") as f:
    f.write("apply_tree.py %s %s\n" % (TREE, EXTRA or ""))
    f.write("\n".join(report) + "\n")
    f.write("methods: %d; lines removed: %d (code %d, comments %d)\n" % (len(names), total_lines, code_lines, comment_lines))
    groups = [g for p in plan.values() for g in p[3]]
    f.write("groups emptied and removed: %s\n" % (", ".join(groups) if groups else "none"))
print("methods removed: %d" % len(names))
print("lines removed: %d (code %d, comments %d)" % (total_lines, code_lines, comment_lines))
print("groups emptied: %s" % (", ".join(g for p in plan.values() for g in p[3]) or "none"))
for n in names:
    print("  " + n)
