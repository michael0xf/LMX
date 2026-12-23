"""Conversion matrix generator (haiku, 23 Dec 2026), version 2.

Cells: each ordered pair of the 19 closed-set spellings and each form (decl, assign, cast), plus one lossy
double -> float cell per form. The expected value comes from the rule (conversion_table.lm2 rows and
LMX_semantics :209 and :229): an integer pair keeps the low bits; a float pair needs a row, and a loss of
precision is refused; a pair without a row is refused.

Writing in this slice (probes in probes/ and the pair root): literals are written for bool, char, short,
int, long, int8_t, int16_t, uint8_t, uint16_t, uint, ulong, size_t, float, double (unsigned literals take a
U or UL suffix). The spellings int32_t, int64_t, uint32_t, uint64_t and ssize_t take no literal in this
slice; their source values come from a long literal through a cast (w, then x :S (cast: (S) w)), and a
source check reads them back through (cast: (long) x).
Checks: an integer target is read back as long through (cast: (long) y) and compared with an independent
long literal; a float or bool target is compared with a literal of its own spelling.
Admitted cells go to ConvA01..; refused cells go to ConvR01.. (only the conversion is written; the expected
result is a refusal). A cell whose expected value lies outside the 64-bit range is listed as unwritable.
"""
import io
import os
import struct

D = os.path.dirname(os.path.abspath(__file__))
PD = os.path.join(D, "programs")
os.makedirs(PD, exist_ok=True)
TYPES = [("bool", "bool", 0, False), ("char", "int", 8, True), ("short", "int", 16, True),
         ("int", "int", 32, True), ("long", "int", 64, True), ("int8_t", "int", 8, True),
         ("int16_t", "int", 16, True), ("int32_t", "int", 32, True), ("int64_t", "int", 64, True),
         ("uint8_t", "int", 8, False), ("uint16_t", "int", 16, False), ("uint32_t", "int", 32, False),
         ("uint64_t", "int", 64, False), ("uint", "int", 32, False), ("ulong", "int", 64, False),
         ("size_t", "int", 64, False), ("ssize_t", "int", 64, True), ("float", "flt", 24, True),
         ("double", "flt", 53, True)]
TBY = {t[0]: t for t in TYPES}
REFUSED_LIT = {"int32_t", "int64_t", "uint32_t", "uint64_t", "ssize_t"}
SRC = {8: (-100, 200), 16: (-30001, 60001), 32: (-2000000001, 4000000001), 64: (-8589934597, 1099511627783)}
ROW = {
    "INT_FLT": {("int", "float"), ("int", "double"), ("long", "double"), ("uint32_t", "double"), ("uint64_t", "double")},
    "INT_BOOL": {("int", "bool"), ("int8_t", "bool")},
    "BOOL_INT": {("bool", "int"), ("bool", "int8_t")},
    "FLT_INT": {("float", "int"), ("double", "int"), ("double", "long"), ("double", "uint32_t")},
    "FLT_FLT": {("float", "double"), ("double", "float")},
}
FORMS = ["decl", "assign", "cast"]


def wrap(v, bits, signed):
    m = v % (1 << bits)
    if signed and m >= (1 << (bits - 1)):
        m -= (1 << bits)
    return m


def exact(v, tn):
    f = struct.unpack("f", struct.pack("f", float(v)))[0] if tn == "float" else float(v)
    return (f == v) if isinstance(v, float) else (int(f) == v)


def src_value(sn, tn):
    S = TBY[sn]
    T = TBY[tn]
    if S[1] == "bool":
        return 1
    if S[1] == "int":
        return SRC[S[2]][0] if S[3] else SRC[S[2]][1]
    if T[1] == "int" and T[3]:
        return -2.75
    return 2.75


def classify(sn, tn, v):
    S = TBY[sn]
    T = TBY[tn]
    sk, tk = S[1], T[1]
    if sn == tn:
        if sk == "int":
            return "admit", v, "built-in integer pair"
        if sn == "bool":
            return "admit", 1, "identity row"
        if sn == "double":
            return "admit", v, "identity row"
        return "refuse", None, "no identity row for float"
    if sk == "int" and tk == "int":
        E, why = wrap(v, T[2], T[3]), "built-in integer pair, low bits"
    elif sk == "int" and tk == "flt":
        if (sn, tn) not in ROW["INT_FLT"]:
            return "refuse", None, "no row %s->%s" % (sn, tn)
        if not exact(v, tn):
            return "refuse", None, "loss of precision (209)"
        E, why = float(v), "row %s->%s, exact" % (sn, tn)
    elif sk == "int" and tk == "bool":
        if (sn, tn) not in ROW["INT_BOOL"]:
            return "refuse", None, "no row %s->bool" % sn
        E, why = (1 if v != 0 else 0), "flag row"
    elif sk == "bool" and tk == "int":
        if (sn, tn) not in ROW["BOOL_INT"]:
            return "refuse", None, "no row bool->%s" % tn
        E, why = 1, "flag row"
    elif sk == "flt" and tk == "flt":
        if (sn, tn) not in ROW["FLT_FLT"]:
            return "refuse", None, "no row %s->%s" % (sn, tn)
        if not exact(v, tn):
            return "refuse", None, "loss of precision (209)"
        E, why = v, "row %s->%s, exact" % (sn, tn)
    elif sk == "flt" and tk == "int":
        if (sn, tn) not in ROW["FLT_INT"]:
            return "refuse", None, "no row %s->%s" % (sn, tn)
        E, why = int(v), "trunc row, toward zero"
    else:
        return "refuse", None, "no row %s->%s" % (sn, tn)
    if isinstance(E, int) and not (-(1 << 63) <= E < (1 << 63)):
        return "unwritable", None, "expected value beyond the 64-bit range; not written in this slice"
    return "admit", E, why


