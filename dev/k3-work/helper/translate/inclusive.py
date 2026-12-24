#!/usr/bin/env python3
"""inclusive.py (helper, 24 December 2026): the own and the inclusive share of named functions in a sampler profile of the sampler.c
samples (the program counter and three return addresses per sample). The own share is the samples whose program counter is in the
function; the inclusive share counts a sample once for a function that is the program counter or one of the three return addresses,
so it covers the function and its callers and callees up to the depth of the chain: a floor for a deep chain, never more than the truth.
usage: inclusive.py BINARY SAMPLES NAME [NAME ...]
NAME is the function without its `l_` prefix and its hash, e.g. Printer_arena_place_field or Graph_cell_asked_fill (the names of the
symbols of the -g build).
"""
import bisect
import re
import struct
import subprocess
import sys


def short(name):
    name = re.sub(r"^l_", "", name)
    return re.sub(r"_[0-9a-f]{16}$", "", name)


def main():
    binary, samples = sys.argv[1], sys.argv[2]
    wanted = sys.argv[3:]
    out = subprocess.run(["nm", "-n", binary], capture_output=True, text=True, check=True).stdout
    syms = []
    for line in out.splitlines():
        parts = line.split()
        if len(parts) == 3 and parts[1] in ("t", "T"):
            syms.append((int(parts[0], 16), parts[2]))
    addrs = [a for a, _ in syms]
    lo, hi = addrs[0], addrs[-1]

    def name(pc):
        if pc == 0:
            return None
        if pc < lo or pc > hi:
            return "outside the binary"
        return syms[bisect.bisect_right(addrs, pc) - 1][1]

    import os
    depth = int(os.environ.get("SAMPLER_DEPTH", "4"))
    data = open(samples, "rb").read()
    count = len(data) // (8 * depth)
    values = struct.unpack("<%dQ" % (depth * count), data[:8 * depth * count])
    own = {w: 0 for w in wanted}
    inclusive = {w: 0 for w in wanted}
    total = 0
    for i in range(0, depth * count, depth):
        total += 1
        frames = [name(values[i + k]) for k in range(depth)]
        names = {short(f) for f in frames if f}
        if frames[0]:
            for w in wanted:
                if short(frames[0]) == w:
                    own[w] += 1
        for w in wanted:
            if w in names:
                inclusive[w] += 1
    print("samples: %d" % total)
    for w in wanted:
        print("%-45s own %6.2f%%   inclusive within three callers %6.2f%%" % (
            w, 100.0 * own[w] / max(total, 1), 100.0 * inclusive[w] / max(total, 1)))


if __name__ == "__main__":
    main()
