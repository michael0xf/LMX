# analyze_diff.py (helper, 29 December 2026): a breakdown of the comparison made by compare_graphs.py (the program part of the translation, shifted by
# system_end, against the product start). It counts the common paths by the family pair, and the common paths of one family by whether their length agrees;
# it lists the paths on one side only by family. Read only: it reads the two walk files in the scratch folder of graph_cmp.sh.
import collections
import sys

sys.path.insert(0, "/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/graph-compare")
import compare_graphs as cg

TOOL = sys.argv[1]
PRODUCT = sys.argv[2]
a_raw, a_order_raw, system_end = cg.load(TOOL)
b, b_order, _ = cg.load(PRODUCT)
a, a_order, dropped = cg.shifted(a_raw, a_order_raw, system_end)

common = [p for p in a_order if p in b]
pair_counts = collections.Counter()
same_family_length = collections.Counter()
same_family_length_differs = collections.Counter()
examples = {}
for p in common:
    fa, la = a[p]
    fb, lb = b[p]
    if fa != fb:
        pair_counts[(fa, fb)] += 1
    else:
        if la == lb:
            same_family_length[fa] += 1
        else:
            same_family_length_differs[fa] += 1
            examples.setdefault(fa, (p, la, lb))

print("common paths: %d; family differs: %d; family same and length same: %d; family same and length differs: %d"
      % (len(common), sum(pair_counts.values()), sum(same_family_length.values()), sum(same_family_length_differs.values())))
print("top family pairs where the family differs:")
for (fa, fb), n in pair_counts.most_common(8):
    print("  translation %s, product %s: %d" % (fa, fb, n))
print("families where the family agrees but the length differs (count, and one example path with both lengths):")
for fam, n in same_family_length_differs.most_common(8):
    p, la, lb = examples[fam]
    print("  %s: %d; e.g. %s translation %d product %d" % (fam, n, p, la, lb))
print("families where the length agrees (count):")
for fam, n in same_family_length.most_common(8):
    print("  %s: %d" % (fam, n))
only_b = [p for p in b_order if p not in a]
only_a = [p for p in a_order if p not in b]
print("only in product, by family (count):", dict(collections.Counter(b[p][0] for p in only_b).most_common(6)))
print("only in translation, by family (count):", dict(collections.Counter(a[p][0] for p in only_a).most_common(6)))
print("first five only-in-product paths:", [(p, b[p]) for p in only_b[:5]])
print("first five only-in-translation paths:", [(p, a[p]) for p in only_a[:5]])
