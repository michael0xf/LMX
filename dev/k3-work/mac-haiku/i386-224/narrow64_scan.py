#!/usr/bin/env python3
"""Complete scan for narrowing casts of 64-bit values in a kernel folder (the list of finder is by group headers and misses lines).

A narrowing cast is `(cast: (T) ...)` where T is size_t, uint, int, uintptr_t, uint32_t, int32_t, ushort, short, or its pointer form (@T).
A line is a candidate when the cast's line holds evidence of a 64-bit value: the field `\\magnitude` (StaticValue, ulonglong), a name that
this same file declares as ulonglong, longlong, uint64_t or int64_t (pointer forms included), or one of those type words itself.
Output: a TSV (file, line, evidence, names, finder row, text) on stdout. Usage: narrow64_scan.py KERNEL_DIR [FINDER_TSV]
"""
import re
import sys
from pathlib import Path

NARROW = re.compile(r"\(cast:\s*\(\s*(size_t|uint|int|uintptr_t|uint32_t|int32_t|ushort|short|@size_t|@int|@uint|@uintptr_t)\s*\)")
WIDE_TYPE = re.compile(r"(?<![\w\\])(ulonglong|longlong|uint64_t|int64_t)(?![\w])")
DECL = re.compile(r"(?<![\w\\])([A-Za-z_]\w*)\s*:\s*@?(ulonglong|longlong|uint64_t|int64_t)(?![\w])")
MAGNITUDE = re.compile(r"\\magnitude(?![\w])")


def finder_rows(path):
    rows = {}
    if not path:
        return rows
    for line in Path(path).read_text(encoding="utf-8").split("\n")[3:]:
        parts = line.split("\t")
        if len(parts) >= 4 and parts[1].endswith(".lm2") and parts[2].isdigit():
            rows.setdefault((parts[1], int(parts[2])), parts[0] + ":" + parts[3][:20])
    return rows


def main():
    kernel = Path(sys.argv[1])
    finder = finder_rows(sys.argv[2] if len(sys.argv) > 2 else None)
    print("file\tline\tevidence\tnames\tfinder\ttext")
    total = 0
    for path in sorted(kernel.glob("*.lm2")):
        lines = path.read_text(encoding="utf-8").split("\n")
        wide_names = set()
        for line in lines:
            for m in DECL.finditer(line):
                wide_names.add(m.group(1))
        for number, line in enumerate(lines, 1):
            if not NARROW.search(line):
                continue
            evidence, names = [], []
            if MAGNITUDE.search(line):
                evidence.append("magnitude")
            for name in sorted(wide_names):
                if re.search(r"(?<![\w\\])" + re.escape(name) + r"(?![\w])", line):
                    names.append(name)
            if names:
                evidence.append("name")
            if WIDE_TYPE.search(line):
                evidence.append("type")
            if not evidence:
                continue
            total += 1
            text = re.sub(r"\s+", " ", line.strip())[:170]
            print(f"{path.name}\t{number}\t{','.join(evidence)}\t{','.join(names)}\t{finder.get((path.name, number), '')}\t{text}")
    print(f"# candidates: {total}", file=sys.stderr)


if __name__ == "__main__":
    main()
