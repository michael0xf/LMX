#!/usr/bin/env python3
"""compare_details.py (helper, 23 December 2026): three details of the comparison by function, for one case against the
tool's own C: (1) the functions that differ, with the first differing line of both sides in full; (2) the platform `#if`
blocks of the tool's C, and whether the case's C has them and the functions inside; (3) where the order of the case's
functions parts from the tool's order, and whether the case's order is the order of a depth-first walk of its calls from main.

usage: compare_details.py TOOL_C CASE_C
"""
import re
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
from compare_c import parse, DEF, first_diff  # noqa: E402

CALL = re.compile(r"\b(l_[A-Za-z0-9_]+)\s*\(")


def if_blocks(lines):
    blocks = []
    stack = None
    for i, line in enumerate(lines):
        s = line.strip()
        if s.startswith("#if"):
            stack = {"start": i, "else": None, "end": None}
        elif s == "#else" and stack is not None and stack["end"] is None:
            stack["else"] = i
        elif s == "#endif" and stack is not None:
            stack["end"] = i
            blocks.append(stack)
            stack = None
    return blocks


def names_in(lines, a, b):
    out = []
    for i in range(a, b):
        m = DEF.match(lines[i])
        if m and not lines[i].rstrip().endswith(";"):
            out.append(m.group(1))
    return out


def main():
    tool_path, case_path = sys.argv[1], sys.argv[2]
    tool = parse(tool_path)
    case = parse(case_path)
    tb, tout, tord, tlines = tool
    cb, cout, cord, clines = case

    print("1. the functions that differ (same name, other bytes):")
    diff_names = []
    for n in cord:
        if n in tb and sorted(cb[n]) != sorted(tb[n]):
            diff_names.append(n)
    for n in diff_names:
        a = sorted(tb[n])[0]
        b = sorted(cb[n])[0]
        d = first_diff(a, b)
        if d is None:
            print("   %s: the first bodies are equal; another body differs" % n)
            continue
        k, x, y = d
        print("   %s" % n)
        print("      line %d of the body, tool: %s" % (k, x))
        print("      line %d of the body, case: %s" % (k, y))
    print("   total differing: %d" % len(diff_names))

    print("2. platform #if blocks in the tool's C:")
    blocks = if_blocks(tlines)
    case_names = set(cord)
    for blk in blocks:
        s, e, end = blk["start"], blk["else"], blk["end"]
        if_names = names_in(tlines, s + 1, e if e else end)
        else_names = names_in(tlines, e + 1, end) if e else []
        in_case_if = [n for n in if_names if n in case_names]
        in_case_else = [n for n in else_names if n in case_names]
        same_else = sum(1 for n in else_names if n in cb and sorted(cb[n]) == sorted(tb[n]))
        print("   lines %d-%d: %s | #if names %d (in the case %d) | #else names %d (in the case %d, equal to the tool's #else body %d)" % (
            s + 1, end + 1, lines_head(tlines[s]), len(if_names), len(in_case_if), len(else_names), len(in_case_else), same_else))
    print("   the case's C has %d #if lines" % sum(1 for l in clines if l.strip().startswith("#if")))
    print("   the tool's C has %d #if lines" % sum(1 for l in tlines if l.strip().startswith("#if")))
    print("   the names of the #if branches not in the case (first 6): %s" % [n for blk in blocks for n in names_in(
        tlines, blk["start"] + 1, blk["else"] or blk["end"]) if n not in case_names][:6])

    print("3. the order: where the case's order parts from the tool's order (first three places):")
    tpos = {n: k for k, n in enumerate(tord)}
    common = [n for n in cord if n in tpos]
    breaks = []
    prev = None
    for idx, n in enumerate(common):
        if prev is not None and tpos[n] < tpos[prev]:
            breaks.append((idx, prev, n, tpos[prev], tpos[n]))
        prev = n
    for idx, p, n, tp, tn in breaks[:3]:
        print("   case position %d: %s (tool position %d) comes after %s, which the tool places at %d; the tool puts %s first" % (
            idx, n[:60], tn, p[:60], tp, n[:40]))
    print("   the number of places where the case's order goes back against the tool's: %d" % len(breaks))
    # depth-first walk of the calls from main in the case's C (the first call of each function from main, in order)
    walk = []
    seen = set()
    bodies = {n: cb[n][0] for n in cb}

    def visit(f, depth=0):
        if f in seen or f not in bodies or depth > 400:
            return
        seen.add(f)
        walk.append(f)
        for c in CALL.findall(bodies[f]):
            if c in bodies and c not in seen:
                visit(c, depth + 1)

    main_body = "\n".join(clines)
    mm = re.search(r"^int main\(int argc, char \*\* argv\)\s*$", main_body, re.M)
    roots = CALL.findall(main_body[mm.start():]) if mm else []
    for r in roots:
        visit(r)
    print("   depth-first from main reaches %d functions; the case's definition order is the same walk: " % len(walk), end="")
    same_prefix = 0
    for a, b in zip(walk, [n for n in cord if n in seen]):
        if a == b:
            same_prefix += 1
        else:
            break
    print("%d of %d match in order from the start" % (same_prefix, min(len(walk), len(seen))))
    print("   the case's definition order against the walk, first 3 differences: ")
    shown = 0
    cdef = [n for n in cord if n in seen]
    for k, (a, b) in enumerate(zip(walk, cdef)):
        if a != b:
            print("      %d: walk %s / definition %s" % (k, a[:60], b[:60]))
            shown += 1
            if shown == 3:
                break


def lines_head(line):
    return line.strip()[:60]


if __name__ == "__main__":
    main()
