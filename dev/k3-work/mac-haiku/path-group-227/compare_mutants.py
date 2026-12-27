#!/usr/bin/env python3
# compare_mutants.py (mac-haiku, 27 December 2026): the answers of the catalogue probes that reach the changed groups, on the edited library
# (the reference) and on mutants of it (one declaration deleted each). A mutant that changes no answer shows that these probes do not read the
# deleted declaration; then equal answers before and after the edit say nothing about the edit. Prints, per mutant, the number of variants
# compared and the ones whose answer changed, with both answers.
#   python3 -B compare_mutants.py REFERENCE.tsv MUTANT.tsv [MUTANT.tsv ...]
import csv
import sys

ANSWERS = ("tool_status", "first_tool_result", "interpreter_status", "interpreter_result")


def load(path):
    with open(path, encoding="utf-8") as handle:
        return {(row["name"], row["path"]): row for row in csv.DictReader(handle, dialect="excel-tab")}


reference = load(sys.argv[1])
print(f"reference {sys.argv[1]}: {len(reference)} variants")
for path in sys.argv[2:]:
    mutant = load(path)
    keys = sorted(set(reference) & set(mutant))
    changed = [key for key in keys if any(reference[key][field] != mutant[key][field] for field in ANSWERS)]
    print(f"{path}: compared {len(keys)}, answers changed in {len(changed)}")
    for key in changed:
        ref, mut = reference[key], mutant[key]
        print(f"  CHANGED {key[0]} {key[1]}")
        print(f"    reference: tool {ref['tool_status']} {ref['first_tool_result'][:110]} | lm3 {ref['interpreter_status']} {ref['interpreter_result'][:110]}")
        print(f"    mutant:    tool {mut['tool_status']} {mut['first_tool_result'][:110]} | lm3 {mut['interpreter_status']} {mut['interpreter_result'][:110]}")
