#!/usr/bin/env python3
"""reach.py (helper, 23 December 2026): the functions of a product's C (lmx.c) and the ones a root can reach.

usage: reach.py LMX_C [ROOT ...]

A definition is a line that starts with `static` or a type and names an `l_` function with `(` and does not end in `;`
(a prototype ends in `;`). The body of a definition is the text from its line to the line before the next definition
(the generated C lists its functions one after another; brace counting is not used, because braces inside string and
character literals would mislead it). A call is an `l_...(` inside a body. ROOT is an exact function name, or `main`
(the body of `int main(`). Prints the counts: the definitions, the program's own (DataRows), and for each root the
number of definitions it reaches, transitively.
"""
import re
import sys
from collections import deque

DEF = re.compile(r"^(?:static\s+)?[A-Za-z_][\w\s\*]*?\b(l_[A-Za-z0-9_]+)\s*\(")
CALL = re.compile(r"\b(l_[A-Za-z0-9_]+)\s*\(")
MAIN = re.compile(r"^int main\(")


def parse(path):
    lines = open(path, encoding="utf-8", errors="replace").read().split("\n")
    starts = []
    for i, line in enumerate(lines):
        m = DEF.match(line)
        if m and not line.rstrip().endswith(";"):
            starts.append((i, m.group(1)))
    bodies = {}
    for k, (i, name) in enumerate(starts):
        j = starts[k + 1][0] if k + 1 < len(starts) else len(lines)
        bodies.setdefault(name, "\n".join(lines[i:j]))
    main_at = [i for i, line in enumerate(lines) if MAIN.match(line)]
    main_body = ""
    if main_at:
        i = main_at[-1]
        nxt = [s for s, _ in starts if s > i]
        j = nxt[0] if nxt else len(lines)
        main_body = "\n".join(lines[i:j])
    return bodies, main_body


def reach_from(bodies, roots):
    seen = set()
    queue = deque(roots)
    while queue:
        f = queue.popleft()
        if f in seen or f not in bodies:
            continue
        seen.add(f)
        for c in set(CALL.findall(bodies[f])):
            if c in bodies and c not in seen:
                queue.append(c)
    return seen


def main():
    path = sys.argv[1]
    roots = sys.argv[2:]
    bodies, main_body = parse(path)
    own = [f for f in bodies if "DataRows" in f]
    print("definitions in the product C: %d; the program's own: %d" % (len(bodies), len(own)))
    main_calls = set(CALL.findall(main_body)) if main_body else set()
    print("main calls %d kernel functions directly" % len(main_calls))
    for r in roots:
        if r == "main":
            seeds = list(main_calls)
            label = "main"
        else:
            seeds = [f for f in bodies if f.startswith(r)]
            label = r
        if not seeds:
            print("root %s: none" % label)
            continue
        reached = reach_from(bodies, seeds)
        print("root %s reaches %d definitions (%d besides the program's own)" % (
            label, len(reached), len([x for x in reached if "DataRows" not in x])))
    print("definitions a root can reach, by group (from main):")
    reached = reach_from(bodies, list(main_calls)) if main_calls else set()
    groups = {}
    for f in reached:
        g = f[2:].split("_", 1)[0]
        groups[g] = groups.get(g, 0) + 1
    for g, c in sorted(groups.items(), key=lambda kv: -kv[1])[:12]:
        print("   %4d  %s" % (c, g))


if __name__ == "__main__":
    main()
