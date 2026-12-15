"""opus, 2026-12-01: one small program per documented declaration form (docs/spec/TYPE_DECLARATION_FORMS.md sections 1,
2, 6 and L2 section 18), for the acceptance table of FABLE-OPUS-POINTER-FORMS-20261201-01. Each program holds the
form (with what it needs before it) and `int: done 1`. Graph route: FORM.lm3. Module route: FORM.lm2 (a machine fn
with the form as a local), only for forms a machine function can hold.
    python -I gen_forms.py OUTDIR
"""
import os
import sys

out = sys.argv[1]
os.makedirs(out, exist_ok=True)
MODEL = "@: Model (int: x 1)\n"
graph = [
    # id, needs, form
    ("T01", MODEL, "@Model: p"),
    ("T02", "", "@int: left"),
    ("T03", MODEL, "[]Model: arr"),
    ("T04", "", "[]int: values"),
    ("T05", MODEL, "[]Model: arr [Model Model]"),
    ("T06", MODEL, "[]Model: [Model Model]"),
    ("T07", "", "[]int: values [1 2 3]"),
    ("T08", "", "[]int: [1 2 3]"),
    ("C01", "", "@@int: pp"),
    ("C02", "", "@@@int: ppp"),
    ("C03", "", "[]@int: pointers"),
    ("C04", "", "@[]int: arrayPtr"),
    ("C05", "", "[][]int: plane"),
    ("C06", "", "[][][]int: arr"),
    ("C07", "", "[][3]int: plane"),
    ("C08", "", "[2][5]int: plane"),
    ("C09", MODEL, "[2]Model: models"),
    ("C10", "", "[]@[]int: links"),
    ("C11", "", "[]@@int: chains"),
    ("C12", "", "@[]@int: pointerArrayPtr"),
    ("C13", "", "[]@: refs"),
    ("C14", MODEL, "@[]Model: modelsPtr"),
    ("C15", "", "int: value 7\n@int: p1 @value\n@@int: p2 @p1\n@@@int: p3 @p2"),
    ("D01", "", "[](1)int: [1 2 3 4]"),
    ("D02", "", "@(2)int: ptr_to_ptr"),
    ("D03", "", "[](1 + 2)int: volume"),
    ("D04", "", "@(1 + 2)int: ptr3"),
    ("D05", "", "[]int: sizes [2 2 3 3]\n[](sizes)int: customTypeArray"),
    ("D06", "", "[](2)@(3)int: pointers"),
    ("D07", "", "@(3)[](2)int: arrayPtr"),
    ("D08", "", "[5]@: voidarray"),
    ("D09", "", "[](2)@(3): arr"),
    ("L01", "", "@: p 0"),
    ("L02", MODEL, "@: p Model"),
    ("L03", MODEL, "@Model: p 0"),
    ("L04", MODEL, "@Model: p Model"),
    ("L05", "", "@size_t: length"),
    ("L06", "", "@@: storage"),
    ("L07", "", "@@int: q 0"),
]
for gid, needs, form in graph:
    with open(os.path.join(out, gid + ".lm3"), "w", encoding="utf-8", newline="\n") as f:
        f.write(needs + form + "\nint: done 1\n")
module = [
    ("M01", "@int: p 0"),
    ("M02", "@@char: names 0"),
    ("M03", "@size_t: length 0"),
    ("M04", "@@: storage 0"),
    ("M05", "@: p 0"),
    ("M06", "[4]int: a"),
    ("M07", "[2][3]int: plane"),
    ("M08", "[]int: values [1 2 3]"),
    ("M09", "@[4]int: ap 0"),
    ("M10", "[4]@int: pa"),
]
for mid, form in module:
    with open(os.path.join(out, mid + ".lm2"), "w", encoding="utf-8", newline="\n") as f:
        f.write("fn: pf_%s (@int: values; size_t: n) int\n    %s\n    if: n = 0U\n        return: 0\n    return: 1\nend: pf_%s\n"
                % (mid.lower(), form, mid.lower()))
print(len(graph), "graph,", len(module), "module")
