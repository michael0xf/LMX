"""The union of the parts: the walked cells read (by walk position), and the objects read that are no walked cell, by what stands
at their start. A part's own objects belong to no other part, so their counts add."""
import collections
import glob
import json
import sys

folder = sys.argv[1]
parts = sorted(glob.glob(folder + "/*.json"), key=lambda p: int(p.rsplit("/", 1)[1][:-5]))
shape, touched, kinds, cells = None, set(), collections.Counter(), set()
touches = 0
for path in parts:
    one = json.load(open(path))
    cells.add(one["cells"])
    touched.update(one["touched"])
    kinds.update(one["kinds"])
    touches += one["touches"]
    if one["shape"]:
        shape = one["shape"]
print("parts %d; walked cells %s; objects read (all parts): %d" % (len(parts), sorted(cells), touches))
print("objects read by what stands at their start:")
for name, number in kinds.most_common():
    print("   %8d  %s" % (number, name))
structures = [i for i in touched if shape[i][0] == 0]
leaves = [i for i in touched if shape[i][0] == 1]
print("walked cells read (their record or storage): %d of %d; Structures %d of %d, leaves %d of %d" % (
    len(touched), len(shape), len(structures), sum(1 for c in shape if c[0] == 0), len(leaves), sum(1 for c in shape if c[0] == 1)))
printable = lambda s: s if s.isprintable() else "?"
print("names of the walked Structures read:", collections.Counter(printable(shape[i][2]) for i in structures).most_common(25))
print("names of the walked leaves read:", collections.Counter(printable(shape[i][2]) for i in leaves).most_common(12))
json.dump(sorted(touched), open(folder + "/union.touched", "w"))
