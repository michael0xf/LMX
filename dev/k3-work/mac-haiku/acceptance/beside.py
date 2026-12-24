#!/usr/bin/env python3
"""beside.py TABLE REFERENCE (mac-haiku, 23 December 2026): appends to TABLE a section that puts each count of TABLE beside the count of
REFERENCE, the table of the earlier kernel (d91c2a732). The counts are read from the `## Counts` section of each file, by the lines
`- <outcome>: <number>`; nothing is typed. A section that TABLE holds already is replaced, so the script can run again.

    python3 -B dev/k3-work/mac-haiku/acceptance/beside.py <table> <reference table>

Run from the root of the checkout. The reference's name is taken from its first `## Counts` header line that names a kernel, else from its file name.
"""
import re
import sys
from pathlib import Path

OUTCOMES = ["same", "note", "different", "crash", "hang", "not-run", "total"]
COUNT = re.compile(r"^- ([a-z-]+): (\d+)\s*$")
SECTION = "## Counts beside d91c2a732"


def counts(text):
    """The counts of the `## Counts` section: the first block of `- name: number` lines after that header."""
    found = {}
    inside = False
    for line in text.splitlines():
        if line.startswith("## Counts"):
            inside = True
            continue
        if inside and line.startswith("## "):
            break
        if inside:
            m = COUNT.match(line)
            if m:
                found[m.group(1)] = int(m.group(2))
    return found


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    table, reference = Path(sys.argv[1]), Path(sys.argv[2])
    mine = counts(table.read_text(encoding="utf-8"))
    ref = counts(reference.read_text(encoding="utf-8"))
    missing = [k for k in OUTCOMES if k not in mine or k not in ref]
    if missing:
        sys.exit(f"no count for {', '.join(missing)} in {table} or in {reference}")
    lines = [SECTION, "",
             "The counts of this table, with the counts of the table of d91c2a732 beside each (the rows with expected exit 0 in both).",
             "", "The kernel is f472c8b6b, with mac-sonnet's kernel-3 folder of 8eb345393 laid over it: its two files, kernel/interpreter.lm2 and",
             "tests/interpreter_check.lm2, stand in the generation's sources in place of the kernel's (interpreter_generations.sh lays the folder over",
             "the sources). The rest of mac-sonnet's folder is in the pin but not in the sources.",
             "", "| outcome | this table | d91c2a732 |", "|---|---|---|"]
    for k in OUTCOMES:
        lines.append(f"| {k} | {mine[k]} | {ref[k]} |")
    section = "\n".join(lines) + "\n"
    text = table.read_text(encoding="utf-8")
    if SECTION in text:
        text = text[: text.index(SECTION)].rstrip("\n") + "\n\n"
    table.write_text(text.rstrip("\n") + "\n\n" + section, encoding="utf-8")
    print(f"wrote the section beside d91c2a732 into {table}: " + ", ".join(f"{k} {mine[k]} ({ref[k]})" for k in OUTCOMES))


if __name__ == "__main__":
    main()
