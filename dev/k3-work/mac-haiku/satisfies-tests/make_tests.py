#!/usr/bin/env python3
"""Test modules for satisfies from six book programs (for mac, 25 December 2026; written by mac-haiku).

Each program dev/k3-work/astra-web/books/<folder>/<file>.lm2 becomes one module Sat<folder number><file number><letter>, for example
s1081/02a becomes Sat108102a. Its own definitions keep their meaning under the prefix of the module. The module has:
  run     returns what the program's Probe\\run returns (the satisfies(...) expression of the program, prefixed);
  own_expected   copied from calls214's c_nested_call.lm2 (CNestedCall): 1 where the interpreter gives the expected known value of run;
  check   returns 0 where run gives the expected value (taken from books/STATEMENTS.tsv, column `expected`) and the interpreter agrees
          (the acceptance entry is check, expected exit 0).
The expected value is read from STATEMENTS.tsv; nothing is typed in here by hand, except the list of programs.
Run from the repository root:  python3 -B dev/k3-work/mac-haiku/satisfies-tests/make_tests.py
"""
import csv
import re
from pathlib import Path

ROOT = Path(".")
BOOKS = ROOT / "dev/k3-work/astra-web/books"
TEMPLATE = ROOT / "dev/k3-work/mac/calls214/kernel-3/tests/c_nested_call.lm2"
OUT = ROOT / "dev/k3-work/mac-haiku/satisfies-tests"
PROGRAMS = ["s1081/02a", "s1081/02b", "s1414/01a", "s1414/01b", "s1419/01a", "s1419/01b"]

template = TEMPLATE.read_text(encoding="utf-8")
own_start = template.index("    own_expected:\n")
own_end = template.index("    return: int\n    run:\n", own_start)
OWN_EXPECTED = template[own_start:own_end]

expected = {}
with (BOOKS / "STATEMENTS.tsv").open(encoding="utf-8", newline="") as stream:
    for row in csv.DictReader(stream, delimiter="\t"):
        if row["program"].endswith(".lm2"):
            program = row["program"][:-4]
            if program in PROGRAMS and row["input"] == "Probe\\run()":
                expected.setdefault(program, set()).add(row["expected"].strip())
for program in PROGRAMS:
    if program not in expected or len(expected[program]) != 1:
        raise SystemExit(f"no single expected value for {program}: {expected.get(program)}")
    value = expected[program].pop()
    if value not in ("0", "1"):
        raise SystemExit(f"expected value of {program} is not 0 or 1: {value}")
    expected[program] = int(value)

rows = []
for program in PROGRAMS:
    folder, name = program.split("/")
    number = folder.removeprefix("s")
    file_number, letter = name[:2], name[2]
    module = f"Sat{number}{file_number}{letter}"
    source = (BOOKS / program).with_suffix(".lm2").read_text(encoding="utf-8")
    head, _, probe = source.partition("Probe:\n")
    if not probe:
        raise SystemExit(f"no Probe in {program}")
    names = sorted(set(re.findall(r"^([A-Z][A-Za-z0-9]*):\s*$", head, re.M)))
    returned = re.search(r"return: (satisfies\(.*\))\s*$", probe, re.M)
    if not returned:
        raise SystemExit(f"no satisfies return in {program}")
    renamed = lambda text: re.sub(r"\b(" + "|".join(map(re.escape, names)) + r")\b", module + r"\1", text)
    file_text = "\n".join([
        f"# satisfies, the book program {program} (dev/k3-work/astra-web/books/{program}.lm2): module {module}.",
        f"# run gives what its Probe\\run gives; check is 0 where run gives the expected value (books/STATEMENTS.tsv: {expected[program]})",
        "# and the interpreter gives it too (own_expected, from calls214's c_nested_call.lm2). mac-haiku, 25 December 2026, for mac.",
        "include: \"<stdio.h>\"",
        "include: \"<stdlib.h>\"",
        "include: \"<string.h>\"",
        "",
        renamed(head).rstrip("\n"),
        f"{module}:",
        "    import: @layout",
        OWN_EXPECTED.rstrip("\n"),
        "    return: int",
        "    run:",
        f"        return: {renamed(returned.group(1))}",
        "    check:",
        f"        if: {module}\\run() != {expected[program]}",
        "            return: 1",
        f"        if: {module}\\own_expected\\gives(\"{module}\" \"run\" {expected[program]}ULL) = 0",
        "            return: 101",
        "        return: 0",
        f"end: {module}",
        "",
    ])
    out_name = f"satisfies_static_s{number}_{file_number}{letter}.lm2"
    (OUT / out_name).write_text(file_text, encoding="utf-8", newline="\n")
    rows.append((f"satisfies_static_s{number}_{file_number}{letter}", out_name, f"{module}\\check", "0",
                 f"satisfies, book {program}: the value of its Probe\\run is {expected[program]} (STATEMENTS.tsv); "
                 f"module {module}; satisfies is not written yet"))
    print(out_name, module, "expected", expected[program])

table = OUT / "ACCEPTANCE-ROWS.tsv"
with table.open("w", encoding="utf-8", newline="\n") as stream:
    stream.write("# rows for tools/lmx_dev/acceptance_cases.tsv, the satisfies tests of six book programs (mac-haiku, 25 December 2026, for mac).\n")
    stream.write("# The entry is check of the module: exit 0 where run gives the book's expected value by both roads. Today satisfies is not written,\n")
    stream.write("# so these rows cannot pass until it is.\n")
    stream.write("# case\ttest file\tentry\texpected exit\tnote\n")
    for row in rows:
        stream.write("\t".join(row) + "\n")
print("rows:", len(rows), "table:", table)
