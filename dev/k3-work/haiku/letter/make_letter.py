#!/usr/bin/env python3
"""make_letter.py (haiku, 28 December 2026). Makes the two book programs of the LETTER check (opus's order: the driver of
canonical_lazy_branch_letter.lm2 appended from its BookDriver: line to the end, as finder's prep230.sh does) and the DIRECT copies.

- s0785/01a: the driver's post gets a catch for the declared failure ReceiverIndex, with the number 90 as the answer (the catch form
  of lmx-dev/kernel-3/tests/array_automatic_letter.lm2: `catch:` with `reason :@char` and the failure's name). The failures that
  Probe\\run copies from `[*]` are NOT named here (their names come from a copied list): the row is marked driver.
- s0211/01a: no catch: its declared failures are copied from graph.names\\throws, so the row is marked driver.
Run from the repository root: python -I -B dev/k3-work/haiku/letter/make_letter.py
"""
import io
import os

ROOT = "C:/Nyasha_Planet/LMX"
TEMPLATE = os.path.join(ROOT, "lmx-dev/kernel-3/programs/canonical_lazy_branch_letter.lm2")
BOOKS = os.path.join(ROOT, "dev/k3-work/astra-web/books")
OUT = os.path.join(ROOT, "dev/k3-work/haiku/letter")

ANSWER = "                    BookDriver\\receive\\put\n"
CATCH = ("                catch:\n"
         "                    reason :@char\n"
         "                    ReceiverIndex:\n"
         "                        BookDriver\\result := 90\n")

tpl = io.open(TEMPLATE, encoding="utf-8").read().replace("\r\n", "\n").split("\n")
start = next(i for i, line in enumerate(tpl) if line.startswith("BookDriver:"))
driver = "\n".join(tpl[start:]).rstrip("\n") + "\n"

os.makedirs(OUT, exist_ok=True)
for prog, with_catch in (("s0785_01a", True), ("s0211_01a", False)):
    group = prog.split("_")[0]
    book = io.open(os.path.join(BOOKS, group, "01a.lm2"), encoding="utf-8", errors="replace").read().replace("\r\n", "\n")
    name = "book230_" + prog
    io.open(os.path.join(OUT, name + ".lm2"), "w", encoding="utf-8", newline="\n").write(book)
    letter = book.rstrip("\n") + "\n\n" + driver
    if with_catch:
        assert letter.count(ANSWER) == 1, letter.count(ANSWER)
        letter = letter.replace(ANSWER, ANSWER + CATCH)
    io.open(os.path.join(OUT, name + "_letter.lm2"), "w", encoding="utf-8", newline="\n").write(letter)
    print("written", name, "and", name + "_letter", "catch" if with_catch else "no catch (driver)")

ROWS = [
    ("book230_s0785_01a", "../programs/letter/book230_s0785_01a.lm2", "Probe\\run", "12",
     "DIRECT: s0785/01a (RUN-LIST-230 rank 27)"),
    ("book230_s0785_01a_letter", "../programs/letter/book230_s0785_01a_letter.lm2", "-", "12",
     "LETTER: the driver; catch ReceiverIndex -> 90; the copied names of [*] are not named here (driver)"),
    ("book230_s0211_01a", "../programs/letter/book230_s0211_01a.lm2", "Probe\\run", "3",
     "DIRECT: s0211/01a (RUN-LIST-230 rank 13:0)"),
    ("book230_s0211_01a_letter", "../programs/letter/book230_s0211_01a_letter.lm2", "-", "3",
     "LETTER: the driver without catch (failure names copied from graph.names: driver)"),
]
io.open(os.path.join(OUT, "letter-rows.tsv"), "w", encoding="utf-8", newline="\n").write(
    "".join("\t".join(r) + "\n" for r in ROWS))
print("letter-rows.tsv:", len(ROWS), "rows")
