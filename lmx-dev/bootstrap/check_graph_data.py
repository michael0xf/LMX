#!/usr/bin/env python3
"""Check that the numeric graph tables of a translated C file are, byte for byte, the words written in its text.

graph.py writes each table as `.long` values in an __asm__ block (_words). This compiles the C file to an object
with the given C compiler, finds each table's symbol and section with objdump, extracts that section with objcopy
and compares the bytes with the words in the C text. Little-endian targets only (the hosts are x86-64); the words
are 32-bit. The object is compiled without sanitizers: the table bytes do not depend on them.

Usage: check_graph_data.py FILE.c [--cc GCC]   (exit 0 when every table is equal and at least one is found)
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import shutil
import struct
import subprocess
import sys
import tempfile

BLOCK_START = re.compile(r'^__asm__\("\.section \.rodata\\n\.balign 4\\n\.globl (\w+)\\n\1:\\n"$')
LONG_LINE = re.compile(r'^    "\.long ([0-9, ]+)\\n"$')
BLOCK_END = '    ".text\\n");'
COUNT = re.compile(r'^static const size_t (\w+)_count = (\d+);$')
SECTION_LINE = re.compile(r'^\s*(\d+)\s+(\S+)\s+[0-9a-f]+\s')
SYMBOL_LINE = re.compile(r'\(sec\s+(-?\d+)\).*0x([0-9a-f]+)\s+(\S+)$')


def tables_in(text: str) -> dict[str, tuple[list[int], int | None]]:
    """Each table's name -> (its words, the value of NAME_count if the text states it)."""
    tables: dict[str, tuple[list[int], int | None]] = {}
    lines = text.split("\n")
    counts = {match.group(1): int(match.group(2)) for match in map(COUNT.match, lines) if match}
    index = 0
    while index < len(lines):
        start = BLOCK_START.match(lines[index])
        if not start:
            index += 1
            continue
        name = start.group(1)
        words: list[int] = []
        index += 1
        while lines[index] != BLOCK_END:
            long_line = LONG_LINE.match(lines[index])
            if not long_line:
                raise ValueError(f"{name}: line {index + 1} is not a .long line of the table")
            words += [int(number) for number in long_line.group(1).split(",")]
            index += 1
        tables[name] = (words, counts.get(name))
        index += 1
    return tables


def tool(name: str, directory: Path | None) -> str:
    found = shutil.which(name, path=str(directory)) if directory else None
    found = found or shutil.which(name)
    if found is None:
        raise FileNotFoundError(f"binutils tool not found: {name}")
    return found


def check(c_file: Path, cc: str) -> dict:
    text = c_file.read_text(encoding="utf-8")
    tables = tables_in(text)
    if not tables:
        raise ValueError("no .long table in the C file: nothing to check")
    cc_path = shutil.which(cc)
    if cc_path is None:
        raise FileNotFoundError(f"C compiler not found: {cc}")
    directory = Path(cc_path).resolve().parent
    objdump, objcopy = tool("objdump", directory), tool("objcopy", directory)
    report = {"file": str(c_file), "tables": {}, "result": "passed"}
    with tempfile.TemporaryDirectory(prefix="lmx-graph-data-") as work:
        obj = Path(work) / "tables.o"
        built = subprocess.run([cc_path, "-std=c99", "-O0", "-g0", "-c", str(c_file), "-o", str(obj)],
                               capture_output=True, text=True, encoding="utf-8", errors="replace")
        if built.returncode != 0 or not obj.is_file():
            raise ValueError("compilation to an object failed: " + built.stderr.strip()[-300:])
        sections = {}   # objdump -h numbers from 0; the symbol table's `sec` numbers from 1
        for line in subprocess.run([objdump, "-h", str(obj)], capture_output=True, text=True).stdout.splitlines():
            match = SECTION_LINE.match(line)
            if match:
                sections[int(match.group(1)) + 1] = match.group(2)
        symbols = {}
        for line in subprocess.run([objdump, "-t", str(obj)], capture_output=True, text=True).stdout.splitlines():
            match = SYMBOL_LINE.search(line)
            if match:
                symbols.setdefault(match.group(3), (int(match.group(1)), int(match.group(2), 16)))
        for name, (words, count_value) in tables.items():
            entry = {"words": len(words), "statedCount": count_value}
            report["tables"][name] = entry
            expected = [] if (count_value == 0 and words == [0]) else words
            if count_value is not None and count_value != len(expected):
                raise ValueError(f"{name}: NAME_count says {count_value} but the table has {len(expected)} words")
            if name not in symbols or symbols[name][0] <= 0:
                raise ValueError(f"{name}: no defined symbol in the object")
            section_number, offset = symbols[name]
            section = sections.get(section_number)
            entry.update(section=section, offset=offset)
            if section is None:
                raise ValueError(f"{name}: section {section_number} has no name")
            raw = Path(work) / (name + ".bin")
            subprocess.run([objcopy, "-O", "binary", "-j", section, str(obj), str(raw)], check=True,
                           capture_output=True)
            data = raw.read_bytes()
            size = 4 * len(expected)
            if offset + size > len(data):
                raise ValueError(f"{name}: the object holds {len(data) - offset} bytes, {size} expected")
            found = list(struct.unpack_from(f"<{len(expected)}I", data, offset))
            equal = found == expected
            first = next((i for i, (a, b) in enumerate(zip(found, expected)) if a != b), None)
            entry.update(bytesCompared=size, equal=equal, firstMismatch=first)
            if not equal:
                report["result"] = "failed"
    return report


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("c_file", type=Path)
    parser.add_argument("--cc", default="gcc", help="C compiler; its directory is searched first for objdump/objcopy")
    args = parser.parse_args(argv)
    try:
        report = check(args.c_file, args.cc)
    except (ValueError, OSError, subprocess.CalledProcessError) as error:
        print(json.dumps({"file": str(args.c_file), "result": "error", "message": str(error)}, indent=2))
        return 2
    print(json.dumps(report, indent=2))
    return 0 if report["result"] == "passed" else 1


if __name__ == "__main__":
    sys.exit(main())
