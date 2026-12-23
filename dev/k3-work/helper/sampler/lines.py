#!/usr/bin/env python3
"""lines.py (helper, 23 December 2026): the samples of one function, by the line of the C their program counter stands on.

usage: lines.py BINARY SAMPLES FUNCTION_SUBSTRING [TOP]

SAMPLES is the file of sampler.c (records of four little-endian 64-bit addresses: the program counter first, then the three
return addresses). A sample belongs to the function whose text name contains FUNCTION_SUBSTRING (names from `nm -n`, as in
analyze.py). The line is found with addr2line on the program counter itself (not a return address) of the -g build (build.sh).
Output: the samples of the function, their share of all samples, and the lines with the most samples.
"""
import bisect
import collections
import struct
import subprocess
import sys


def load_symbols(binary):
    out = subprocess.run(["nm", "-n", binary], capture_output=True, text=True, check=True).stdout
    syms = []
    for line in out.splitlines():
        parts = line.split()
        if len(parts) == 3 and parts[1] in ("t", "T"):
            syms.append((int(parts[0], 16), parts[2]))
    if not syms:
        sys.exit("no text symbols in %s: build it with -g (build.sh)" % binary)
    return syms


def main():
    binary, samples, target = sys.argv[1], sys.argv[2], sys.argv[3]
    top = int(sys.argv[4]) if len(sys.argv) > 4 else 30
    syms = load_symbols(binary)
    addrs = [a for a, _ in syms]
    lo, hi = addrs[0], addrs[-1]

    def name(pc):
        if pc < lo or pc > hi:
            return "outside the binary"
        return syms[bisect.bisect_right(addrs, pc) - 1][1]

    with open(samples, "rb") as f:
        data = f.read()
    count = len(data) // 32
    pcs = struct.unpack("<%dQ" % (4 * count), data[:32 * count])[0::4]
    total = len(pcs)
    inside = [pc for pc in pcs if pc and target in name(pc)]
    uniq = sorted(set(inside))
    if not uniq:
        sys.exit("no sample in a function named like %s" % target)
    text = "\n".join("0x%x" % a for a in uniq) + "\n"
    out = subprocess.run(["addr2line", "-e", binary], input=text, capture_output=True, text=True, check=True).stdout.splitlines()
    where = {a: out[i].split("/")[-1] for i, a in enumerate(uniq)}
    per = collections.Counter(where[pc] for pc in inside)
    print("samples in functions named like %s: %d of %d (%.2f %%)" % (target, len(inside), total, 100.0 * len(inside) / total))
    print("%8s %8s  %s" % ("samples", "share", "line (file:line of the C)"))
    for loc, n in per.most_common(top):
        print("%8d %7.2f%%  %s" % (n, 100.0 * n / total, loc))


if __name__ == "__main__":
    main()
