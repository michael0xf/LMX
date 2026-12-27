#!/usr/bin/env python3
# subset_probe.py (mac-haiku, 27 December 2026): kernel_status.probe itself (the translation and the LM3 answer, with the bodies of
# kernel_status.main) for the catalogue variants listed in a file, on one library snapshot. Output: the columns of kernel_status.main's
# CSV, without the source, groups and actuals columns, on stdout.
#   python3 -B subset_probe.py LIBRARY TOOL RUNNER NAMES.tsv > rows.tsv        (NAMES.tsv: one "name<TAB>path" per line)
import csv
import pathlib
import sys

LIB = pathlib.Path(sys.argv[1]).resolve()
TOOL = pathlib.Path(sys.argv[2]).resolve()
RUNNER = pathlib.Path(sys.argv[3]).resolve()
sys.path.insert(0, str(LIB / "tools"))
import kernel_status as ks  # noqa: E402  (its ROOT is the library folder given)

assert ks.ROOT == LIB, (ks.ROOT, LIB)
groups, dependencies = ks.declarations()
index = {(name, variant["api"]): variant for name, variant in ks.catalogue()}
wanted = [tuple(line.rstrip("\n").split("\t")) for line in open(sys.argv[4], encoding="utf-8") if line.strip()]
writer = csv.writer(sys.stdout, dialect="excel-tab", lineterminator="\n")
writer.writerow(["name", "family", "path", "tool_status", "first_tool_result", "interpreter_status", "interpreter_result"])
for name, path in wanted:
    variant = index[(name, path)]
    group, _ = path.split("\\", 1)
    graph, _ = ks.closure(groups, dependencies, group)
    address = f"        method :@ @({path})\n        return: method != 0"
    call = f"        fixture :[3]int [1 2 3]\n        {path}({ks.arguments(variant)})\n        return: 1"
    result = ks.probe(TOOL, RUNNER, graph, address, call, 60, path)
    writer.writerow([name, variant["family"], path, *result])
    sys.stdout.flush()
