"""The 218 interpreter-reachable admitted cells of the conversion matrix (haiku, 23 Dec 2026).

Cells: integer spellings whose literal is written (char, short, int, long, int8_t, int16_t, uint8_t, uint16_t,
uint, ulong, size_t), forms decl and assign, admitted by the rule, expected value from the manifest (rule
column). Writes: programs/ConvCellsNat.lm2 (native, one marker line per cell) and interp/InterpCells.lm2 (the
interpreter check harness of tests/interpreter_check.lm2 with its run body replaced by one case per cell).
Also checks each expected value against ctypes."""
import ctypes
import io
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_conversions as g  # noqa: E402

W = ["char", "short", "int", "long", "int8_t", "int16_t", "uint8_t", "uint16_t", "uint", "ulong", "size_t"]
CT = {"char": ctypes.c_byte, "short": ctypes.c_short, "int": ctypes.c_int, "long": ctypes.c_int64,  # LP64 long
      "int8_t": ctypes.c_int8, "int16_t": ctypes.c_int16, "uint8_t": ctypes.c_uint8,
      "uint16_t": ctypes.c_uint16, "uint": ctypes.c_uint, "ulong": ctypes.c_uint64, "size_t": ctypes.c_size_t}
ORIG = "C:/Nyasha_Planet/LMX/lmx-dev/kernel-3/tests/interpreter_check.lm2"


def load_cells():
    cells = []
    with io.open(os.path.join(HERE, "manifest.tsv"), encoding="utf-8") as f:
        next(f)
        for line in f:
            cid, s, t, form, value, rule, expected, reason, group = line.rstrip("\n").split("\t")
            if rule == "admit" and s in W and t in W and form in ("decl", "assign"):
                v = int(value)
                E = int(expected)
                cells.append(dict(id=int(cid), s=s, t=t, form=form, v=v, E=E))
    return cells


def zero_text(tn):
    if tn in ("ulong", "size_t"):
        return "0UL"
    if g.TBY[tn][3] is False:
        return "0U"
    return "0"


def statements(c):
    sx = g.lit_src(c["s"], c["v"])
    te = g.lit_src(c["t"], c["E"])
    if c["form"] == "decl":
        return ["x :%s %s" % (c["s"], sx), "y :%s x" % c["t"], "e :%s %s" % (c["t"], te),
                "if: y != e", "    return: 1", "return: 0"]
    return ["x :%s %s" % (c["s"], sx), "y :%s %s" % (c["t"], zero_text(c["t"])), "y := x",
            "e :%s %s" % (c["t"], te), "if: y != e", "    return: 1", "return: 0"]


def native_program(cells):
    lines = ['include: "<stddef.h>"', "ConvCellsNat:", "    import: @layout", "    return: int", "    run:"]
    for c in cells:
        lines.append('        Platform\\text_code\\line("cell", %d)' % c["id"])
        body = statements(c)
        for b in body:
            ind = "        " + ("    " if b.startswith("    ") else "")
            lines.append(ind + b.lstrip(" ") if not b.startswith("    ") else ind + b.lstrip(" "))
        # the mismatch line is the last statement of the if block: replace the return: 1 with the differs print
        lines[-1] = lines[-1]
    lines += ["        return: 0", "end: ConvCellsNat", ""]
    return "\n".join(lines)


def native_program2(cells):
    out = ['include: "<stddef.h>"', "ConvCellsNat:", "    import: @layout", "    return: int", "    run:"]
    for c in cells:
        n = c["id"]
        out.append('        Platform\\text_code\\line("cell", %d)' % n)
        out.append("        x%d :%s %s" % (n, c["s"], g.lit_src(c["s"], c["v"])))
        if c["form"] == "decl":
            out.append("        y%d :%s x%d" % (n, c["t"], n))
        else:
            out.append("        y%d :%s %s" % (n, c["t"], zero_text(c["t"])))
            out.append("        y%d := x%d" % (n, n))
        out.append("        e%d :%s %s" % (n, c["t"], g.lit_src(c["t"], c["E"])))
        out.append("        if: y%d != e%d" % (n, n))
        out.append('            Platform\\text_code\\line("differs", %d)' % n)
    out += ["        return: 0", "end: ConvCellsNat", ""]
    return "\n".join(out)


def interp_program(cells):
    src = io.open(ORIG, encoding="utf-8").read().split("\n")
    assert src[7] == "    run:", repr(src[7])
    assert src[156].strip().startswith("if: failed != 0"), repr(src[156])
    body = ["        failed :int 0"]
    for c in cells:
        body.append('        Platform\\text_code\\line("cell", %d)' % c["id"])
        body.append("        failed := failed + InterpreterCheck\\text_value_rule_to_int\\one(\"%s\" 0 0 \"\" 0 0)"
                    % "\\n".join(statements_text(c)))
    body.append('        Platform\\text_code\\line("interpreter cells: failed " failed)')
    new = src[:8] + body + src[156:]
    text = "\n".join(new).replace("InterpreterCheck", "InterpCells")
    return text


def statements_text(c):
    st = statements(c)
    return [st[0]] + ["        " + s.lstrip(" ") if not s.startswith("    ") else "        " + s for s in st[1:]]


def ctypes_check(cells):
    bad = []
    for c in cells:
        val = ctypes.c_longlong(0)
        raw = CT[c["s"]](c["v"]).value
        ct = CT[c["t"]](raw).value
        if ct != c["E"]:
            bad.append((c["id"], c["s"], c["t"], c["v"], c["E"], ct))
    return bad


def main():
    cells = load_cells()
    print("cells:", len(cells), "decl", sum(1 for c in cells if c["form"] == "decl"),
          "assign", sum(1 for c in cells if c["form"] == "assign"))
    bad = ctypes_check(cells)
    print("ctypes disagreements:", len(bad), bad[:5])
    io.open(os.path.join(HERE, "programs", "ConvCellsNat.lm2"), "w", encoding="utf-8", newline="\n").write(native_program2(cells))
    io.open(os.path.join(HERE, "interp", "InterpCells.lm2"), "w", encoding="utf-8", newline="\n").write(interp_program(cells))
    with io.open(os.path.join(HERE, "interp", "cells.tsv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("cell\tsource\ttarget\tform\tvalue\texpected\tctypes\n")
        for c in cells:
            f.write("%d\t%s\t%s\t%s\t%d\t%d\t%d\n" % (c["id"], c["s"], c["t"], c["form"], c["v"], c["E"],
                                                       CT[c["t"]](CT[c["s"]](c["v"]).value).value))
    print("written programs/ConvCellsNat.lm2 and interp/InterpCells.lm2")


if __name__ == "__main__":
    main()
