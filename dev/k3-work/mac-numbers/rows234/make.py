"""Gathers the rows of the four parts of mac-numbers for 234 into one table in the form of the acceptance: ACCEPTANCE-ROWS.tsv, the
programs under tests/. The sources are mac-haiku's row folders; the expectations are what the runs of 29 December showed over 233M
(check240: 441 of 492, generations equal). A row whose name the table has already replaces it (the words of shapewords).

    python3 make.py <tree of 234>          (the tree gives the old programs: refused_rows_g is renewed from it)
"""

import pathlib
import sys

tree = pathlib.Path(sys.argv[1])
here = pathlib.Path(__file__).resolve().parent
work = here.parent.parent
haiku = work / "mac-haiku"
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


def cells(path):
    for line in path.read_text().splitlines():
        parts = line.split("\t")
        if len(parts) >= 4 and not line.startswith("#") and parts[0] != "name":
            yield parts


def row(name, source, entry, expected, note):
    (tests / (name + ".lm2")).write_text(source.read_text())
    rows.append("\t".join([name, name + ".lm2", entry, expected, note]))


# shapewords (and ptrwords): the words of the rows the table has
for parts in cells(haiku / "inputaxes/ACCEPTANCE-ROWS-words.tsv"):
    if parts[3].startswith("refused") and not parts[0].endswith("_interp"):
        rows.append("\t".join(parts[:5]))

# shapewords: refused_rows_g asks the words of an Array of other axes through sys.translate
old = (tree / "lmx-dev/kernel-3/tests/refused_rows_g.lm2").read_text()
said = 'ArrayOtherAxes\\\\run()\\n", 11, "the Array does not take that shape: its written extents and the source\'s differ a"'
assert old.count(said) == 1, old.count(said)
(tests / "refused_rows_g.lm2").write_text(old.replace(said, 'ArrayOtherAxes\\\\run()\\n", 11, "a [3][2]int Array is given to [2][3]int a"'))

# listlinks: a list assigned to a whole Array of links, and one index given a list
for parts in cells(haiku / "assignrefs/cases.tsv"):
    name, file, entry, expected = parts[:4]
    if expected.startswith("refused"):
        expected = "126" if "_letter_" in name else "refused:11"
    row("ll_" + name, haiku / "assignrefs" / file, entry, expected, "234: a list assigned to an Array of links (LMX_semantics 12.1.3)")
for parts in cells(haiku / "rowrefs/ROWS.tsv"):
    name, file, entry, expected = parts[:4]
    # the translator's row of an Array of pointers still says the old words with 15: after 234
    if "_row_bare_" in name and name != "ptr_row_bare_translator":
        expected = "126" if name.endswith("_letter") else "refused:11"
        row("ll_" + name, haiku / "rowrefs" / file, entry, expected, "234: one index of an Array is one element (LMX_semantics 12.1.3)")

# sourcecount: how many sources copy, merge and import take
for parts in cells(haiku / "sources-count/ROWS.tsv"):
    name, file, entry, expected = parts[:4]
    source = haiku / "sources-count/programs" / file
    if not source.is_file():
        source = haiku / "sources-count" / file
    if expected == "refused":
        expected = "126" if name.endswith("_l") else "refused:11"
    row("sc_" + name, source, entry, expected, "234: copy one source, merge two or more, import one or more (LMX_semantics :1220, :2532)")

# onestep: the address of a path of one step
for parts in cells(haiku / "pathbelow/ROWS.tsv"):
    name, file, entry, expected = parts[:4]
    if name.startswith("c_pointer_"):
        row("os_" + name, haiku / "pathbelow" / file, entry, expected, "234: @(\\name) on the interpreter road")

rows = ["\t".join(r.split("\t")[:4] + ["234, " + noted(r.split("\t")[0])]) for r in rows]
# an `import:` with no source is refused by the tool itself, before the letter is sent (opus, 2 January; importrule)
rows = ["\t".join(r.split("\t")[:3] + ["refused:11 import takes at least one source"] + r.split("\t")[4:]) if r.startswith("sc_import_no_source") else r for r in rows]
sys.path.insert(0, str(here.parent / "words"))
from letters import finish

rows = finish(rows, tests)
(here / "ACCEPTANCE-ROWS.tsv").write_text("\n".join(rows) + "\n")
print(len(rows), "rows,", len(list(tests.glob("*.lm2"))), "programs")
