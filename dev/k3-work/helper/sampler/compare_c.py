#!/usr/bin/env python3
"""compare_c.py (helper, 23 December 2026): the tool's own C against the C of cases, by function, and the kernel's portion
of the cases' text (lmx.lmx). Measurement only; no conclusion beyond the tables.

usage: compare_c.py TOOL_C CASE_NAME:CASE_C:CASE_TEXT:GROUP [CASE_NAME:CASE_C:CASE_TEXT:GROUP ...]

A function definition is a line that starts with `static` or a type, names an `l_` function with `(`, and does not end in
`;`. Its body runs to the next definition or the next line that starts with `#`. Lines outside the bodies are the rest
of the file (prototypes, typedefs, includes, the parts of the class of each part, main). GROUP is the group the case's
program starts with in lmx.lmx (the entry's first word, e.g. `DataRows` for `DataRows\\run`); the kernel's portion of the text
is the lines before the first line that starts with `GROUP:`.
"""
import collections
import re
import sys

DEF = re.compile(r"^(?:static\s+)?[A-Za-z_][\w\s\*]*?\b(l_[A-Za-z0-9_]+)\s*\(")


def parse(path):
    lines = open(path, encoding="utf-8", errors="replace").read().split("\n")
    starts = [i for i, line in enumerate(lines) if DEF.match(line) and not line.rstrip().endswith(";")]
    start_set = set(starts)
    bodies = collections.defaultdict(list)
    outside = []
    mask = [False] * len(lines)
    for k, i in enumerate(starts):
        name = DEF.match(lines[i]).group(1)
        j = i + 1
        while j < len(lines) and j not in start_set and not lines[j].startswith("#"):
            j += 1
        bodies[name].append("\n".join(lines[i:j]))
        for t in range(i, j):
            mask[t] = True
    for t, line in enumerate(lines):
        if not mask[t]:
            outside.append(line)
    order = []
    seen = set()
    for i in starts:
        name = DEF.match(lines[i]).group(1)
        if name not in seen:
            seen.add(name)
            order.append(name)
    return bodies, outside, order, lines


def first_diff(a, b):
    la, lb = a.split("\n"), b.split("\n")
    for k in range(max(len(la), len(lb))):
        x = la[k] if k < len(la) else "<end>"
        y = lb[k] if k < len(lb) else "<end>"
        if x != y:
            return k, x[:110], y[:110]
    return None


def compare(tool, case_name, case_c, case_text, group):
    tb, to, tord, _ = tool
    cb, co, cord, _ = case_c
    print("=" * 100)
    print("CASE %s: tool functions %d, case functions %d" % (case_name, len(tb), len(cb)))
    common = [n for n in cord if n in tb]
    identical = []
    differing = []
    for n in common:
        if sorted(cb[n]) == sorted(tb[n]):
            identical.append(n)
        else:
            differing.append(n)
    print("1. same-name functions: %d; same bytes: %d; different: %d" % (len(common), len(identical), len(differing)))
    for n in differing[:10]:
        a = sorted(tb[n])[0]
        b = sorted(cb[n])[0]
        d = first_diff(a, b)
        if d is None:
            print("   %s: the same first body, another of its bodies differs" % n[:72])
        else:
            k, x, y = d
            print("   %s: line %d: tool %r / case %r" % (n[:72], k, x, y))
    only_case = [n for n in cord if n not in tb]
    only_tool = [n for n in tord if n not in cb]
    print("2. functions only in the case: %d; only in the tool's C: %d" % (len(only_case), len(only_tool)))
    for n in only_case[:10]:
        print("   case only: %s" % n[:90])
    for n in only_tool[:10]:
        print("   tool only: %s" % n[:90])
    tpos = {n: k for k, n in enumerate(tord)}
    prev = -1
    violation = None
    for n in common:
        if tpos[n] < prev:
            violation = n
            break
        prev = tpos[n]
    print("3. the order of the case's functions is a subsequence of the tool's order: %s%s" % (
        violation is None, "" if violation is None else " (first break at %s)" % violation[:80]))
    cdiff = collections.Counter(co)
    tdiff = collections.Counter(to)
    only_c = cdiff - tdiff
    only_t = tdiff - cdiff
    print("4. lines outside the function definitions: tool %d, case %d; only in the case %d; only in the tool %d" % (
        len(to), len(co), sum(only_c.values()), sum(only_t.values())))
    for line, n in list(only_c.most_common(4)):
        print("   case only (%dx): %r" % (n, line[:100]))
    for line, n in list(only_t.most_common(4)):
        print("   tool only (%dx): %r" % (n, line[:100]))
    return group


def kernel_portion(text_path, group):
    lines = open(text_path, encoding="utf-8", errors="replace").read().split("\n")
    head = group + ":"
    for k, line in enumerate(lines):
        if line.startswith(head):
            return lines[:k], len(lines)
    return lines, len(lines)


def main():
    tool_path = sys.argv[1]
    tool = parse(tool_path)
    print("TOOL %s: %d functions, %d lines outside them" % (tool_path, len(tool[0]), len(tool[1])))
    portions = []
    for spec in sys.argv[2:]:
        name, c_path, text_path, group = spec.split(":", 3)
        case = parse(c_path)
        compare(tool, name, case, text_path, group)
        portions.append((name,) + kernel_portion(text_path, group))
    print("=" * 100)
    print("5. the kernel's portion of lmx.lmx (the lines before the program's group):")
    ref_name, ref_lines, _ = portions[0][0], portions[0][1], portions[0][2]
    for name, part, total in portions:
        same = part == ref_lines
        print("   %s: %d lines of %d; the same lines as %s: %s" % (name, len(part), total, ref_name, same))
        if not same:
            k = 0
            while k < min(len(part), len(ref_lines)) and part[k] == ref_lines[k]:
                k += 1
            print("      first difference at line %d" % k)


if __name__ == "__main__":
    main()
