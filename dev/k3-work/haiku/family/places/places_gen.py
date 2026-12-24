"""Write the LMX kind x place test matrix: programs/<Cell>.lm2 and cells.tsv.

Run: python -B places_gen.py   (no arguments; the files are written next to this script)
"""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PROGRAMS = os.path.join(HERE, "programs")
BS = "\\"  # the LMX path operator; a constant keeps the forms below readable
# the kernel's printing method: a program names the kernel through the dot (Opus, 24 December 2026; the book's programs
# kernel-3/programs/book_e085.lm2 print with `Platform.text_code\line(...)`)
PRINT = "Platform.text_code" + BS + "line"
COLUMNS = ["id", "kind", "place", "cell", "value_literal", "readback", "expected", "form_note"]
STR_NOTE = "attempt: Str form not written in this slice; expected refusal"

# T: the kind's type; S: the source name; pre, val: value lines of run; exp: expected line;
# sfx: readback suffix; lit: value literal; ret: literal returned by Make (None: built inside calc)
KINDS = [
    {"kind": "Int", "T": "int", "S": "x", "pre": [], "val": ["x :int 300"],
     "exp": "e :int 300", "sfx": "", "lit": "300", "ret": "300"},
    {"kind": "Dbl", "T": "double", "S": "x", "pre": [], "val": ["x :double 2.75"],
     "exp": "e :double 2.75", "sfx": "", "lit": "2.75", "ret": "2.75"},
    {"kind": "Ptr", "T": "@int", "S": "x", "pre": ["v :int 5"], "val": ["x :@int @v"],
     "exp": "e :int 5", "sfx": "@", "lit": "@v (v :int 5)", "ret": None},
    {"kind": "Arr", "T": "[2]int", "S": "x", "pre": [], "val": ["x :[2]int [1 2]"],
     "exp": "e :int 2", "sfx": "[1]", "lit": "[1 2]", "ret": "[1 2]"},
    {"kind": "Str", "T": "Model", "S": "m", "pre": [], "val": ["m :Model"],
     "exp": "e :int 3", "sfx": BS + "n", "lit": "m :Model (n = 3)", "ret": None},
]
PLACES = ["Local", "Field", "InPos", "InName", "InFrame", "Result", "Elem", "Path", "Ptr", "Group"]
MODEL = ["Model:", "    n :int 3"]


# the zero value of a holder field of each kind: a field that a pointer reaches must hold a value, because an uninitialized
# primitive leaf has no value cell to receive a write through a pointer (LMX_semantics: "An uninitialized primitive leaf has no
# value cell to receive such a write"); the Str kind's field is a Structure and keeps its form
HOLDER_VALUE = {"int": "0", "double": "0.0", "[2]int": "[0 0]", "@int": "0"}  # 0: the null pointer of its TYPE


def holder(t):
    # a Structure is not declared as a variable of its own type (LMX_semantics: `model :@Model @Model`):
    # the holder place is a typed pointer to the Holder group itself
    value = HOLDER_VALUE.get(t)
    return ["Holder:", f"    f :{t}" + (f" {value}" if value is not None else "")]


def take(t):
    return ["Take:", f"    a :{t}", f"    return: {t}", "    calc:", "        return: a"]


def make(k):
    if k["kind"] == "Ptr":  # no pointer literal exists: calc declares w and returns its address
        return ["Make:", "    return: @int", "    calc:", "        w :int 5", "        return: @w"]
    if k["kind"] == "Str":  # closest form: the group returns a field of an instance of Model
        return ["Make:", "    return: int", "    calc:", "        inst :Model",
                f"        return: inst{BS}n"]
    return ["Make:", f"    return: {k['T']}", "    calc:", f"        return: {k['ret']}"]


