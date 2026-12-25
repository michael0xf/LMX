#!/usr/bin/env python3
# book-rows/make.py (examples, 25 December 2026; opus): the programs of the book that give the book's value, as rows of the acceptance. It copies each
# program named in NAMES to lmx-dev/kernel-3/programs/book/ under this folder and writes ACCEPTANCE-ROWS.tsv, the rows to append to
# tools/lmx_dev/acceptance_cases.tsv. NAMES is one name a line. Run from the root of the checkout: python3 dev/k3-work/examples/book-rows/make.py
import pathlib, re, shutil

here = pathlib.Path(__file__).resolve().parent
programs = here.parent / "programs"
out = here / "lmx-dev" / "kernel-3" / "programs" / "book"
out.mkdir(parents=True, exist_ok=True)
names = [n for n in (here / "NAMES").read_text().split("\n") if n]
rows = []
for name in names:
    source = programs / (name + ".lm2")
    text = source.read_text()
    shutil.copyfile(source, out / (name + ".lm2"))
    # the first comment of the file, `# e064: example 64 (…)` in most of them
    said = re.search(r"^# (.*)$", text, re.M).group(1).strip()
    said = re.sub(r"^(tests/)?%s(\.lm2)?: " % re.escape(name), "", said)
    body = text[text.index("\n%s:\n" % name.upper()):]
    compares = re.search(r"differs := (1|Seen)|return: [1-9]", text)
    note = "the author's block, %s" % said
    if not compares:
        note += "; the book names no value here: it translates and runs"
    rows.append("\t".join(["block_" + name, "../programs/book/%s.lm2" % name, name.upper() + "\\run", "0", note]))
(here / "ACCEPTANCE-ROWS.tsv").write_text("\n".join(rows) + "\n")
print(len(rows), "rows")
