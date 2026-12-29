# compare_src.py (helper, 29 December 2026; fifth's request: the translation FROM THE SOURCES against the product start, i.e. whether toLmx builds
# the same structure as the sources). Inputs: the walk of the translation (walk_all.py with WALK_ROOT_SKIP=system: its root children from system_end on
# are the program part) and the walk of the product start (the graph loaded from lmx.lmx). Walk lines: path, family, length, via, text.
# 1. Structure by path, names left out: the translation's program child R.i is compared with the product's R.(i - system_end). The family must agree on every
#    common path. The length is compared where the family is a count (structure, characters); the other families hold an address in length, so they are not compared.
# 2. Names as a set of strings: the text of each name record (walk_all.py reads it through the length field L or the storage field S); a name whose text is
#    not resolved is counted apart.
import collections
import sys

COUNT_FAMILIES = ("structure", "characters")


def load(path):
    rows = {}
    order = []
    system_end = None
    with open(path) as f:
        for line in f:
            if line.startswith("#"):
                if "system_end" in line:
                    system_end = int(line.split("system_end")[1].split(",")[0].split()[0])
                continue
            parts = line.rstrip("\n").split("\t")
            rows[parts[0]] = (parts[1], int(parts[2]), parts[3], parts[4])
            order.append(parts[0])
    return rows, order, system_end


def shifted(rows, order, shift):
    out = {}
    out_order = []
    wrong = 0
    for p in order:
        fam, length, via, text = rows[p]
        q = p
        if p == "R":
            length = length - shift
        elif p.startswith("R."):
            parts = p.split(".")
            i = int(parts[1])
            if i < shift:
                wrong += 1
                continue
            parts[1] = str(i - shift)
            q = ".".join(parts)
        out[q] = (fam, length, via, text)
        out_order.append(q)
    return out, out_order, wrong


def structure(a, a_order, b, b_order):
    a_paths = [p for p in a_order if a[p][0] != "name"]
    b_paths = [p for p in b_order if b[p][0] != "name"]
    a_set = set(a_paths)
    b_set = set(b_paths)
    both = [p for p in a_paths if p in b_set]
    only_a = [p for p in a_paths if p not in b_set]
    only_b = [p for p in b_paths if p not in a_set]
    fam_diff = [p for p in both if a[p][0] != b[p][0]]
    same = [p for p in both if a[p][0] == b[p][0]]
    len_diff = [p for p in same if a[p][0] in COUNT_FAMILIES and a[p][1] != b[p][1]]
    not_compared = collections.Counter(a[p][0] for p in same if a[p][0] not in COUNT_FAMILIES)
    return {"a": len(a_paths), "b": len(b_paths), "both": len(both), "only_a": only_a, "only_b": only_b,
            "fam_diff": fam_diff, "len_diff": len_diff, "not_compared": not_compared}


def names(a, a_order, b, b_order):
    def texts(rows, order):
        resolved = [rows[p][3] for p in order if rows[p][0] == "name" and rows[p][2] != "none"]
        unresolved = sum(1 for p in order if rows[p][0] == "name" and rows[p][2] == "none")
        return resolved, unresolved
    ra, ua = texts(a, a_order)
    rb, ub = texts(b, b_order)
    sa = set(ra)
    sb = set(rb)
    return {"ra": len(ra), "ua": ua, "da": len(sa), "rb": len(rb), "ub": ub, "db": len(sb),
            "both": len(sa & sb), "only_a": sorted(sa - sb), "only_b": sorted(sb - sa)}


def main():
    a_raw, a_order_raw, system_end = load(sys.argv[1])
    b_raw, b_order_raw, _ = load(sys.argv[2])
    if system_end is None:
        print("no system_end in the translation walk summary")
        return 2
    a, a_order, wrong = shifted(a_raw, a_order_raw, system_end)
    b, b_order, _ = shifted(b_raw, b_order_raw, 0)
    print("root: translation program part %d (shift %d), product %d; translation children below the shift %d"
          % (a["R"][1], system_end, b["R"][1], wrong))
    s = structure(a, a_order, b, b_order)
    print("STRUCTURE (paths, names left out): translation %d, product %d; in both %d; only translation %d; only product %d; family differs %d; "
          "length differs (structure, characters) %d; same family, length not compared %d"
          % (s["a"], s["b"], s["both"], len(s["only_a"]), len(s["only_b"]), len(s["fam_diff"]), len(s["len_diff"]), sum(s["not_compared"].values())))
    print("  families whose length is not compared (same family, count): %s" % dict(s["not_compared"].most_common(6)))
    for p in s["fam_diff"][:5]:
        print("  family differs %s: translation %s/%d, product %s/%d" % (p, a[p][0], a[p][1], b[p][0], b[p][1]))
    for p in s["len_diff"][:5]:
        print("  length differs %s: translation %s/%d, product %s/%d" % (p, a[p][0], a[p][1], b[p][0], b[p][1]))
    for p in s["only_a"][:5]:
        print("  only translation %s: %s/%d" % (p, a[p][0], a[p][1]))
    for p in s["only_b"][:5]:
        print("  only product %s: %s/%d" % (p, b[p][0], b[p][1]))
    n = names(a, a_order, b, b_order)
    print("NAMES (set of strings): translation %d name records resolved, %d unresolved, %d distinct; product %d resolved, %d unresolved, %d distinct; "
          "in both %d; only translation %d; only product %d"
          % (n["ra"], n["ua"], n["da"], n["rb"], n["ub"], n["db"], n["both"], len(n["only_a"]), len(n["only_b"])))
    print("  first five only translation: %s" % n["only_a"][:5])
    print("  first five only product: %s" % n["only_b"][:5])
    structure_equal = not (s["only_a"] or s["only_b"] or s["fam_diff"] or s["len_diff"])
    names_equal = not (n["only_a"] or n["only_b"] or n["ua"] or n["ub"])
    print("VERDICT structure %s; names %s" % ("EQUAL" if structure_equal else "DIFFERENT", "EQUAL" if names_equal else "DIFFERENT"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