def build(k, place, cid):
    kind, t, s, sfx = k["kind"], k["T"], k["S"], k["sfx"]
    groups = [MODEL] if kind == "Str" else []
    value = k["pre"] + k["val"]
    notes = [STR_NOTE] if kind == "Str" else []
    if place == "Local":
        body, rb = [f"y :{t} {s}"], "y" + sfx
    elif place == "Field":
        groups.append(holder(t))
        body, rb = ["h :@Holder @Holder", f"h{BS}f := {s}"], f"h{BS}f" + sfx
    elif place == "InPos":
        groups.append(take(t))
        body, rb = [f"r :{t} Take{BS}calc({s})"], "r" + sfx
    elif place == "InName":
        groups.append(take(t))
        body, rb = [f"r :{t} Take{BS}calc(a := {s})"], "r" + sfx
    elif place == "InFrame":
        groups.append(take(t))
        body, rb = [f"a :{t} {s}", f"r :{t} Take{BS}calc()"], "r" + sfx
    elif place == "Result":
        groups.append(make(k))
        value = []  # the value is built inside calc, so run declares nothing
        rt = "int" if kind == "Str" else t
        if kind == "Str":
            sfx = ""  # Make returns the field itself
        body, rb = [f"r :{rt} Make{BS}calc()"], "r" + sfx
        if kind == "Ptr":
            notes.append("closest: no pointer literal; calc declares w and returns @w "
                         "(the mk/f case of interpreter_check.lm2)")
        if kind == "Str":
            notes.append("closest: Make returns the field n of an inner Model; return: int, "
                         "readback without suffix")
    elif place == "Elem":
        body, rb = [f"arr :[2]{t}", f"arr[1] := {s}"], "arr[1]" + sfx
    elif place == "Path":
        groups.append(holder(t))
        body, rb = ["s :@Holder @Holder", f"s{BS}f := {s}"], f"s{BS}f" + sfx
    elif place == "Ptr":
        groups.append(holder(t))
        body, rb = ["s :@Holder @Holder", "p :@Holder s", f"p{BS}f := {s}"], f"p{BS}f" + sfx
    elif place == "Group":
        body, rb = [f"ga :{t}", f"gb :{t}", f"(ga; gb) := ({s}; {s})"], "gb" + sfx
    else:
        raise ValueError(place)
    cell = "P" + kind + place
    return {
        "id": cid, "kind": kind, "place": place, "cell": cell,
        "value_literal": k["lit"], "readback": rb, "expected": k["exp"],
        "form_note": "; ".join(notes) or "template",
        "text": render(cell, cid, groups, value, body, k["exp"], rb),
    }


def render(cell, cid, groups, value, body, expected, rb):
    lines = ['include: "<stddef.h>"']
    for group in groups:
        lines += group
    lines += [f"{cell}:", "    import: @layout", "    return: int", "    run:",
              f'        {PRINT}("cell", {cid})']
    lines += ["        " + line for line in value + body]
    lines += [f"        {expected}",
              f"        if: {rb} != e",
              f'            {PRINT}("differs", {cid})',
              "        return: 0",
              f"end: {cell}"]
    return "\n".join(lines) + "\n"


def check(rows):
    """Re-read every program: one marker, one expected line, one if line, and the end line."""
    assert len(rows) == 50, len(rows)
    for row in rows:
        path = os.path.join(PROGRAMS, row["cell"] + ".lm2")
        with open(path, encoding="utf-8") as f:
            lines = [line.strip() for line in f.read().splitlines()]
        assert lines.count(f'{PRINT}("cell", {row["id"]})') == 1, path
        assert lines.count(row["expected"]) == 1, path
        assert lines.count(f"if: {row['readback']} != e") == 1, path
        assert lines[-1] == f"end: {row['cell']}", path


def main():
    os.makedirs(PROGRAMS, exist_ok=True)
    rows = []
    for k in KINDS:
        for place in PLACES:
            row = build(k, place, len(rows) + 1)
            with open(os.path.join(PROGRAMS, row["cell"] + ".lm2"), "w",
                      encoding="utf-8", newline="\n") as f:
                f.write(row["text"])
            rows.append(row)
    with open(os.path.join(HERE, "cells.tsv"), "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, delimiter="\t", lineterminator="\n")
        writer.writerow(COLUMNS)
        writer.writerows([row[c] for c in COLUMNS] for row in rows)
    check(rows)
    print(f"wrote {len(rows)} programs to {PROGRAMS} and cells.tsv; checks passed")


if __name__ == "__main__":
    main()
