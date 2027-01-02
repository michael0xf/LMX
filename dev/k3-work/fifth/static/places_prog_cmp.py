# places_prog_cmp.py TRANSLATION START: how far the places of a program's graph differ (the two files of apply_places_prog.py). Prints the count of records of each, the
# count of paths that agree (depth and index, structure or not, null or not), of records at the same offset from the first record of the program, the chunks in which
# they lie (sealed or ordinary) and the first differing record. Exit 0 where every record agrees in all, else 1.
import sys


def read(path):
    records, chunks, meta, stack = [], [], {}, []
    for line in open(path, encoding="utf-8"):
        w = line.split()
        if not w:
            continue
        if w[0] == "chunk":
            chunks.append((w[1], int(w[2]), int(w[3])))
        elif w[0] == "from":
            meta = {"from": int(w[1]), "length": int(w[3]), "base": int(w[5])}
        else:
            depth, index = int(w[0]), int(w[1])
            del stack[depth - 1:]
            stack.append(index)
            if w[2] == "none":
                records.append((tuple(stack), None, None))
            else:
                records.append((tuple(stack), int(w[2]), int(w[3])))
    return records, chunks, meta


def where(chunks, address):
    for n, (kind, base, capacity) in enumerate(chunks):
        if base <= address < base + capacity:
            return kind, n, address - base
    return "outside", -1, 0


a, ac, am = read(sys.argv[1])
b, bc, bm = read(sys.argv[2])
print("records: translation %d (from item %s of %s), start %d (from item %s of %s)" % (len(a), am.get("from"), am.get("length"), len(b), bm.get("from"), bm.get("length")))
paths = sum(1 for x, y in zip(a, b) if x[0] == y[0] and x[2] == y[2])
print("paths that agree (same place in the graph, same structure or not): %d" % paths)
first_a = next((r[1] for r in a if r[1] is not None), 0)
first_b = next((r[1] for r in b if r[1] is not None), 0)
same, kinds_a, kinds_b, differs = 0, {}, {}, None
for n, (x, y) in enumerate(zip(a, b)):
    if x[1] is None or y[1] is None:
        equal = x[0] == y[0] and x[1] is None and y[1] is None
    else:
        kinds_a[where(ac, x[1])[0]] = kinds_a.get(where(ac, x[1])[0], 0) + 1
        kinds_b[where(bc, y[1])[0]] = kinds_b.get(where(bc, y[1])[0], 0) + 1
        equal = x[0] == y[0] and x[1] - first_a == y[1] - first_b
    if equal:
        same += 1
    elif differs is None:
        differs = (n, x, y)
print("records at the same offset from the first record of the program: %d of %d" % (same, max(len(a), len(b))))
print("chunks of the records: translation %s, start %s" % (kinds_a, kinds_b))
for name, chunks, first in (("translation", ac, first_a), ("start", bc, first_b)):
    kind, n, off = where(chunks, first)
    print("the first record of the program in the %s: a %s chunk, at offset %d" % (name, kind, off))
if differs is not None:
    n, x, y = differs
    print("the first difference: record %d, path %s / %s, offset from first %s / %s" % (n, x[0], y[0], None if x[1] is None else x[1] - first_a, None if y[1] is None else y[1] - first_b))
sys.exit(0 if differs is None and len(a) == len(b) else 1)
