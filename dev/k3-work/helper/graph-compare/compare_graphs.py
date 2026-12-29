# compare_graphs.py (helper, 29 December 2026): compares two walks of one text (walk_all.py output): the one at translation (first argument) and the one at the
# product start (second argument). A line is path, family name, length.
# Shift: the translation's root holds the system cells first (R.0 .. R.(system_end-1), system_end read from the summary line of the translation walk), then the
# program's cells; the product's root holds the program's cells only (lmx.c: the product start sets arena->system_end = 758, the same number). So the translation's
# R.i with i >= system_end is compared with the product's R.(i - system_end); records under R.i with i < system_end are counted apart; the translation's root length
# is reduced by system_end. An explicit shift may be given as a third argument (default: the translation's system_end).
# Summary: paths of each side, the paths in both, the paths on one side only, the common ones that differ (family name or length), then the first five differences
# in the order of the translation walk (a path missing in the product is 'absent'). Nothing here is about chunks or offsets.
import sys


def load(path):
    rows = {}
    order = []
    system_end = 0
    with open(path) as f:
        for line in f:
            if line.startswith("#"):
                if "system_end" in line:
                    system_end = int(line.split("system_end")[1].split(",")[0].split()[0])
                continue
            p, name, length = line.rstrip("\n").split("\t")
            rows[p] = (name, int(length))
            order.append(p)
    return rows, order, system_end


def shifted(rows, order, shift):
    out = {}
    out_order = []
    dropped = 0
    for p in order:
        name, length = rows[p]
        q = p
        if shift and p == "R":
            length = length - shift
        elif shift and p.startswith("R."):
            parts = p.split(".")
            i = int(parts[1])
            if i < shift:
                dropped += 1
                continue
            parts[1] = str(i - shift)
            q = ".".join(parts)
        out[q] = (name, length)
        out_order.append(q)
    return out, out_order, dropped


def main():
    a_raw, a_order_raw, a_system_end = load(sys.argv[1])
    b, b_order, _ = load(sys.argv[2])
    shift = int(sys.argv[3]) if len(sys.argv) > 3 else a_system_end
    a, a_order, dropped = shifted(a_raw, a_order_raw, shift)
    both = [p for p in a_order if p in b]
    only_a = [p for p in a_order if p not in b]
    only_b = [p for p in b_order if p not in a]
    diff = [p for p in both if a[p] != b[p]]
    print("shift %d (translation system cells dropped: %d records); translation %d paths, product %d paths; in both %d; only in translation %d; "
          "only in product %d; differing (family or length) %d" % (shift, dropped, len(a_order), len(b_order), len(both), len(only_a), len(only_b), len(diff)))
    shown = 0
    for p in a_order:
        if shown >= 5:
            break
        if p not in b:
            print("first difference %d: %s absent in product (translation: %s, length %d)" % (shown + 1, p, a[p][0], a[p][1]))
            shown += 1
        elif a[p] != b[p]:
            print("first difference %d: %s translation %s/%d, product %s/%d" % (shown + 1, p, a[p][0], a[p][1], b[p][0], b[p][1]))
            shown += 1
    for p in only_b:
        if shown >= 5:
            break
        print("first difference %d: %s absent in translation (product: %s, length %d)" % (shown + 1, p, b[p][0], b[p][1]))
        shown += 1


if __name__ == "__main__":
    main()
