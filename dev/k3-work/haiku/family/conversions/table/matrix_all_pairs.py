"""The matrix over all ordered pairs of the arithmetic spellings (haiku, 23 Dec 2026): 20 spellings, 400 pairs, three forms
(declaration, assignment, cast), 1200 cells, one program per source spelling (20 programs of 60 cells). Each cell prints
`cell N` and, where the value differs from the C value, `differs N`. The expected value is the C value of the conversion
(integers wrap to their width, a float is truncated to an integer, a number is rounded to float32, a nonzero number is
a true bool). Some spellings take no literal in this slice: they are written through a `long` and a cast.
Writes matrix/programs/M<index>.lm2 and matrix/cells.tsv. Run with python -B matrix_all_pairs.py."""
import io
import os
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
PD = os.path.join(HERE, "matrix", "programs")

# spelling: (family, bits, signed, source value). The source value is the value the cells start from.
SPELL = [
    ("bool", "bool", 1, False, 1),
    ("char", "int", 8, True, -100), ("short", "int", 16, True, -1000), ("int", "int", 32, True, -2000000001),
    ("long", "int", 64, True, -8589934597), ("int8_t", "int", 8, True, -100), ("int16_t", "int", 16, True, -1000),
    ("int32_t", "int", 32, True, -2000000001), ("int64_t", "int", 64, True, -8589934597),
    ("uint8_t", "int", 8, False, 200), ("uint16_t", "int", 16, False, 60001),
    ("uint32_t", "int", 32, False, 4000000001), ("uint64_t", "int", 64, False, 1099511627783),
    ("uint", "int", 32, False, 4000000001), ("ulong", "int", 64, False, 1099511627783),
    ("size_t", "int", 64, False, 1099511627783), ("ssize_t", "int", 64, True, -8589934597),
    ("float", "float", 32, True, 2.75), ("double", "float", 64, True, 2.75), ("ldouble", "float", 80, True, 2.75),
]
NO_LITERAL = {"int32_t", "int64_t", "uint32_t", "uint64_t", "ssize_t"}
NUM = {s[0]: s for s in SPELL}


def wrap(v, bits, signed):
    m = v % (1 << bits)
    if signed and m >= (1 << (bits - 1)):
        m -= 1 << bits
    return m


def f32(x):
    return struct.unpack("f", struct.pack("f", float(x)))[0]


def c_value(src, tgt):
    """The value a C conversion of src (its source value) to tgt gives."""
    fam_s, v = NUM[src][1], NUM[src][4]
    fam_t, bits_t, signed_t = NUM[tgt][1], NUM[tgt][2], NUM[tgt][3]
    if tgt == "bool":
        return 1 if v != 0 else 0
    if fam_t == "float":
        return f32(v) if tgt == "float" else float(v)
    if fam_s == "float":
        v = int(v)  # truncation toward zero
    return wrap(int(v), bits_t, signed_t)


def value_text(value, name):
    """The text of a value written as a literal of TYPE name (only for spellings that take one)."""
    if name == "bool":
        return "1" if value else "0"
    fam = NUM[name][1] if name in NUM else "int"
    if fam == "float":
        return repr(float(value))
    if name in ("uint8_t", "uint16_t", "uint", "uint32_t"):
        return "%dU" % int(value)
    if name in ("ulong", "size_t", "uint64_t"):
        return "%dUL" % int(value)
    return "%d" % int(value)


def declare(name, value, var):
    """The lines that declare var of TYPE name with value: returns (before, declaration). A spelling with no literal
    takes its value through a long: before writes the long, the declaration casts it."""
    if name in NO_LITERAL:
        return ["%sw :long %d" % (var, value)], "%s :%s (cast: (%s) %sw)" % (var, name, name, var)
    return [], "%s :%s %s" % (var, name, value_text(value, name))


def cell(n, src, tgt, form):
    before = []
    lines = []
    b, d = declare(src, NUM[src][4] if src != "bool" else 1, "x%d" % n)
    if src == "float" or src == "double" or src == "ldouble":
        b, d = [], "x%d :%s %s" % (n, src, repr(float(NUM[src][4])))
    before += b
    lines.append(d)
    if form == "decl":
        lines.append("y%d :%s x%d" % (n, tgt, n))
    elif form == "assign":
        zb, zd = declare(tgt, 0, "y%d" % n)
        before += zb
        lines.append(zd)
        lines.append("y%d := x%d" % (n, n))
    else:
        lines.append("y%d :%s (cast: (%s) x%d)" % (n, tgt, tgt, n))
    expected = c_value(src, tgt)
    eb, ed = declare(tgt, expected, "e%d" % n)
    if NUM[tgt][1] == "float":
        ed = "e%d :%s %s" % (n, tgt, repr(float(expected)))
    before += eb
    lines.append(ed)
    lines.append("if: y%d != e%d" % (n, n))
    lines.append('    Platform\\text_code\\line("differs", %d)' % n)
    return before + lines


def program(index, src):
    lines = ['include: "<stddef.h>"', "M%d:" % index, "    import: @layout", "    return: int", "    run:"]
    n = 0
    for tgt in [s[0] for s in SPELL]:
        for form in ("decl", "assign", "cast"):
            n += 1
            lines.append('        Platform\\text_code\\line("cell", %d)' % n)
            lines += ["        " + line for line in cell(n, src, tgt, form)]
    lines += ["        return: 0", "end: M%d" % index, ""]
    return "\n".join(lines), n


def main():
    os.makedirs(PD, exist_ok=True)
    rows = []
    for index, spec in enumerate(SPELL):
        text, cells = program(index, spec[0])
        io.open(os.path.join(PD, "M%d.lm2" % index), "w", encoding="utf-8", newline="\n").write(text)
        rows.append((index, spec[0], cells))
    with io.open(os.path.join(HERE, "matrix", "cells.tsv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("program\tsource\tcells\n")
        for r in rows:
            f.write("M%d\t%s\t%d\n" % (r[0], r[1], r[2]))
    print("programs written:", len(rows), "| cells per program:", sorted(set(r[2] for r in rows)),
          "| total:", sum(r[2] for r in rows))


if __name__ == "__main__":
    main()
