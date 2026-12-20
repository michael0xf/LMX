"""A probe, not a gate: THE C OF A PRODUCT made whole by hand where the writers still refuse — so that generation 2 can be started before
the last forms are written. The C is the one the Reader's probe printed for a copy of the unit in which the strings of a pointer TYPE were
replaced by 0 (l1_standins.py, the rule `literal`). Each replaced line of the unit is known from the two texts of the unit side by side
(the raw one and the copy), in the order of the text; the C follows the same order, so the k-th replaced line is the first line of the C,
from the place of the one before, that gives the same name the value 0 in the same way (a declaration or an assignment): there the
literal of the source is put back (the spelling of a string in LMX is the spelling of one in C). And the element of an indexed pointer to
a record at the head of a path is written as the member step it is (`(steps[0]->structure) = …` → `steps[0].structure = …`): what the
writers will print when they write these forms. Every line changed is printed, to be read by eye.

Usage: python patch_product.py <the output of the probe> <the raw methods.l1> <the methods.l1 of the copy> <the product.c to write> [--no-steps]
"""
from __future__ import annotations

from pathlib import Path
import re
import sys

DECL = re.compile(r"^(\s+)[A-Za-z_][A-Za-z_0-9]*\s+:[^=]*?\s((?:\".*\"|'(?:\\.|[^'])*'))(\s*,?)$")
ASSIGN = re.compile(r"^(\s+)([A-Za-z_][A-Za-z_0-9]*)\s*:=\s*((?:\".*\"|'(?:\\.|[^'])*'))(\s*,?)$")
STEP = re.compile(r"\((steps\[[^\]]*\])->([A-Za-z_][A-Za-z_0-9]*)\)")


def main() -> int:
    if len(sys.argv) < 5:
        print(__doc__.split("\n")[0])
        return 2
    source, raw, copy, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4])
    lines = source.read_text(encoding="utf-8", errors="replace").split("\n")
    last = max(number for number, line in enumerate(lines) if line == "}")
    lines = lines[:last + 1]
    raw_lines = raw.read_text(encoding="utf-8").split("\n")
    copy_lines = copy.read_text(encoding="utf-8").split("\n")
    if len(raw_lines) != len(copy_lines):
        print("the two texts of the unit differ in their number of lines: %d and %d" % (len(raw_lines), len(copy_lines)))
        return 1
    cursor = 0
    put = 0
    unmatched = 0
    for number, (before, after) in enumerate(zip(raw_lines, copy_lines), 1):
        if before == after:
            continue
        found = DECL.match(before)
        if found:
            literal = found.group(2)
            name = re.search(r"([A-Za-z_][A-Za-z_0-9]*)\s+:[^=]*?\s(?:\"|')", before).group(1)
            kind = "a declaration"
        else:
            found = ASSIGN.match(before)
            if not found:
                print("the line %d of the unit changed in the copy and is no declaration or assignment of a literal:\n    %s" % (number, before.strip()[:150]))
                unmatched += 1
                continue
            name, literal, kind = found.group(2), found.group(3), "an assignment"
        # the C line: the name given 0, in the same way, from the place of the one before
        shape = re.compile(r"^\s+.*[ *]%s = 0;$" % re.escape(name)) if kind == "a declaration" else re.compile(r"^\s+%s = 0;$" % re.escape(name))
        place = -1
        for at in range(cursor, len(lines)):
            if shape.match(lines[at]):
                place = at
                break
        if place < 0:
            print("NOT FOUND in the C: %s of %s (unit line %d) = %s" % (kind, name, number, literal))
            unmatched += 1
            continue
        lines[place] = lines[place][:lines[place].rindex("0")] + literal + ";"
        cursor = place + 1
        put += 1
        print("  C %d: %s" % (place + 1, lines[place].strip()[:150]))
    steps = 0
    if "--no-steps" not in sys.argv:
        for at, line in enumerate(lines):
            if "steps[" in line and STEP.search(line):
                lines[at], changed = STEP.subn(r"\1.\2", line)
                steps += changed
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print("the product: %d lines; %d literals put back, %d not found; %d member steps of an indexed record written; written to %s" % (
        len(lines), put, unmatched, steps, out))
    return 0 if unmatched == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
