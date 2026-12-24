#!/usr/bin/env python3
"""analyze.py (helper, 22 December 2026): names the samples of sampler.c.

usage: analyze.py BINARY SAMPLES [TOP]

SAMPLES is the binary file of sampler.c: records of four little-endian 64-bit addresses (the program counter, then three
return addresses of the frame chain; 0 where the chain stops). The names come from `nm -n` of BINARY (the -g build of the
tool's C). A sample's function is the nearest symbol at or below its address; an address outside the range of the binary's
own text (libc, the loader) is named "outside the binary". Output: the share of the self time of the first TOP functions,
then for the first three of them the immediate callers and the callers of the callers (two levels).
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


def sample_depth():
    """the frames of one sample: 4 (the program counter and three return addresses) unless SAMPLER_DEPTH says the build of sampler.c
    was made with another DEPTH (build.sh takes it from the same variable)"""
    import os
    return int(os.environ.get("SAMPLER_DEPTH", "4"))


def read_samples(path):
    depth = sample_depth()
    with open(path, "rb") as f:
        data = f.read()
    size = 8 * depth
    count = len(data) // size
    values = struct.unpack("<%dQ" % (depth * count), data[:size * count])
    return [values[i:i + depth] for i in range(0, depth * count, depth)]


def main():
    binary, samples = sys.argv[1], sys.argv[2]
    top = int(sys.argv[3]) if len(sys.argv) > 3 else 20
    syms = load_symbols(binary)
    addrs = [a for a, _ in syms]
    lo, hi = addrs[0], addrs[-1]

    def name(pc):
        if pc == 0:
            return None
        if pc < lo or pc > hi:
            return "outside the binary"
        return syms[bisect.bisect_right(addrs, pc) - 1][1]

    rows = read_samples(samples)
    total = len(rows)
    self_count = collections.Counter()
    callers = collections.defaultdict(collections.Counter)
    chains = collections.defaultdict(collections.Counter)
    for frames in rows:
        me = name(frames[0])
        self_count[me] += 1
        first = name(frames[1]) if len(frames) > 1 else None
        second = name(frames[2]) if len(frames) > 2 else None
        callers[me][first] += 1
        chains[me][(first, second)] += 1

    print("samples: %d (every share below is of these samples)" % total)
    print("%4s %7s %8s  %s" % ("rank", "share", "samples", "function"))
    ranked = self_count.most_common(top)
    for rank, (fn, n) in enumerate(ranked, 1):
        print("%4d %6.2f%% %8d  %s" % (rank, 100.0 * n / total, n, fn))
    for fn, _ in ranked[:3]:
        print()
        print("callers of %s:" % fn)
        for caller, n in callers[fn].most_common(3):
            print("   %6.2f%%  %s" % (100.0 * n / self_count[fn], caller))
        print("   two levels:")
        for (a, b), n in chains[fn].most_common(3):
            print("   %6.2f%%  %s <- %s" % (100.0 * n / self_count[fn], a, b))


if __name__ == "__main__":
    main()
