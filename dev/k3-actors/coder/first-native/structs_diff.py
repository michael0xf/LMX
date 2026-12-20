"""A probe, not a gate: the definitions of the records (the `struct NAME { … };` forms) of two C texts side by side — the C the Python
bootstrap printed for the same kernel and the C that the kernel's own translator printed — name by name: the fields each declares (by
their C type and name), those one text has and the other lacks, and the fields whose TYPE differs. A record whose form differs between the
two is a place where the code of one text writes a record of another size: generation 2 (built from the translator's C) died at its start
in malloc («corrupted top size») where generation 1 (built from the bootstrap's C) runs.

Usage: python structs_diff.py <the C of the bootstrap> <the C of the translator> [<name> ...]
"""
from __future__ import annotations

import re
import sys

HEAD = re.compile(r"^struct ([A-Za-z_][A-Za-z_0-9]*) \{$")
FIELD = re.compile(r"^\s+(.+?)(?:\[[^\]]*\])?;\s*$")


def structs(path: str) -> dict[str, list[str]]:
    found: dict[str, list[str]] = {}
    name = None
    for line in open(path, encoding="utf-8", errors="replace"):
        line = line.rstrip("\n")
        head = HEAD.match(line)
        if head:
            name = head.group(1)
            found.setdefault(name, [])
            continue
        if name is not None:
            if line == "};":
                name = None
            elif line.strip():
                found[name].append(line.strip())
    return found


def main() -> int:
    if len(sys.argv) < 3:
        print(__doc__.split("\n")[0])
        return 2
    first, second = structs(sys.argv[1]), structs(sys.argv[2])
    wanted = sys.argv[3:]
    print("records: %d in the first, %d in the second" % (len(first), len(second)))
    only_first = sorted(set(first) - set(second))
    only_second = sorted(set(second) - set(first))
    print("only in the first: %s" % (", ".join(only_first) or "none"))
    print("only in the second: %s" % (", ".join(only_second) or "none"))
    differing = 0
    for name in sorted(set(first) & set(second)):
        if wanted and name not in wanted:
            continue
        a, b = [x.replace(" ", "") for x in first[name]], [x.replace(" ", "") for x in second[name]]
        if a == b:
            continue
        if not wanted:
            continue
        differing += 1
        print("=== %s: %d fields / %d fields" % (name, len(a), len(b)))
        for at in range(max(len(a), len(b))):
            x = a[at] if at < len(a) else "(none)"
            y = b[at] if at < len(b) else "(none)"
            if x != y:
                print("    first:   %s\n    second:  %s" % (x[:150], y[:150]))
    same = sum(1 for name in set(first) & set(second) if first[name] == second[name])
    print("records with the same fields in both: %d; with different fields: %d" % (same, sum(1 for name in set(first) & set(second) if first[name] != second[name])))
    if not wanted:
        print("the ones that differ: %s" % ", ".join(name for name in sorted(set(first) & set(second)) if first[name] != second[name]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
