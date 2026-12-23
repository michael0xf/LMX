#!/usr/bin/env python3
"""deep_profile.py (helper, 23 December 2026): the table of the heaviest functions of a sampled run, with the counts of a
counting build (instrument_counts.py): self %, inclusive %, number of calls, and calls per cell.

usage: deep_profile.py BINARY SAMPLES COUNTS DEPTH [TOP]

SAMPLES: records of DEPTH 64-bit addresses (sampler_deep.c: the program counter, then DEPTH-1 return addresses).
self %: the samples whose program counter is in the function. inclusive %: the samples whose stack (any of the DEPTH
addresses) has the function, once per sample. A deep stack that is longer than DEPTH is cut: inclusive is a floor.
COUNTS: the file written by the counting build (`cells N`, then `calls name` per function).
calls per cell: the calls divided by the distinct cells the cell read was given in the run (cells N).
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
    return syms


def main():
    binary, samples, counts_path, depth = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
    top = int(sys.argv[5]) if len(sys.argv) > 5 else 10
    syms = load_symbols(binary)
    addrs = [a for a, _ in syms]
    lo, hi = addrs[0], addrs[-1]

    def name(pc):
        if pc == 0 or pc < lo or pc > hi:
            return None
        return syms[bisect.bisect_right(addrs, pc) - 1][1]

    data = open(samples, "rb").read()
    rec = 8 * depth
    count = len(data) // rec
    fmt = "<%dQ" % (depth * count)
    values = struct.unpack(fmt, data[:rec * count])
    self_c = collections.Counter()
    incl_c = collections.Counter()
    for r in range(count):
        base = r * depth
        names = [name(values[base + k]) for k in range(depth)]
        if names[0]:
            self_c[names[0]] += 1
        for n in set(x for x in names if x):
            incl_c[n] += 1
    calls = {}
    cells = None
    for line in open(counts_path, encoding="utf-8"):
        parts = line.split(None, 1)
        if parts[0] == "cells":
            cells = int(parts[1])
        elif len(parts) == 2:
            calls[parts[1].strip()] = int(parts[0])
    print("samples %d (depth %d); cells read (distinct cell addresses given to Graph_cell_asked_fill): %s" % (
        count, depth, cells))
    print("rank  self%%  incl%%   calls   calls/cell  function")
    for rank, (fn, n) in enumerate(self_c.most_common(top), 1):
        c = calls.get(fn, 0)
        per = (c / cells) if cells else 0.0
        print("%4d %6.2f %6.2f %9d %10.2f  %s" % (rank, 100.0 * n / count, 100.0 * incl_c[fn] / count, c, per, fn))
    print("inclusive of the occurrence and of the cell read, for reference:")
    for fn in sorted(incl_c, key=lambda k: -incl_c[k]):
        if "occurre" in fn or "cell_asked_fill" in fn or "Walk_state_holder_name" in fn:
            print("   %6.2f%% incl  %6.2f%% self  %9d calls  %s" % (
                100.0 * incl_c[fn] / count, 100.0 * self_c[fn] / count, calls.get(fn, 0), fn))


if __name__ == "__main__":
    main()
