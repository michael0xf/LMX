#!/usr/bin/env python3
"""indent_census2.py ROOT (haiku, 28 December 2026; fable_pc's corrections of the census).
A line `#` glued to its next sign (`#Name:`, `#(`) is a disabled Structure: it opens levels like any structure line (grammar 2.7).
A comment is `#` followed by a space, a tab or the end of the line: it is left out, as is a raw block of `*`, `#`, `=` or `-` fences (3..80 pure at column zero).
A line at column zero made only of Mix marks `{...}` changes no level (grammar 2.8.1).
A dedent is a line whose indent is smaller than the previous structure line and equal to no open level. Each one is marked inside an open
round or square bracket (the depth at the start of the line) or outside, and negative tests (tests/parser, refused/invalid/bad names) apart.
Output: counts and the file:line lists (outside and inside, positive files only)."""
import os, re, sys
ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
EXCLUDE = {"build", "build2", ".venv", "node_modules", ".git", "old", "third_party", "__pycache__"}
FENCE = re.compile(r"^(\*{3,80}|#{3,80}|={3,80}|-{3,80})[ \t]*$")
GLUED = re.compile(r"^[ \t]*#[^ \t\r\n]")
MARK_ONLY = re.compile(r"^\{.*\}[ \t]*$")
STRING = re.compile(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|`(?:``|[^`])*`')
def bracket_delta(line):
    code = STRING.sub("", line)
    m = re.search(r"(^|[ \t])#([ \t]|$)", code)
    if m:
        code = code[:m.start()]
    return code.count("(") + code.count("[") - code.count(")") - code.count("]")
def is_negative(where):
    base = os.path.basename(where)
    return ("/tests/parser/" in "/" + where) or re.search(r"refused|invalid|bad|negative", base) is not None
MIXED = []
def scan(lines, where, out):
    stack, fence, depth = [0], None, 0
    in_quote = False
    for n, raw in enumerate(lines, 1):
        line = raw.rstrip("\r\n")
        if in_quote:
            if line.count('"""') % 2 == 1:
                in_quote = False
            continue
        if fence is None and line.count('"""') % 2 == 1:
            in_quote = True
        if fence is not None:
            m = FENCE.match(line)
            if m and m.group(1)[0] == fence[0] and len(m.group(1)) == fence[1]:
                fence = None
            continue
        m = FENCE.match(line)
        if m:
            fence = (m.group(1)[0], len(m.group(1)))
            continue
        if not line.strip():
            continue
        stripped = line.lstrip(" \t")
        if stripped.startswith("#") and not GLUED.match(line):
            continue
        ind = line[:len(line) - len(stripped)]
        if ind == "" and MARK_ONLY.match(line):
            continue
        width = len(ind.replace("\t", "  "))
        if "\t" in ind and " " in ind:
            MIXED.append(where)
        inside = depth > 0
        if width > stack[-1]:
            stack.append(width)
        elif width < stack[-1]:
            while len(stack) > 1 and stack[-1] > width:
                stack.pop()
            if stack[-1] != width:
                out.append((where, n, inside))
                stack[-1] = width
        depth = max(0, depth + bracket_delta(line))
def main():
    out, blocks, mixed = [], [], []
    files = 0
    for dp, dn, fn in os.walk(ROOT):
        dn[:] = [d for d in dn if d not in EXCLUDE]
        for name in fn:
            if not name.endswith((".lm2", ".lmx", ".lm3")):
                continue
            path = os.path.join(dp, name)
            rel = os.path.relpath(path, ROOT).replace("\\", "/")
            files += 1
            try:
                lines = open(path, encoding="utf-8", errors="replace").read().splitlines(True)
            except OSError:
                continue
            scan(lines, rel, out)
    for name in ("html", "docs"):
        for dp, dn, fn in os.walk(os.path.join(ROOT, name)):
            for f in fn:
                if not f.endswith(".md"):
                    continue
                path = os.path.join(dp, f)
                rel = os.path.relpath(path, ROOT).replace("\\", "/")
                inside, block, start = False, [], 0
                for n, line in enumerate(open(path, encoding="utf-8", errors="replace").read().splitlines(True), 1):
                    if not inside and line.strip() == "```lmx":
                        inside, block, start = True, [], n
                    elif inside and line.strip() == "```":
                        inside = False
                        blocks.append(1)
                        scan(block, "%s@%d" % (rel, start), out)
                    elif inside:
                        block.append(line)
    pos = [(w, n, i) for (w, n, i) in out if not is_negative(w)]
    neg = [(w, n, i) for (w, n, i) in out if is_negative(w)]
    outside = [(w, n) for (w, n, i) in pos if not i]
    inside = [(w, n) for (w, n, i) in pos if i]
    mixed_files = sorted(set(MIXED))
    def group(w):
        if w.startswith("dev/k3-work/helper/run/") or "/proof/" in w or "/merged" in w or "/run/" in w:
            return "run copy"
        return w.split("/")[0] + "/" + (w.split("/")[1] if w.count("/") >= 2 else "")
    rows = [(w, n, i, is_negative(w)) for (w, n, i) in out]
    copies = sum(1 for r in rows if group(r[0]) == "run copy" and not r[3])
    print("run copies (not sources), dedent lines in them: %d" % copies)
    print("files with a structure line mixing tabs and spaces: %d %s" % (len(set(MIXED)), sorted(set(MIXED))[:6]))
    print("files: %d; lmx blocks in html/ and docs/: %d" % (files, len(blocks)))
    for label, cond in (("outside brackets", lambda r: not r[2] and not r[3] and group(r[0]) != "run copy"),
                        ("inside brackets", lambda r: r[2] and not r[3] and group(r[0]) != "run copy"),
                        ("negative tests", lambda r: r[3])):
        sel = [r for r in rows if cond(r)]
        print("%s: %d" % (label, len(sel)))
        print("   " + ", ".join("%s:%d" % (r[0], r[1]) for r in sel[:60]))
    print("positive: dedent outside brackets %d, inside brackets %d; negative tests %d" % (len(outside), len(inside), len(neg)))
    print("outside brackets:", ", ".join("%s:%d" % x for x in outside))
    print("inside brackets:", ", ".join("%s:%d" % x for x in inside))
    print("negative tests:", ", ".join("%s:%d" % (w, n) for (w, n, i) in neg))
main()
