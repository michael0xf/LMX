#!/usr/bin/env python3
"""callers.py (helper, 23 December 2026): for the samples whose program counter is in the functions named by the given
regular expressions, the two nearest callers of each sampled call (from the sampler's four addresses), counted.

usage: callers.py BINARY SAMPLES REGEX [REGEX ...]
"""
import bisect
import collections
import re
import struct
import subprocess
import sys


def main():
    binary, samples = sys.argv[1], sys.argv[2]
    targets = sys.argv[3:]
    out = subprocess.run(["nm", "-n", binary], capture_output=True, text=True, check=True).stdout
    syms = [(int(p[0], 16), p[2]) for p in (l.split() for l in out.splitlines()) if len(p) == 3 and p[1] in ("t", "T")]
    addrs = [a for a, _ in syms]

    def sym(pc):
        if pc == 0 or pc < addrs[0] or pc > addrs[-1]:
            return None
        return syms[bisect.bisect_right(addrs, pc) - 1][1]

    data = open(samples, "rb").read()
    n = len(data) // 32
    vals = struct.unpack("<%dQ" % (4 * n), data[:32 * n])
    for t in targets:
        c = collections.Counter()
        for i in range(0, 4 * n, 4):
            s = sym(vals[i])
            if s and re.search(t, s):
                callers = [sym(vals[i + k]) or "none" for k in (1, 2, 3)]
                c[callers[0] + "  <-  " + callers[1]] += 1
        print("== %s: %d samples as pc" % (t, sum(c.values())))
        for k, v in c.most_common(5):
            print("   %5d  %s" % (v, k[:150]))


if __name__ == "__main__":
    main()
