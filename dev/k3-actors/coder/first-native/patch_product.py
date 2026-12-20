"""A probe, not a gate: THE C OF A PRODUCT made whole by hand where the writers still refuse or miswrite — so that generation 2 can be
started before the last forms are written. Two kinds of patch, what the writers will print when they print these forms:

  the strings of a pointer TYPE: the C is the one the Reader's probe printed for a copy of the unit in which they were replaced by 0
      (l1_standins.py, the rule `literal`); each replaced line of the unit is known from the two texts of the unit side by side (the
      raw one and the copy), in the order of the text; the C follows the same order, so the k-th replaced line is the first line of the C,
      from the place of the one before, that gives the same name the value 0 in the same way (a declaration or an assignment): there the
      literal of the source is put back (the spelling of a string in LMX is the spelling of one in C);
  the element of an indexed pointer to a record at the head of a path: `(steps[0]->structure) = …` → `steps[0].structure = …`;
  the end of a chunk taken in pointer arithmetic: the result of a call that answers a pointer as `void *` gets the TYPE of the callee's
      `return:` before the arithmetic (`(KernelOwned *)l_Arena_chunk_to_ref_KernelOwned_end_…(chunk) - entries`).

Every line changed is printed, to be read by eye.

Usage: python patch_product.py <the output of the probe> <the raw methods.l1> <the methods.l1 of the copy> <the product.c to write>
       python patch_product.py --code-only <the C as the tool wrote it> <the product.c to write>      (the last two patches alone)
"""
from __future__ import annotations

from pathlib import Path
import re
import sys

DECL = re.compile(r"^(\s+)[A-Za-z_][A-Za-z_0-9]*\s+:[^=]*?\s((?:\".*\"|'(?:\\.|[^'])*'))(\s*,?)$")
ASSIGN = re.compile(r"^(\s+)([A-Za-z_][A-Za-z_0-9]*)\s*:=\s*((?:\".*\"|'(?:\\.|[^'])*'))(\s*,?)$")
NAME_OF_DECL = re.compile(r"([A-Za-z_][A-Za-z_0-9]*)\s+:[^=]*?\s(?:\"|')")
STEP = re.compile(r"\((steps\[[^\]]*\])->([A-Za-z_][A-Za-z_0-9]*)\)")
END_OF_CHUNK = re.compile(r"(= )(l_Arena_chunk_to_ref_KernelOwned_end_[0-9a-f]+\(chunk\)) - entries;")


def whole_text(lines: list[str]) -> list[str]:
    """The lines up to the last one that is a closing brace alone (what the printer of the probe wrote past the end is left out)."""
    last = max(number for number, line in enumerate(lines) if line == "}")
    return lines[:last + 1]


def code_patches(lines: list[str]) -> tuple[list[str], int, int]:
    steps = 0
    for at, line in enumerate(lines):
        if "steps[" in line and STEP.search(line):
            lines[at], changed = STEP.subn(r"\1.\2", line)
            steps += changed
    casts = 0
    for at, line in enumerate(lines):
        if "l_Arena_chunk_to_ref_KernelOwned_end_" in line and END_OF_CHUNK.search(line):
            lines[at] = END_OF_CHUNK.sub(r"\1(KernelOwned *)\2 - entries;", line)
            casts += 1
            print("  C %d: %s" % (at + 1, lines[at].strip()[:150]))
    return lines, steps, casts


def main() -> int:
    if len(sys.argv) < 4:
        print(__doc__.split("\n")[0])
        return 2
    put = unmatched = 0
    if sys.argv[1] == "--code-only":
        source, out = Path(sys.argv[2]), Path(sys.argv[3])
        lines = whole_text(source.read_text(encoding="utf-8", errors="replace").split("\n"))
        steps = casts = 0
        lines, steps, casts = code_patches(lines)
    else:
        if len(sys.argv) < 5:
            print(__doc__.split("\n")[0])
            return 2
        source, raw, copy, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4])
        lines = whole_text(source.read_text(encoding="utf-8", errors="replace").split("\n"))
        raw_lines = raw.read_text(encoding="utf-8").split("\n")
        copy_lines = copy.read_text(encoding="utf-8").split("\n")
        if len(raw_lines) != len(copy_lines):
            print("the two texts of the unit differ in their number of lines: %d and %d" % (len(raw_lines), len(copy_lines)))
            return 1
        cursor = 0
        for number, (before, after) in enumerate(zip(raw_lines, copy_lines), 1):
            if before == after:
                continue
            found = DECL.match(before)
            if found:
                literal = found.group(2)
                name = NAME_OF_DECL.search(before).group(1)
                kind = "a declaration"
            else:
                found = ASSIGN.match(before)
                if not found:
                    print("the line %d of the unit changed in the copy and is no declaration or assignment of a literal:\n    %s" % (number, before.strip()[:150]))
                    unmatched += 1
                    continue
                literal = found.group(3)
                name = found.group(2)
                kind = "an assignment"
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
            lines, steps, casts = code_patches(lines)
        else:
            casts = 0
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print("the product: %d lines; %d literals put back, %d not found; %d member steps of an indexed record written; %d casts before a pointer arithmetic; written to %s" % (
        len(lines), put, unmatched, steps, casts, out))
    return 0 if unmatched == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
