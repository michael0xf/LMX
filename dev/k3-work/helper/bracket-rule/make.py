#!/usr/bin/env python3
# make.py (helper, 29 December 2026; coder's probe through fable_pc: the book's rule 12.1.2-12.1.3, a list in square brackets as the source of an Array).
# Writes programs/br_<form>_<type>_<road>.lm2 (road: run = the compiled BrProbe\run, root = the root twin) and bracket-rule.tsv in the rows.tsv format:
# case, test file (../programs/... beside tests/ in the tree, so tests/ stays untouched), entry (BrProbe\run or -), expected exit, note.
# Names carry the Br prefix: Probe: occurs in 357 files of tests/; Br* names are new (grep before the run).
# Checksum: the weighted sum v[r][c] * (3r + c + 1) over the six places plus length(v): with the six values 1..6 that is 91 + 6 = 97 (length counts all
# elements, coder's note); the row assignment of a, b, c into row 1 gives 0 + 0 + 0 + 4*1 + 5*2 + 6*3 = 32, plus 6: 38. Exit codes are below 256.
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "programs")
os.makedirs(OUT, exist_ok=True)

NAMES = ["BrA", "BrB", "BrC", "BrD", "BrE", "BrF"]
WEIGHTS = [(0, 0, 1), (0, 1, 2), (0, 2, 3), (1, 0, 4), (1, 1, 5), (1, 2, 6)]
FORMS = ["F1", "F2", "F3", "F4", "F5", "F6", "F7", "F8", "F9"]
EXPECT = {"F1": "97", "F2": "97", "F3": "97", "F4": "97", "F5": "97", "F6": "refused", "F7": "97", "F8": "38", "F9": "refused"}
NOTE = {
    "F1": "[][3]T with six elements",
    "F2": "[][]T, rows split by ;",
    "F3": "[][]T with nested brackets",
    "F4": "as F2 with a line break inside the list",
    "F5": "[2][3]T with six elements",
    "F6": "[2][3]T with five elements (refusal expected)",
    "F7": "whole-Array assignment v := [six]",
    "F8": "row assignment v[1][:] := [a b c]",
    "F9": "flat element v[1] := [a b c] (refusal expected by the book)",
}


def expect_for(form, typ):
    # the expectation of a row (29 December, opus, from the table of 232): an int F2, F3 or F4 is refused with the words "diagnoses missing shape"
    # (both extents open: an index has no shape to go by); an F9 is refused with the words about one element (a flat element). Other rows keep EXPECT.
    if typ == "int" and form in ("F2", "F3", "F4"):
        return "refused:diagnoses missing shape"
    if form == "F9":
        return "refused:words about one element"
    return EXPECT[form]


def items(typ):
    if typ == "int":
        return [str(i + 1) for i in range(6)]
    return ["@" + n for n in NAMES]


def zeros(typ):
    return ["0"] * 6 if typ == "int" else ["@BrZ"] * 6


def decls(form, typ):
    it = items(typ)
    t = "int" if typ == "int" else "@BrModel"
    z = zeros(typ)
    abc = ["a", "b", "c"] if typ == "int" else ["@BrA", "@BrB", "@BrC"]
    head = ["a :int 1", "b :int 2", "c :int 3"] if typ == "int" else []
    if form == "F1":
        return ["v :[][3]%s [%s]" % (t, " ".join(it))]
    if form == "F2":
        return ["v :[][]%s [%s; %s]" % (t, " ".join(it[:3]), " ".join(it[3:]))]
    if form == "F3":
        return ["v :[][]%s [[%s] [%s]]" % (t, " ".join(it[:3]), " ".join(it[3:]))]
    if form == "F4":
        return ["v :[][]%s [%s;" % (t, " ".join(it[:3])), "    %s]" % " ".join(it[3:])]
    if form == "F5":
        return ["v :[2][3]%s [%s]" % (t, " ".join(it))]
    if form == "F6":
        return ["v :[2][3]%s [%s]" % (t, " ".join(it[:5]))]
    if form == "F7":
        return ["v :[2][3]%s [%s]" % (t, " ".join(z)), "v := [%s]" % " ".join(it)]
    if form == "F8":
        return head + ["v :[2][3]%s [%s]" % (t, " ".join(z)), "v[1][:] := [%s]" % " ".join(abc)]
    return head + ["v :[2][3]%s [%s]" % (t, " ".join(z)), "v[1] := [%s]" % " ".join(abc)]


def checksum(typ):
    if typ == "int":
        def read(r, c):
            return "v[%d][%d]" % (r, c)
    else:
        def read(r, c):
            return "(v[%d][%d]\\n)" % (r, c)
    return " + ".join("%s * %d" % (read(r, c), w) for r, c, w in WEIGHTS) + " + length(v)"


def model():
    lines = ["BrModel:", "    n :int 0"]
    for i, n in enumerate(NAMES):
        lines += ["%s:" % n, "    n :int %d" % (i + 1)]
    return lines + ["BrZ:", "    n :int 0"]


def program(form, typ, road):
    d = decls(form, typ)
    ck = checksum(typ)
    root = model() + [""] if typ == "at" else []
    if road == "run":
        body = ["BrProbe:", "    return: int", "    run:"] + ["        " + line for line in d] + ["        return: " + ck]
    else:
        body = d + ["BrPick:", "    x :int", "    return: int", "    of:", "        return: x", "BrPick\\of(%s)" % ck]
    return "\n".join(root + body) + "\n"


rows = []
for form in FORMS:
    for typ in ("int", "at"):
        for road in ("run", "root"):
            name = "br_%s_%s_%s" % (form.lower(), typ, road)
            with open(os.path.join(OUT, name + ".lm2"), "w", encoding="utf-8", newline="\n") as f:
                f.write(program(form, typ, road))
            entry = "BrProbe\\run" if road == "run" else "-"
            note = "%s, %s, %s: %s" % (form, "int" if typ == "int" else "@BrModel", "compiled" if road == "run" else "root twin", NOTE[form])
            rows.append([name, "../programs/%s.lm2" % name, entry, expect_for(form, typ), note])

with open(os.path.join(HERE, "bracket-rule.tsv"), "w", encoding="utf-8", newline="\n") as f:
    f.write("# bracket-rule probe (helper, 29 December 2026; coder's request through fable_pc): case, test file (../programs/ beside tests/), entry, expected exit (refused where a refusal is expected), note\n")
    for r in rows:
        f.write("\t".join(r) + "\n")
print("programs: %d" % len(rows))
