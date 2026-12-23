"""The ordered pairs of the arithmetic TYPEs that the conversion table has no row for today (haiku, 23 Dec 2026).

SPELL: bool, char, the integer TYPEs of all widths, float, double, ldouble: 20 spellings, 400 ordered pairs, identity
pairs included. Rows are the add\\row and add\\forbidden calls of kernel/conversion_table.lm2 (build, authored).
The kind proposed for a missing pair follows one rule, which is checked against every existing row here (the
comment names the kind of each row): identity for one spelling of one width and signedness family; flag for bool;
float between an integer and a floating TYPE, trunc from a floating TYPE to an integer; sign where the signedness
changes; widen or narrow by width within one family, where size_t and ssize_t rank between 32 and 64 bits as the
existing rows rank them (uint64_t to size_t is narrow). Writes table/missing_pairs.tsv."""
import io
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
TABLE = "C:/Nyasha_Planet/LMX/lmx-dev/kernel-3/kernel/conversion_table.lm2"

# spelling: (family, key, signedness): key is the width in bits; size_t and ssize_t rank at 63.5
SPEC = {
    "bool": ("bool", 0, "-"),
    "char": ("int", 8, "s"), "int8_t": ("int", 8, "s"), "uint8_t": ("int", 8, "u"),
    "short": ("int", 16, "s"), "int16_t": ("int", 16, "s"), "uint16_t": ("int", 16, "u"),
    "int": ("int", 32, "s"), "int32_t": ("int", 32, "s"), "uint": ("int", 32, "u"), "uint32_t": ("int", 32, "u"),
    "long": ("int", 64, "s"), "int64_t": ("int", 64, "s"), "ulong": ("int", 64, "u"), "uint64_t": ("int", 64, "u"),
    "size_t": ("int", 63.5, "u"), "ssize_t": ("int", 63.5, "s"),
    "float": ("float", 32, "f"), "double": ("float", 64, "f"), "ldouble": ("float", 80, "f"),
}
SPELL = list(SPEC)


def kind(a, b):
    if a == b:
        return "identity"
    fa, ka, sa = SPEC[a]
    fb, kb, sb = SPEC[b]
    if fa == "bool" or fb == "bool":
        return "flag"
    if fa == "float" and fb == "float":
        return "widen" if ka < kb else "narrow"
    if fa == "int" and fb == "float":
        return "float"
    if fa == "float" and fb == "int":
        return "trunc"
    if sa != sb:
        return "sign"
    if ka < kb:
        return "widen"
    if ka > kb:
        return "narrow"
    return "identity"


def existing():
    text = io.open(TABLE, encoding="utf-8").read()
    rows = {}
    for m in re.finditer(r'ConversionTable\\add\\(row|forbidden)\(arena "([^"]+)" "([^"]+)"\)(\s*#\s*([a-z]+))?', text):
        rows[(m.group(2), m.group(3))] = m.group(5) or ("forbidden" if m.group(1) == "forbidden" else "?")
    return rows


def main():
    rows = existing()
    mismatches = []
    for (a, b), comment in rows.items():
        if a in SPEC and b in SPEC and comment != "?":
            if kind(a, b) != comment:
                mismatches.append((a, b, comment, kind(a, b)))
    missing = []
    present = 0
    for a in SPELL:
        for b in SPELL:
            if (a, b) in rows:
                present += 1
            else:
                missing.append((a, b, kind(a, b)))
    print("ordered pairs of the 20 spellings:", len(SPELL) * len(SPELL))
    print("already written as rows:", present)
    print("missing today:", len(missing))
    counts = {}
    for _, _, k in missing:
        counts[k] = counts.get(k, 0) + 1
    print("missing by proposed kind:", dict(sorted(counts.items())))
    print("existing rows (both spellings in the 20) that the rule would classify differently:", len(mismatches))
    for m in mismatches[:12]:
        print("   ", m)
    with io.open(os.path.join(HERE, "missing_pairs.tsv"), "w", encoding="utf-8", newline="\n") as f:
        f.write("from\tto\tproposed_kind\n")
        for a, b, k in missing:
            f.write("%s\t%s\t%s\n" % (a, b, k))


if __name__ == "__main__":
    main()
