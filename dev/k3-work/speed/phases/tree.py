# a call tree from perf script's chains: each node with its share of all samples; repeats of a name in a chain are taken once, from the root
import sys, re, collections
paths = collections.Counter(); n = 0; stack = []
def flush():
    global n
    if not stack: return
    n += 1; seen = []
    for f in reversed(stack):
        if f in seen: continue
        seen.append(f)
    for i in range(1, len(seen) + 1): paths[tuple(seen[:i])] += 1
for l in open(sys.argv[1]):
    if l[:1] in " \t":
        p = l.split()
        if len(p) > 1:
            f = re.sub(r"(_[0-9a-f]{16})?(\+0x[0-9a-f]+)?$", "", p[1])
            if f.startswith("l_"): stack.append(f[2:])
    else: flush(); stack = []
flush()
def show(pref, depth):
    kids = sorted(((c, k) for k, c in paths.items() if len(k) == len(pref) + 1 and k[:len(pref)] == pref), reverse=True)
    for c, k in kids:
        if c * 100 / n >= float(sys.argv[2]):
            print("%s%5.1f %s" % ("  " * depth, c * 100 / n, k[-1][:80]))
            if depth < int(sys.argv[3]): show(k, depth + 1)
print("samples", n); show((), 0)
