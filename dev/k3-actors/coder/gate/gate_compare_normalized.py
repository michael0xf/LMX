"""The gate's comparison of the C of the eight cases, read by what differs (gate_batch.py --compare says only EQUAL or DIFFERS).

The C of a translation holds a table of the comment blocks of the sources of the closure, each row with the file, the line and an offset
into their joined text; any line added to a file of the closure before another moves that other's rows. So the rows are counted apart:
the two sides are compared (1) whole, (2) without the rows of that table, (3) without the rows and without the definitions of the records
named in RECORDS (the layout records a series adds are printed in every translation). What is left after (3) is a difference in the code.

Usage: python gate_compare_normalized.py <run folder before> <run folder after> [<record> ...]
"""
from __future__ import annotations

import difflib
from pathlib import Path
import sys

EIGHT = ["s191t_callback", "s191t_executor_mail", "s191t_mail", "s191t_running", "s191t_thread", "s191t_translation_service_start",
         "s191t_recipe", "s191t_platform_file"]
ROW = '    {0, "'


def definitions(lines: list[str], records: list[str]) -> list[str]:
    """The lines outside the typedefs and the definitions of the records given (a definition ends at the line `};`)."""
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


def differing_lines(a: list[str], b: list[str]) -> list[str]:
    """The lines that differ, as `-` and `+` rows, without numbers: the common head and the common tail are left out first, so that the
    comparison by halves (difflib, which is slow on two long texts) runs on the middle alone."""
    head = 0
    while head < min(len(a), len(b)) and a[head] == b[head]:
        head += 1
    tail = 0
    while tail < min(len(a), len(b)) - head and a[len(a) - 1 - tail] == b[len(b) - 1 - tail]:
        tail += 1
    middle_a = a[head:len(a) - tail] if tail else a[head:]
    middle_b = b[head:len(b) - tail] if tail else b[head:]
    rows = []
    for line in difflib.unified_diff(middle_a, middle_b, lineterm="", n=0):
        if line[:1] in "+-" and line[:3] not in ("+++", "---"):
            rows.append(line)
    if rows and head:
        rows.insert(0, "(after %d equal lines)" % head)
    return rows


def main() -> int:
    if len(sys.argv) < 3:
        print(__doc__.split("\n")[0])
        return 2
    before, after, records = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(), sys.argv[3:]
    left = 0
    for tag in EIGHT:
        found = []
        for side in (before, after):
            files = sorted(side.glob(f"*/{tag}/output.c")) + sorted(side.glob(f"{tag}/output.c"))
            found.append(files[0] if len(files) == 1 else None)
        if found[0] is None or found[1] is None:
            print("%-36s MISSING on a side" % tag)
            left += 1
            continue
        a = found[0].read_text(encoding="utf-8", errors="replace").split("\n")
        b = found[1].read_text(encoding="utf-8", errors="replace").split("\n")
        rows_a, rows_b = [line for line in a if line.startswith(ROW)], [line for line in b if line.startswith(ROW)]
        no_rows = [line for line in a if not line.startswith(ROW)], [line for line in b if not line.startswith(ROW)]
        code = definitions(no_rows[0], records), definitions(no_rows[1], records)
        same_rows = sum(1 for x, y in zip(rows_a, rows_b) if x == y)
        differing = differing_lines(code[0], code[1])
        print("%-36s lines %d / %d; table rows %d / %d (%d equal); without the rows and the definitions of %s: %s"
              % (tag, len(a), len(b), len(rows_a), len(rows_b), same_rows, ",".join(records) or "-", "THE SAME" if not differing else "%d LINES DIFFER" % len(differing)))
        for line in differing[:12]:
            print("      ", line[:200])
        left += bool(differing)
    print("cases whose code differs after the rows and the definitions are left out: %d of %d" % (left, len(EIGHT)))
    return 1 if left else 0


if __name__ == "__main__":
    sys.exit(main())
