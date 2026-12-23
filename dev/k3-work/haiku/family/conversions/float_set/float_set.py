"""FIFTH-FLOAT-1 (haiku, 23 Dec 2026): the native side of floating and bool cases for the interpreter.

One case per program, so that one refusal does not hide the others. Each program prints one line `value N`,
where N is an int made from the result (multiplied before the cast where precision must show). The python
reference column is a check only: float32 rounding is emulated with struct; the native product is the verdict. A free numeral takes the float type beside a float operand
(LMX_semantics :607), so a float place times a literal is rounded to float.
Writes programs/F01..F49.lm2 and cases.tsv in this folder."""
import io
import os
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
PD = os.path.join(HERE, "programs")


def f32(x):
    return struct.unpack("f", struct.pack("f", x))[0]


CASES = [
    ("F01", "double literal", ["x :double 2.75"], "(cast: (int) (x * 100.0))", lambda: int(2.75 * 100.0)),
    ("F02", "float literal", ["x :float 0.1"], "(cast: (int) (x * 1000000000.0))", lambda: int(f32(f32(0.1) * f32(1e9)))),
    ("F03", "double literal 0.1", ["x :double 0.1"], "(cast: (int) (x * 1000000000.0))", lambda: int(0.1 * 1e9)),
    ("F04", "ldouble literal 0.1", ["x :ldouble 0.1"], "(cast: (int) (x * 1000000000.0))", lambda: int(0.1 * 1e9)),
    ("F05", "float to double", ["x :float 0.1", "y :double x"], "(cast: (int) (y * 1000000000.0))", lambda: int(f32(0.1) * 1e9)),
    ("F06", "double to float (narrow)", ["x :double 0.1", "y :float x"], "(cast: (int) (y * 1000000000.0))", lambda: int(f32(f32(0.1) * f32(1e9)))),
    ("F07", "int to double", ["i :int 7", "y :double i"], "(cast: (int) (y * 10.0))", lambda: 70),
    ("F08", "int to float, exact", ["i :int 7", "y :float i"], "(cast: (int) (y * 10.0))", lambda: 70),
    ("F09", "int to float, loss", ["i :int 16777217", "y :float i"], "(cast: (int) y)", lambda: int(f32(16777217.0))),
    ("F10", "long to double, loss", ["i :long 9007199254740993", "y :double i"], "(cast: (int) (y - 9007199254740992.0))", lambda: int(float(9007199254740993) - 9007199254740992.0)),
    ("F11", "double sum", ["x :double 1.5 + 2.25"], "(cast: (int) (x * 100.0))", lambda: int((1.5 + 2.25) * 100.0)),
    ("F12", "double quotient", ["x :double 7.0 / 2.0"], "(cast: (int) (x * 10.0))", lambda: int(3.5 * 10.0)),
    ("F13", "double 1/3 times 3", ["x :double 1.0 / 3.0 * 3.0"], "(cast: (int) (x * 1000000.0))", lambda: int((1.0 / 3.0 * 3.0) * 1000000.0)),
    ("F14", "float sum", ["x :float 0.1 + 0.2"], "(cast: (int) (x * 1000000000.0))", lambda: int(f32(f32(f32(0.1) + f32(0.2)) * f32(1e9)))),
    ("F15", "double sum 0.1 + 0.2", ["x :double 0.1 + 0.2"], "(cast: (int) (x * 1000000000.0))", lambda: int((0.1 + 0.2) * 1e9)),
    ("F16", "unary minus, literal", ["x :double -2.5"], "(cast: (int) (x * 10.0))", lambda: -25),
    ("F17", "unary minus of a place", ["x :double 2.5", "y :double -x"], "(cast: (int) (y * 10.0))", lambda: -25),
    ("F18", "int plus double", ["i :int 3", "d :double i + 0.5"], "(cast: (int) (d * 10.0))", lambda: 35),
    ("F19", "int division", ["i :int 7 / 2"], "i", lambda: 3),
    ("F20", "float times int", ["f :float 1.5", "g :double f * 4"], "(cast: (int) g)", lambda: 6),
    ("F21", "cast trunc, positive", [], "(cast: (int) 2.75)", lambda: 2),
    ("F22", "cast trunc, negative", [], "(cast: (int) (-2.75))", lambda: -2),
    ("F23", "cast int to double", [], "(cast: (int) ((cast: (double) 7) * 10.0))", lambda: 70),
    ("F24", "cast double to float", ["x :double 0.1", "y :float (cast: (float) x)"], "(cast: (int) (y * 1000000000.0))", lambda: int(f32(f32(0.1) * f32(1e9)))),
    ("F25", "cast int to float, loss", [], "(cast: (int) (cast: (float) 16777217))", lambda: int(f32(16777217.0))),
    ("F26", "double greater", ["b :bool 2.5 > 1.5"], "(cast: (int) b)", lambda: 1),
    ("F27", "double less", ["b :bool 0.1 < 0.2"], "(cast: (int) b)", lambda: 1),
    ("F28", "double equal", ["b :bool 1.0 = 1.0"], "(cast: (int) b)", lambda: 1),
    ("F29", "float against double, equal", ["f :float 0.1", "d :double 0.1", "b :bool f = d"], "(cast: (int) b)", lambda: 1 if f32(0.1) == 0.1 else 0),
    ("F30", "int less than double", ["i :int 2", "b :bool i < 2.5"], "(cast: (int) b)", lambda: 1),
    ("F31", "not of a comparison", ["b :bool !(1.5 > 2.5)"], "(cast: (int) b)", lambda: 1),
    ("F32", "or of comparisons", ["b :bool (1.5 > 2.5) || (3.0 > 2.0)"], "(cast: (int) b)", lambda: 1),
    ("F33", "and of comparisons", ["b :bool (1.5 > 2.5) && (3.0 > 2.0)"], "(cast: (int) b)", lambda: 0),
    ("F34", "not of a bool place", ["b :bool 1", "c :bool !b"], "(cast: (int) c)", lambda: 0),
    ("F35", "bool stored in an int place", ["b :bool 1.5 > 0.5", "i :int b"], "i", lambda: 1),
    ("F36", "bool plus int", ["b :bool 1 = 1", "i :int b + 1"], "i", lambda: 2),
    ("F37", "float to bool, flag", ["b :bool 0.0"], "(cast: (int) b)", lambda: 0),
    ("F38", "cast float to bool", [], "(cast: (int) (cast: (bool) 2.5))", lambda: 1),
    ("F39", "double storage and read", ["x :double 0.1", "y :double x", "y := 0.5", "z :double y"], "(cast: (int) (z * 10.0))", lambda: 5),
    ("F40", "float storage and assignment", ["x :float 0.1", "y :float 0.0", "y := x"], "(cast: (int) (y * 1000000000.0))", lambda: int(f32(f32(0.1) * f32(1e9)))),
    ("F41", "double binary minus", ["x :double 5.5 - 2.25"], "(cast: (int) (x * 100.0))", lambda: int((5.5 - 2.25) * 100.0)),
    ("F42", "double times", ["x :double 1.5 * 4.0"], "(cast: (int) (x * 10.0))", lambda: int(6.0 * 10.0)),
    ("F43", "ldouble sum", ["x :ldouble 1.5 + 2.25"], "(cast: (int) (x * 100.0))", lambda: int((1.5 + 2.25) * 100.0)),
    ("F44", "ldouble to double", ["x :ldouble 0.1", "y :double x"], "(cast: (int) (y * 1000000000.0))", lambda: int(0.1 * 1e9)),
    ("F45", "ldouble comparison", ["x :ldouble 0.5", "b :bool x > 0.25"], "(cast: (int) b)", lambda: 1),
    ("F46", "probe: float cast to double, then product", ["x :float 0.1"], "(cast: (int) ((cast: (double) x) * 1000000000.0))", lambda: int(f32(0.1) * 1e9)),
    ("F47", "probe: float place times double place", ["x :float 0.1", "d :double 1000000000.0"], "(cast: (int) (x * d))", lambda: int(f32(0.1) * 1e9)),
    ("F48", "probe: double division alone (F13 minus the multiplication)", ["x :double 1.0 / 3.0"], "(cast: (int) (x * 1000000.0))", lambda: int((1.0 / 3.0) * 1000000.0)),
    ("F49", "probe: double two multiplications", ["x :double 1.0 * 3.0 * 3.0"], "(cast: (int) (x * 1000000.0))", lambda: int(9.0 * 1000000.0)),
]


def program(cid, body, expr):
    lines = ['include: "<stddef.h>"', cid + ":", "    import: @layout", "    return: int", "    run:"]
    lines += ["        " + b for b in body]
    lines += ['        Platform\\text_code\\line("value", %s)' % expr, "        return: 0", "end: " + cid, ""]
    return "\n".join(lines)


def main():
    os.makedirs(PD, exist_ok=True)
    rows = []
    for cid, title, body, expr, ref in CASES:
        io.open(os.path.join(PD, cid + ".lm2"), "w", encoding="utf-8", newline="\n").write(program(cid, body, expr))
        rows.append((cid, title, " ; ".join(body), expr, str(ref())))
    with io.open(os.path.join(HERE, "cases.tsv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("id\ttitle\tsource\tprint\tpython_reference\n")
        for r in rows:
            f.write("\t".join(r) + "\n")
    print("programs written:", len(CASES))


if __name__ == "__main__":
    main()
