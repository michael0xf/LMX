#!/usr/bin/env python3
"""calls_diff.py (speed): two count files of calls.sh (KEEP=), the functions whose calls differ most. usage: calls_diff.py A B"""
import re
import sys


def read(p):
    out = {}
    for line in open(p).read().split("\n")[1:]:
        q = line.split()
        if len(q) == 2:
            n = re.sub(r"_[0-9a-f]{16}$", "", q[1])
            n = n[2:] if n.startswith("l_") else n
            out[n] = out.get(n, 0) + int(q[0])
    return out


a, b = read(sys.argv[1]), read(sys.argv[2])
d = {n: b.get(n, 0) - a.get(n, 0) for n in set(a) | set(b)}
print("total %+d" % sum(d.values()))
for n in sorted(d, key=lambda n: -d[n])[:24]:
    print("%+11d  %10d -> %10d  %s" % (d[n], a.get(n, 0), b.get(n, 0), n[:90]))
print("-- the most dropped")
for n in sorted(d, key=lambda n: d[n])[:8]:
    print("%+11d  %10d -> %10d  %s" % (d[n], a.get(n, 0), b.get(n, 0), n[:90]))
