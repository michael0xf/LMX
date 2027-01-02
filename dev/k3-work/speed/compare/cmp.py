import sys, collections
inst = collections.OrderedDict()
for l in open(sys.argv[1], errors="replace"):
    w = l.split()
    if w[:1] == ["INST"]: inst[w[1]] = {"": (w[3], w[5])}
    elif w[:1] == ["REC"] and w[1] in inst: inst[w[1]][w[2]] = (int(w[3]), w[4])
print("instances:", len(inst))
keys = list(inst)
for k in keys: print(" ", k, "records", len(inst[k]) - 1, "len/storage", inst[k][""])
for a in keys[1:]:
    A, B = inst[keys[0]], inst[a]
    com = [p for p in A if p and p in B]; eq = [p for p in com if A[p][0] == B[p][0]]
    bad = [p for p in com if A[p][0] != B[p][0]]
    print("first vs", a, ": equal", len(eq), "of", len(com), ("first differing %s: %s / %s" % (bad[0], A[bad[0]][0], B[bad[0]][0])) if bad else "")
# every record side by side: offset and the gap to the record before, per instance; the address of each instance modulo 16
print("instance mod 16:", [int(k, 16) % 16 for k in keys])
paths = sorted((p for p in inst[keys[0]] if p), key=lambda p: inst[keys[0]][p][0])
print("path".ljust(14), "".join(k[-5:].rjust(13) for k in keys))
prev = {k: 0 for k in keys}
for p in paths:
    row = ""
    for k in keys:
        if p in inst[k]:
            o = inst[k][p][0]; row += ("%d(+%d)" % (o, o - prev[k])).rjust(13); prev[k] = o
        else: row += "-".rjust(13)
    print(p.ljust(14), row)
