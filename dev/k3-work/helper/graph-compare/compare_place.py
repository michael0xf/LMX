# compare_place.py (helper, 29 December 2026; fifth's request for the so2 build: the translation from the sources against the product start, with the place).
# Inputs: the translation walk (tool_walk_place.gdb, WALK_ROOT_SKIP=system) and the product start walk (product_walk_place.gdb), both made by walk_place.py.
# Lines: path, family, length, via, text, sealed chunk, sealed offset, ordinary chunk, ordinary offset.
# 1. Structure by path, names left out: the translation's R.i (i >= system_end) is the product's R.(i - system_end); the family must agree on every common path;
#    the length is compared where the family is a count (structure, characters).
# 2. Names as a set of strings (the text of each name record; a name whose text is not resolved is counted apart).
# 3. Place, for the same structure paths, each chain apart (sealed = eternal_first, ordinary = first): the chunk number counted from the FIRST chunk in which the
#    graph lies in that chain (the least chunk number of that side's graph in that chain), and the offset (address - bytes of that chunk). A record is matched by
#    place when both sides hold it in the same chain with the same relative chunk number and the same offset.
import sys

COUNT_FAMILIES = ("structure", "characters")
CHAINS = ("sealed", "ordinary")
SLOT = {"sealed": 5, "ordinary": 7}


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
            p = line.rstrip("\n").split("\t")
            place = {}
            for chain in CHAINS:
                i = SLOT[chain]
                chunk = None if p[i] == "-" else int(p[i])
                offset = None if p[i + 1] == "-" else int(p[i + 1])
                place[chain] = (chunk, offset)
            rows[p[0]] = {"fam": p[1], "len": int(p[2]), "via": p[3], "text": p[4], "place": place}
            order.append(p[0])
    return rows, order, system_end


def shifted(rows, order, shift):
    out = {}
    out_order = []
    below = 0
    for p in order:
        r = rows[p]
        q = p
        if p == "R":
            r = dict(r)
            r["len"] = r["len"] - shift
        elif p.startswith("R."):
            parts = p.split(".")
            i = int(parts[1])
            if i < shift:
                below += 1
                continue
            parts[1] = str(i - shift)
            q = ".".join(parts)
        out[q] = r
        out_order.append(q)
    return out, out_order, below


def first_chunk(rows, order, chain):
    vals = [rows[p]["place"][chain][0] for p in order if rows[p]["place"][chain][0] is not None]
    return min(vals) if vals else 0


def chain_of(rec):
    if rec["place"]["sealed"][0] is not None:
        return "sealed"
    if rec["place"]["ordinary"][0] is not None:
        return "ordinary"
    return "none"


def structure(a, a_order, b, b_order):
    a_paths = [p for p in a_order if a[p]["fam"] != "name"]
    b_paths = [p for p in b_order if b[p]["fam"] != "name"]
    a_set = set(a_paths)
    b_set = set(b_paths)
    both = [p for p in a_paths if p in b_set]
    only_a = [p for p in a_paths if p not in b_set]
    only_b = [p for p in b_paths if p not in a_set]
    fam_diff = [p for p in both if a[p]["fam"] != b[p]["fam"]]
    same = [p for p in both if a[p]["fam"] == b[p]["fam"]]
    len_diff = [p for p in same if a[p]["fam"] in COUNT_FAMILIES and a[p]["len"] != b[p]["len"]]
    not_compared = sum(1 for p in same if a[p]["fam"] not in COUNT_FAMILIES)
    return {"a": len(a_paths), "b": len(b_paths), "both": both, "only_a": only_a, "only_b": only_b,
            "fam_diff": fam_diff, "len_diff": len_diff, "not_compared": not_compared}


def names(a, a_order, b, b_order):
    # The strings of the graph: the texts of the characters records (their bytes are read by walk_place.py). Name records (family name) keep no text
    # in this walk: their length points to a structure, their storage holds a small number, so they are counted apart, not compared as text.
    def texts(rows, order):
        ok = [rows[p]["text"] for p in order if rows[p]["fam"] == "characters" and rows[p]["via"] != "none"]
        bad = sum(1 for p in order if rows[p]["fam"] == "characters" and rows[p]["via"] == "none")
        return ok, bad
    ra, ua = texts(a, a_order)
    rb, ub = texts(b, b_order)
    sa = set(ra)
    sb = set(rb)
    return {"ra": len(ra), "ua": ua, "da": len(sa), "rb": len(rb), "ub": ub, "db": len(sb),
            "both": len(sa & sb), "only_a": sorted(sa - sb), "only_b": sorted(sb - sa)}


