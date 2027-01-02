"""Gathers the rows of the parts released in 233 that the table does not have (opus, 29 December: «what is released without rows can be
lost silently»): mac-haiku's rowstore, grouping, rowrefs, pointerpath and pathbelow, in the form of the acceptance, into
ACCEPTANCE-ROWS.tsv with the programs under tests/. Left out: the rows that rows234 has (`x[1] := […]`, `@(\\b)`), and two where the
words or code are not yet the ones the book asks: the translator's `t[1] := […]` of a row of pointers, `list_count_refused`, and the two
translator rows of an index of an open axis (`pp_refusal`), all «not written» with 15 where a rule refuses. The expectations are the ones the run over 233M showed.

    python3 make.py
"""

import pathlib
import sys

here = pathlib.Path(__file__).resolve().parent
haiku = here.parent.parent / "mac-haiku"
tests = here / "tests"
tests.mkdir(exist_ok=True)

import re
basis = {}
for line in (haiku / "rows-basis/BASIS.tsv").read_text().splitlines():
    fields = line.split("\t")
    if len(fields) >= 3 and not line.startswith("#"):
        basis[fields[0]] = (fields[1], " ".join(fields[2:]))


def noted(name):
    """The basis of a row (mac-haiku, from the program and the book): hand, or run and derived again; «the same derivation» is given in full."""
    mark, text = basis[name]
    if text.startswith(("Тот же", "Та же")):
        road = r"_(letter|translator|root|at_run|at_root|l|t)$"
        for other, (_, longer) in basis.items():
            if other != name and re.sub(road, "", other) == re.sub(road, "", name) and not longer.startswith(("Тот же", "Та же")):
                return mark + ": " + text + " [" + other + ": " + longer + "]"
    return mark + ": " + text

rows = []
for part, prefix, note in (("rowstore", "rs_", "a row written by one store (ARRAY_STORAGE :527)"), ("grouping", "gr_", "groups that give an Array (LMX_semantics 12.1)"),
                           ("rowrefs", "rr_", "a row of an Array of pointers"), ("pointerpath", "pp_", "a field behind an element taken by two indexes"),
                           ("pathbelow", "pb_", "the address of a path below a pointer")):
    for line in (haiku / part / "ROWS.tsv").read_text().splitlines():
        cells = line.split("\t")
        if len(cells) < 4 or line.startswith("#") or cells[0] == "name":
            continue
        name, file, entry, expected = cells[:4]
        if "_row_bare_" in name or name.startswith("c_pointer_") or name == "list_count_refused" or name in ("pp_refusal_translator", "pp_refusal_root"):
            continue
        if expected == "abort:134":
            expected = "abort"
        if expected == "refused":
            expected = "126" if name.endswith("_letter") else "refused:11"
        (tests / (prefix + name + ".lm2")).write_text((haiku / part / file).read_text())
        rows.append("\t".join([prefix + name, prefix + name + ".lm2", entry, expected, "233, " + note + "; " + noted(prefix + name)]))
sys.path.insert(0, str(here.parent / "words"))
from letters import finish

rows = finish(rows, tests)
(here / "ACCEPTANCE-ROWS.tsv").write_text("\n".join(rows) + "\n")
print(len(rows), "rows")
