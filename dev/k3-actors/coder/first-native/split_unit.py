"""A probe, not a gate: the unit the tool kept (unit.l1: the declarations and the methods as the walk wrote them, one text) split into the
two texts that tests/flat_unit_probe.lm2 reads (LMX_FLAT_DECLS and LMX_FLAT_SOURCE), so that L1Unit is tried on the real unit without
the walk: the declarations are the leading lines of the kinds the writer of the declarations makes (include, struct, fnptr, tls, prototype,
layout) and comments; the methods are all the lines after them.

Usage: python split_unit.py <unit.l1> <folder to write declarations.l1 and methods.l1> [--drop REGEX] [--drop-block NAME]...
    --drop REGEX      every line of the methods that matches REGEX is left out (the lines of a refusal found before)
    --drop-block NAME the block of the group or method named NAME is left out of the methods: from the line `NAME:` alone to the line
                      before the next line that stands at its indent or shallower (the first block of that name; --at N names the line)
"""
from __future__ import annotations

import argparse
from pathlib import Path
import re

KINDS = ("include", "struct", "fnptr", "tls", "prototype", "layout")


def is_declaration(line: str) -> bool:
    if not line.strip() or line.startswith("#") or line[0] in " \t":
        return True
    return line.split(":", 1)[0] in KINDS


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("unit", type=Path)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--drop", action="append", default=[], metavar="REGEX")
    parser.add_argument("--drop-block", action="append", default=[], metavar="NAME")
    parser.add_argument("--at", type=int, default=0, help="the number of the line (in the methods) where the block to leave out begins")
    args = parser.parse_args()
    lines = args.unit.read_text(encoding="utf-8").split("\n")
    first = 0
    while first < len(lines) and is_declaration(lines[first]):
        first += 1
    declarations, methods = lines[:first], lines[first:]
    for pattern in args.drop:
        methods = [line for line in methods if not re.search(pattern, line)]
    for name in args.drop_block:
        head = " " * 0 + name + ":"
        at = args.at - 1 if args.at else next((i for i, line in enumerate(methods) if line.strip() == head), None)
        if at is None or not methods[at].strip().endswith(":"):
            raise SystemExit(f"no block named {name} in the methods")
        indent = len(methods[at]) - len(methods[at].lstrip(" "))
        end = at + 1
        while end < len(methods) and (not methods[end].strip() or len(methods[end]) - len(methods[end].lstrip(" ")) > indent):
            end += 1
        print("left out: %s, methods lines %d to %d (%d lines)" % (methods[at].strip(), at + 1, end, end - at))
        methods = methods[:at] + methods[end:]
    args.folder.mkdir(parents=True, exist_ok=True)
    (args.folder / "declarations.l1").write_text("\n".join(declarations) + "\n", encoding="utf-8", newline="\n")
    (args.folder / "methods.l1").write_text("\n".join(methods).rstrip("\n") + "\n", encoding="utf-8", newline="\n")
    print("declarations: %d lines; methods: %d lines, %d bytes (the unit: %d lines)" % (
        len(declarations), len(methods), len("\n".join(methods).encode("utf-8")), len(lines)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
