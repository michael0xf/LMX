#!/usr/bin/env python3
"""chaincount.py (helper, 23 December 2026): the share of the samples whose four frames (the program counter and the
three return addresses) include a function named by one of the regular expressions. A sample counts once per regex.

usage: chaincount.py BINARY SAMPLES REGEX [REGEX ...]
"""
import bisect
import re
import struct
import subprocess
import sys


def main():
    binary, samples = sys.argv[1], sys.argv[2]
    regexes = [re.compile(r) for r in sys.argv[3:]]
    out = subprocess.run(["nm", "-n", binary], capture_output=True, text=True, check=True).stdout
    syms = [(int(p[0], 16), p[2]) for p in (l.split() for l in out.splitlines()) if len(p) == 3 and p[1] in ("t", "T")]
    addrs = [a for a, _ in syms]

    def sym(pc):
        if pc == 0 or pc < addrs[0] or pc > addrs[-1]:
            return ""
        return syms[bisect.bisect_right(addrs, pc) - 1][1]

    data = open(samples, "rb").read()
    n = len(data) // 32
    vals = struct.unpack("<%dQ" % (4 * n), data[:32 * n])
    hits = [0] * len(regexes)
    for i in range(0, 4 * n, 4):
        names = [sym(vals[i + k]) for k in range(4)]
        for j, rx in enumerate(regexes):
            if any(rx.search(s) for s in names if s):
                hits[j] += 1
    print("samples: %d" % n)
    for rx, h in zip(sys.argv[3:], hits):
        print("%6.2f%%  %5d  %s" % (100.0 * h / n, h, rx))


if __name__ == "__main__":
    main()