def place(a, b, common, chain, fa, fb):
    both = 0
    matched = 0
    diffs = []
    only_a = 0
    only_b = 0
    for p in common:
        pa = a[p]["place"][chain]
        pb = b[p]["place"][chain]
        ta = None if pa[0] is None else (pa[0] - fa, pa[1])
        tb = None if pb[0] is None else (pb[0] - fb, pb[1])
        if ta is not None and tb is not None:
            both += 1
            if ta == tb:
                matched += 1
            else:
                diffs.append((p, ta, tb))
        elif ta is not None:
            only_a += 1
        elif tb is not None:
            only_b += 1
    return both, matched, diffs, only_a, only_b


def main():
    a_raw, a_order_raw, system_end = load(sys.argv[1])
    b_raw, b_order_raw, _ = load(sys.argv[2])
    if system_end is None:
        print("no system_end in the translation walk summary")
        return 2
    shift = int(sys.argv[3]) if len(sys.argv) > 3 else system_end
    a, a_order, below = shifted(a_raw, a_order_raw, shift)
    b, b_order, _ = shifted(b_raw, b_order_raw, 0)
    print("root: translation program part %d (shift %d, system children below the shift %d); product %d"
          % (a["R"]["len"], shift, below, b["R"]["len"]))
    s = structure(a, a_order, b, b_order)
    print("STRUCTURE (paths, names left out): translation %d, product %d; in both %d; only translation %d; only product %d; family differs %d; "
          "length differs (structure, characters) %d; same family, length not compared %d"
          % (s["a"], s["b"], len(s["both"]), len(s["only_a"]), len(s["only_b"]), len(s["fam_diff"]), len(s["len_diff"]), s["not_compared"]))
    for p in s["fam_diff"][:5]:
        print("  family differs %s: translation %s/%d, product %s/%d" % (p, a[p]["fam"], a[p]["len"], b[p]["fam"], b[p]["len"]))
    for p in s["len_diff"][:5]:
        print("  length differs %s: translation %s/%d, product %s/%d" % (p, a[p]["fam"], a[p]["len"], b[p]["fam"], b[p]["len"]))
    for p in s["only_a"][:5]:
        print("  only translation %s: %s/%d" % (p, a[p]["fam"], a[p]["len"]))
    for p in s["only_b"][:5]:
        print("  only product %s: %s/%d" % (p, b[p]["fam"], b[p]["len"]))
    n = names(a, a_order, b, b_order)
    print("NAMES (set of strings): translation %d name records resolved, %d unresolved, %d distinct; product %d resolved, %d unresolved, %d distinct; "
          "in both %d; only translation %d; only product %d"
          % (n["ra"], n["ua"], n["da"], n["rb"], n["ub"], n["db"], n["both"], len(n["only_a"]), len(n["only_b"])))
    print("  first five only translation: %s" % n["only_a"][:5])
    print("  first five only product: %s" % n["only_b"][:5])
    fa = {c: first_chunk(a, a_order, c) for c in CHAINS}
    fb = {c: first_chunk(b, b_order, c) for c in CHAINS}
    print("first chunk of the graph: translation sealed %d, ordinary %d; product sealed %d, ordinary %d"
          % (fa["sealed"], fa["ordinary"], fb["sealed"], fb["ordinary"]))
    chain_differs = sum(1 for p in s["both"] if chain_of(a[p]) != chain_of(b[p]))
    print("PLACE (same structure paths; chunk counted from the first chunk of the graph in that chain; offset = address - bytes): "
          "the chain of the record differs on %d paths" % chain_differs)
    all_matched = True
    for chain in CHAINS:
        both, matched, diffs, only_a, only_b = place(a, b, s["both"], chain, fa[chain], fb[chain])
        if diffs or only_a or only_b:
            all_matched = False
        print("  %s chain: placed on both %d, matched by place %d, not matched %d, only translation %d, only product %d"
              % (chain, both, matched, len(diffs), only_a, only_b))
        for p, ta, tb in diffs[:5]:
            print("    not matched %s: translation chunk %d offset %d, product chunk %d offset %d" % (p, ta[0], ta[1], tb[0], tb[1]))
    structure_equal = not (s["only_a"] or s["only_b"] or s["fam_diff"] or s["len_diff"])
    names_equal = not (n["only_a"] or n["only_b"] or n["ua"] or n["ub"])
    print("VERDICT structure %s; names %s; place %s"
          % ("EQUAL" if structure_equal else "DIFFERENT", "EQUAL" if names_equal else "DIFFERENT", "MATCHED" if all_matched else "NOT MATCHED"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
