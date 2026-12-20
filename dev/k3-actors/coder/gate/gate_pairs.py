"""The pairs of a BEFORE and an AFTER batch (the cases read from the AFTER's batch.json): for each case the C of the two sides
compared whole, then with what a series that adds records or comments to the kernel moves counted apart — the rows of the table of the
sources' comments and positions, the typedefs and definitions of the records named — so that what is left is a difference in code.
The cases whose code is left different are said with the number of their differing lines and their first one.

Usage: python gate_pairs.py <run folder before> <run folder after> [<record> ...]
"""
from __future__ import annotations


import hashlib
import json
from pathlib import Path
import sys

ROW = '    {0, "'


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


def differing(a: list[str], b: list[str]) -> list[str]:
    """The lines that differ, as `-` and `+` rows, without numbers — in one walk (difflib is quadratic on two long texts that
    differ in a thousand places). At a mismatch the line of the first text is looked for in the second from there on: where it
    stands again, the second gained the lines before it (`+`); where it does not, the first lost it (`-`). A changed line is
    the one and then the other. LIMIT rows at most, so that a text rewritten whole is said and not listed."""
    where: dict[str, list[int]] = {}
    for index, line in enumerate(b):
        where.setdefault(line, []).append(index)
    LIMIT = 400
    rows: list[str] = []
    i = j = 0
    while (i < len(a) or j < len(b)) and len(rows) < LIMIT:
        if i < len(a) and j < len(b) and a[i] == b[j]:
            i += 1
            j += 1
            continue
        # the places of a[i] in b at or after j: binary search in the list of positions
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
        if i >= len(a) or (found > j and (found - j) <= 4000):
            # b gained the lines up to where a[i] stands again
            rows.extend("+" + line for line in b[j:found] if not line.startswith(ROW))
            j = found
            continue
        rows.append("-" + a[i])
        i += 1
        if found == j:
            # the same line stands in b at once: nothing gained; go on
            continue
    if i < len(a) or j < len(b):
        rows.append("… (%d rows more or a text rewritten whole)" % LIMIT)
    return rows


def main() -> int:
    if len(sys.argv) < 3:
        print(__doc__.split("\n")[0])
        return 2
    before, after, records = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), sys.argv[3:]
    names = [row["case"] for row in json.loads((after / "batch.json").read_text(encoding="utf-8"))]
    left = 0
    for tag in names:
        found = []
        for side in (before, after):
            files = sorted(side.glob(f"*/{tag}/output.c")) + sorted(side.glob(f"{tag}/output.c"))
            found.append(files[0] if len(files) == 1 else None)
        if found[0] is None or found[1] is None:
            print("%-28s MISSING on a side" % tag)
            left += 1
            continue
        a = found[0].read_text(encoding="utf-8", errors="replace").split("\n")
        b = found[1].read_text(encoding="utf-8", errors="replace").split("\n")
        whole = a == b
        no_rows = [[line for line in side if not line.startswith(ROW)] for side in (a, b)]
        code = definitions(no_rows[0], records), definitions(no_rows[1], records)
        diff = differing(*code)
        left += bool(diff)
        print("%-28s whole %s; lines %d / %d; without the tables and the definitions: %s" % (
            tag, "EQUAL  " if whole else "DIFFERS", len(a), len(b),
            "THE SAME" if not diff else "%d LINES DIFFER: %s" % (len(diff), diff[0][:150])))
    print("cases whose code differs after the rows and the definitions are left out: %d of %d" % (left, len(names)))
    return 1 if left else 0


if __name__ == "__main__":
    sys.exit(main())
