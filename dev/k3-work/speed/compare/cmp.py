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
