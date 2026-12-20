"""WHERE two C texts of one case differ: the functions whose lines differ, said by the head of the function (the path of the L1
method) with the number of its lines that the first text alone has (`-`) and the second text alone has (`+`), and the lines outside
any function by their shape. The rows of the table of the sources' comments and positions are left out of both (they move with any
line added to a file of the closure); the records named are left out as in gate_pairs.py.

Usage: python gate_pair_where.py <output.c before> <output.c after> [<record> ...]
One walk, as gate_pairs.py: linear in the length of the texts.
"""
from __future__ import annotations

import re
import sys

ROW = '    {0, "'
HEAD = re.compile(r"^[A-Za-z_].*\)$")


def definitions(lines: list[str], records: list[str]) -> list[str]:
    kept, skip = [], False
    for line in lines:
        if any(line.startswith(f"typedef struct {name} {name};") for name in records):
            continue
        if any(line == f"struct {name} {{" for name in records):
            skip = True
        if skip:
            if line == "};":
                skip = False
            continue
        kept.append(line)
    return kept


def heads_of(lines: list[str]) -> list[int]:
    heads, current = [], 0
    for line in lines:
        if HEAD.match(line):
            current = current + 1
        heads.append(current)
    return heads


def main() -> int:
    if len(sys.argv) < 3:
        print(__doc__.split("\n")[0])
        return 2
    records = sys.argv[3:]
    a = definitions([line.rstrip("\n") for line in open(sys.argv[1], encoding="utf-8", errors="replace") if not line.startswith(ROW)], records)
    b = definitions([line.rstrip("\n") for line in open(sys.argv[2], encoding="utf-8", errors="replace") if not line.startswith(ROW)], records)
    where: dict[str, list[int]] = {}
    for index, line in enumerate(b):
        where.setdefault(line, []).append(index)
    head_a, head_b = heads_of(a), heads_of(b)
    first_a = {}
    for index, number in enumerate(head_a):
        first_a.setdefault(number, a[index])
    first_b = {}
    for index, number in enumerate(head_b):
        first_b.setdefault(number, b[index])
    lost: dict[str, int] = {}
    gained: dict[str, int] = {}
    shapes_lost: dict[str, int] = {}
    shapes_gained: dict[str, int] = {}
    i = j = 0
    while i < len(a) or j < len(b):
        if i < len(a) and j < len(b) and a[i] == b[j]:
            i += 1
            j += 1
            continue
        found = -1
        if i < len(a):
            positions = where.get(a[i])
            if positions:
                low, high = 0, len(positions)
                while low < high:
                    middle = (low + high) // 2
                    if positions[middle] < j:
                        low = middle + 1
                    else:
                        high = middle
                if low < len(positions):
                    found = positions[low]
        if i >= len(a) or found > j:
            for line in b[j:found]:
                name = first_b[head_b[j]] if False else None
            for at in range(j, found):
                number = head_b[at]
                name = first_b[number] if number else "(no function: the head of the file)"
                gained[name] = gained.get(name, 0) + 1
                shape = re.sub(r"[A-Za-z_][A-Za-z_0-9]*", "x", b[at].strip())
                shape = re.sub(r"[0-9]+", "0", shape)
                shapes_gained[shape] = shapes_gained.get(shape, 0) + 1
            j = found
            continue
        number = head_a[i]
        name = first_a[number] if number else "(no function: the head of the file)"
        lost[name] = lost.get(name, 0) + 1
        shape = re.sub(r"[A-Za-z_][A-Za-z_0-9]*", "x", a[i].strip())
        shape = re.sub(r"[0-9]+", "0", shape)
        shapes_lost[shape] = shapes_lost.get(shape, 0) + 1
        i += 1
    print("lines %d / %d; lines only in the first: %d; only in the second: %d" % (len(a), len(b), sum(lost.values()), sum(gained.values())))
    names = sorted(set(lost) | set(gained), key=lambda name: -(lost.get(name, 0) + gained.get(name, 0)))
    print("--- the functions whose lines differ (first text alone / second text alone), the first forty:")
    for name in names[:40]:
        print("  %5d / %5d  %s" % (lost.get(name, 0), gained.get(name, 0), name[:150].replace("(static", "(") if False else name[:150]))
    print("--- the shapes of the lines only in the first text, the first fifteen:")
    for shape, count in sorted(shapes_lost.items(), key=lambda item: -item[1])[:15]:
        print("  %5d  %s" % (count, shape[:140]))
    print("--- the shapes of the lines only in the second text, the first fifteen:")
    for shape, count in sorted(shapes_gained.items(), key=lambda item: -item[1])[:15]:
        print("  %5d  %s" % (count, shape[:140]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
