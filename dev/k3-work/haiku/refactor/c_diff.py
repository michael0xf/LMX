# c_diff.py BASE_C VAR_C (haiku, 24 December 2026): the C functions that differ between two products' C files. The changed lines of each side are
# mapped to the enclosing C function (the last function header above them); prints the number of changed lines and the names of the functions.
import re, subprocess, sys
base, var = sys.argv[1], sys.argv[2]
hunks = subprocess.run(["diff", base, var], capture_output=True, text=True).stdout.split("\n")
head = re.compile(r'^(\d+)(?:,(\d+))?([acd])(\d+)(?:,(\d+))?$')
fn_def = re.compile(r'^(static [^(;]*?\b(l_[A-Za-z0-9_]+))\s*\(')
def starts_of(path):
    s = []
    with open(path, encoding="utf-8", errors="replace") as f:
        for i, line in enumerate(f, 1):
            m = fn_def.match(line)
            if m and not line.rstrip().endswith(";"):
                s.append((i, m.group(2)))
    return s
import bisect
bs, vs = starts_of(base), starts_of(var)
bkeys = [i for i, _ in bs]; vkeys = [i for i, _ in vs]
def owner(keys, items, line):
    k = bisect.bisect_right(keys, line) - 1
    return items[k][1] if k >= 0 else "(before the first function)"
bfn, vfn, nb, nv = {}, {}, 0, 0
for h in hunks:
    m = head.match(h)
    if not m:
        continue
    a1, a2, kind, b1, b2 = m.group(1), m.group(2), m.group(3), m.group(4), m.group(5)
    if kind in "cd":
        lo, hi = int(a1), int(a1) + (int(a2) - int(a1) if a2 else 0)
        for ln in range(lo, hi + 1):
            nb += 1
            fn = owner(bkeys, bs, ln); bfn[fn] = bfn.get(fn, 0) + 1
    if kind in "ca":
        lo, hi = int(b1), int(b1) + (int(b2) - int(b1) if b2 else 0)
        for ln in range(lo, hi + 1):
            nv += 1
            fn = owner(vkeys, vs, ln); vfn[fn] = vfn.get(fn, 0) + 1
print("changed lines: base %d, variant %d" % (nb, nv))
print("functions with changed lines in the base:", len(bfn))
for k in sorted(bfn, key=lambda x: -bfn[x]):
    print("  base %5d  %s" % (bfn[k], k))
print("functions with changed lines in the variant:", len(vfn))
for k in sorted(vfn, key=lambda x: -vfn[x]):
    print("  var  %5d  %s" % (vfn[k], k))
