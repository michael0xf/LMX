"""apply.py REPO OUT [COMMIT] (haiku, 27 Dec 2026; Opus: take out of the 227 kernel the methods that nobody calls, one file at a time).
Reads the kernel files of COMMIT (default 7098bae00) with git show, takes out the methods of removed.tsv (decide.py's REMOVE rows, nothing else),
and writes each changed file into OUT/<the file's path>. For each method: the header (checked to be the only line with that name and at the line
the finder's list gives), its body (the lines more indented than the header, up to a blank or a less indented line), its closing fence (--- at the
header's indentation, when the body is closed by one), and the comment lines directly above the header at its indentation (its documentation).
A group whose children are all taken out goes with its header, its body and its fence (checked nearest parent first). Each file is checked after
its change before the next file. Writes removed-blocks.txt (every removed block, for the proof) and apply.log beside this script. Read-only on REPO.
Usage (Windows venv Python): python -I -B apply.py C:/Nyasha_Planet/LMX OUT_DIR [7098bae00]"""
import csv
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = sys.argv[1]
OUT = sys.argv[2]
COMMIT = sys.argv[3] if len(sys.argv) > 3 else "7098bae00"
REMOVED = os.path.join(HERE, "removed.tsv")


def git_show(path):
    result = subprocess.run(["git", "-C", REPO, "show", "%s:%s" % (COMMIT, path)], capture_output=True, check=True)
    return result.stdout.decode("utf-8")


def indent(s):
    return len(s) - len(s.lstrip(" "))


def is_blank(s):
    return s.strip() == ""


def is_comment(s):
    return s.strip().startswith("#")


def is_fence(s, k):
    return s.strip() == "---" and indent(s) == k


def block_of(lines, h):
    """(start, end): the comments above the header at h, the header, its body, and its fence when the body is closed by one"""
    k = indent(lines[h])
    j = h + 1
    while j < len(lines) and not is_blank(lines[j]) and indent(lines[j]) > k:
        j += 1
    end = j
    if j < len(lines) and is_fence(lines[j], k):
        end = j + 1
    if end < len(lines) and not is_blank(lines[end]) and indent(lines[end]) > k:
        raise SystemExit("structure: the body of line %d does not end where it should" % (h + 1))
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
    """the child lines of the group at p, up to end: the lines at the children's indentation (headers and declarations)"""
    kp = indent(lines[p])
    deeper = [indent(lines[i]) for i in range(p + 1, end)
              if not is_blank(lines[i]) and not is_comment(lines[i]) and lines[i].strip() != "---" and indent(lines[i]) > kp]
    if not deeper:
        return []
    kc = min(deeper)
    return [i for i in range(p + 1, end)
            if not is_blank(lines[i]) and not is_comment(lines[i]) and lines[i].strip() != "---" and indent(lines[i]) == kc]


rows = []
with open(REMOVED, encoding="utf-8") as f:
    for row in csv.DictReader(f, delimiter="\t"):
        rows.append(row)
by_file = {}
for row in rows:
    by_file.setdefault(row["file"], []).append(row)

log = []
removed_text = []
total_methods = 0
total_code = 0
total_comments = 0
emptied_groups = []
os.makedirs(OUT, exist_ok=True)
for path in sorted(by_file):
    text = git_show(path)
    lines = text.split("\n")
    targets = []
    for row in by_file[path]:
        name = row["name"]
        want = int(row["header_line"])
        found = [i for i, s in enumerate(lines) if s.strip() == name + ":"]
        if len(found) != 1:
            raise SystemExit("%s: the header %s: is found %d times" % (path, name, len(found)))
        if found[0] + 1 != want:
            raise SystemExit("%s: %s is at line %d, the list says %d" % (path, name, found[0] + 1, want))
        targets.append((found[0], name))
    ranges = []
    taken = set()
    for h, name in targets:
        start, end = block_of(lines, h)
        ranges.append((start, end, "method", name))
        taken.update(range(start, end))
    # a group whose children are all taken out goes too; nearest parent first, so that a group emptied is checked for its own parent next
    parents = []
    for h, _ in targets:
        p = parent_of(lines, h)
        while p is not None and p not in parents:
            parents.append(p)
            p = parent_of(lines, p)
    for p in parents:
        pstart, pend = block_of(lines, p)
        kids = children_of(lines, p, pend)
        if kids and all(i in taken for i in kids):
            ranges.append((pstart, pend, "group", lines[p].strip()[:-1]))
            taken.update(range(pstart, pend))
            emptied_groups.append((path, lines[p].strip()[:-1]))
    for start, end, kind, label in ranges:
        if kind == "method":
            total_methods += 1
        block = lines[start:end]
        comments = sum(1 for s in block if is_comment(s))
        total_comments += comments
        total_code += len(block) - comments
        removed_text.append("== %s [%s %s] lines %d-%d (%d lines, %d comment lines)\n%s" % (
            path, kind, label, start + 1, end, len(block), comments, "\n".join(block)))
    new_lines = [s for i, s in enumerate(lines) if i not in taken]
    # the check of this file before the next: every header of the list is taken out and gone; the count of lines taken out is the count of the blocks
    for h, name in targets:
        if h not in taken:
            raise SystemExit("%s: the header of %s is not taken" % (path, name))
    still = [name for _, name in targets if any(s.strip() == name + ":" for s in new_lines)]
    if still:
        raise SystemExit("%s: a header of the list is still there: %s" % (path, still))
    for p2, label in emptied_groups:
        if p2 == path and any(s.strip() == label + ":" for s in new_lines):
            raise SystemExit("%s: the group %s is still there" % (path, label))
    if len(lines) - len(new_lines) != len(taken):
        raise SystemExit("%s: the count of taken lines does not match" % path)
    out_path = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(new_lines))
    log.append("%s: %d lines before, %d after; taken out: %d (methods %s%s)" % (
        path, len(lines), len(new_lines), len(lines) - len(new_lines),
        ", ".join(name for _, name in targets),
        ("; group emptied: " + ", ".join(label for p2, label in emptied_groups if p2 == path)) if any(p2 == path for p2, _ in emptied_groups) else ""))
    print(log[-1])

with open(os.path.join(HERE, "apply.log"), "w", encoding="utf-8", newline="\n") as f:
    f.write("apply.py %s %s %s\n" % (REPO, OUT, COMMIT))
    for line in log:
        f.write(line + "\n")
    f.write("methods taken out: %d\n" % total_methods)
    f.write("code lines taken out: %d; comment lines taken out: %d\n" % (total_code, total_comments))
    f.write("groups left empty and taken out: %d\n" % len(emptied_groups))
with open(os.path.join(HERE, "removed-blocks.txt"), "w", encoding="utf-8", newline="\n") as f:
    f.write("\n\n".join(removed_text) + "\n")
print("methods taken out: %d; code lines: %d; comment lines: %d; groups emptied: %d" % (total_methods, total_code, total_comments, len(emptied_groups)))