def lit_src(sn, v):
    if sn == "bool":
        return "1" if v else "0"
    if sn in ("float", "double"):
        return repr(float(v))
    if not TBY[sn][3]:
        return str(int(v)) + ("UL" if sn in ("ulong", "size_t") else "U")
    return str(int(v))


def src_lines(n, sn, v):
    xs = "x%d" % n
    if sn in REFUSED_LIT:
        ws = "w%d" % n
        return ["%s :long %s" % (ws, str(int(v))), "%s :%s (cast: (%s) %s)" % (xs, sn, sn, ws)], True
    return ["%s :%s %s" % (xs, sn, lit_src(sn, v))], False


def zero_lines(n, tn):
    ys = "y%d" % n
    if tn in REFUSED_LIT:
        z = "z%d" % n
        return ["%s :long 0" % z, "%s :%s (cast: (%s) %s)" % (ys, tn, tn, z)]
    T = TBY[tn]
    if T[1] == "flt":
        zl = "0.0"
    elif tn == "bool":
        zl = "0"
    elif not T[3]:
        zl = "0UL" if tn in ("ulong", "size_t") else "0U"
    else:
        zl = "0"
    return ["%s :%s %s" % (ys, tn, zl)]


def form_lines(n, tn, form):
    ys, xs = "y%d" % n, "x%d" % n
    if form == "decl":
        return ["%s :%s %s" % (ys, tn, xs)]
    if form == "assign":
        return zero_lines(n, tn) + ["%s := %s" % (ys, xs)]
    return ["%s :%s (cast: (%s) %s)" % (ys, tn, tn, xs)]


def check_lines(n, tn, E):
    ys, es = "y%d" % n, "e%d" % n
    if tn == "bool":
        return ["%s :bool %s" % (es, "1" if E else "0"), "if: %s != %s" % (ys, es)]
    if TBY[tn][1] == "flt":
        return ["%s :%s %s" % (es, tn, repr(float(E))), "if: %s != %s" % (ys, es)]
    el, ck = "eL%d" % n, "ck%d" % n
    return ["%s :long %s" % (el, str(int(E))), "%s :long (cast: (long) %s)" % (ck, ys),
            "if: %s != %s" % (ck, el)]


def admit_lines(c):
    n = c["id"]
    src, made = src_lines(n, c["s"], c["v"])
    L = ["        " + s for s in src]
    if made:
        L += ["        sc%d :long (cast: (long) x%d)" % (n, n), "        if: sc%d != w%d" % (n, n),
              "            Platform\\text_code\\line(\"source\", %d)" % n]
    L += ["        " + s for s in form_lines(n, c["t"], c["form"])]
    L += ["        " + s for s in check_lines(n, c["t"], c["E"])]
    L += ["            Platform\\text_code\\line(\"differs\", %d)" % n]
    return L


def refuse_lines(c):
    n = c["id"]
    src, _ = src_lines(n, c["s"], c["v"])
    L = ["        " + s for s in src]
    L += ["        " + s for s in form_lines(n, c["t"], c["form"])]
    L += ["        if: y%d != y%d" % (n, n), "            Platform\\text_code\\line(\"never\", %d)" % n]
    return L


def write_group(name, lines_of, group_cells):
    lines = ['include: "<stddef.h>"', "Conv%s:" % name, "    import: @layout", "    return: int", "    run:"]
    for c in group_cells:
        lines += lines_of(c)
    lines += ["        return: 0", "end: Conv%s" % name, ""]
    with io.open(os.path.join(PD, "Conv%s.lm2" % name), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines))


def main():
    cells = []
    cid = 0
    for sn, _, _, _ in TYPES:
        for tn, _, _, _ in TYPES:
            v = src_value(sn, tn)
            for form in FORMS:
                cid += 1
                rule, E, why = classify(sn, tn, v)
                cells.append(dict(id=cid, s=sn, t=tn, form=form, v=v, rule=rule, E=E, why=why))
    for form in FORMS:
        cid += 1
        cells.append(dict(id=cid, s="double", t="float", form=form, v=0.1, rule="refuse", E=None,
                          why="loss of precision (209), value 0.1"))
    admit = [c for c in cells if c["rule"] == "admit"]
    refuse = [c for c in cells if c["rule"] == "refuse"]
    unw = [c for c in cells if c["rule"] == "unwritable"]
    gmap = {}
    for k in range(0, len(admit), 60):
        name = "A%02d" % (k // 60 + 1)
        write_group(name, admit_lines, admit[k:k + 60])
        for c in admit[k:k + 60]:
            gmap[c["id"]] = name
    for k in range(0, len(refuse), 60):
        name = "R%02d" % (k // 60 + 1)
        write_group(name, refuse_lines, refuse[k:k + 60])
        for c in refuse[k:k + 60]:
            gmap[c["id"]] = name
    with io.open(os.path.join(D, "manifest.tsv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("cell\tsource\ttarget\tform\tvalue\trule\texpected\treason\tgroup\n")
        for c in cells:
            f.write("%d\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n" % (
                c["id"], c["s"], c["t"], c["form"], repr(c["v"]), c["rule"],
                "" if c["E"] is None else repr(c["E"]), c["why"], gmap.get(c["id"], "-")))
    print("cells %d: admit %d (groups %d), refuse %d (groups %d), unwritable %d"
          % (len(cells), len(admit), (len(admit) + 59) // 60, len(refuse), (len(refuse) + 59) // 60, len(unw)))


if __name__ == "__main__":
    main()
