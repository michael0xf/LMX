#!/usr/bin/env python3
"""address-callers.py (helper, 24 December 2026): the callers of the address table in a sampler profile, by name.

The address table is the functions of the names module whose name has `address` (the lookups, their rows and probes, the holds, the
hash, the binding and the widening). The entry is Names_arena_slot_lookup, which the walk and the graph call with a slot. For each sample
whose program counter is in the table, the frames of the chain are read in order (the program counter, then the return addresses,
SAMPLER_DEPTH of them in all; 4 by default, 12 in a build with DEPTH 12): the frames that are the table or the entry are skipped, and
the first other frame is the caller that the table is reached by. A chain that ends inside the table, or is deeper than the sample,
is counted as hidden. Output: the callers by their share of the table's own samples.

usage: SAMPLER_DEPTH=12 address-callers.py BINARY SAMPLES [TOP]
"""
import bisect
import collections
import os
import re
import struct
import subprocess
import sys

ENTRY = "Names_arena_slot_lookup"


def short(name):
    name = re.sub(r"^l_", "", name)
    return re.sub(r"_[0-9a-f]{16}$", "", name)


def main():
    binary, samples = sys.argv[1], sys.argv[2]
    top = int(sys.argv[3]) if len(sys.argv) > 3 else 12
    depth = int(os.environ.get("SAMPLER_DEPTH", "4"))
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
        return short(syms[bisect.bisect_right(addrs, pc) - 1][1])

    data = open(samples, "rb").read()
    count = len(data) // (8 * depth)
    values = struct.unpack("<%dQ" % (depth * count), data[:8 * depth * count])
    total = count
    table_own = 0
    callers = collections.Counter()
    direct = collections.Counter()
    hidden = 0
    ended = 0
    for i in range(0, depth * count, depth):
        frames = [name(values[i + k]) for k in range(depth)]
        if frames[0] is None or "address" not in frames[0] or frames[0] == ENTRY:
            continue
        table_own += 1
        k = 1
        while k < depth and frames[k] is not None and ("address" in frames[k] or frames[k] == ENTRY):
            k += 1
        if k < depth and frames[k] is not None:
            callers[frames[k]] += 1
        elif k < depth and frames[k] is None:
            ended += 1
        else:
            hidden += 1
        if frames[1] is not None and "address" not in frames[1]:
            direct[frames[1]] += 1
    print("samples: %d at depth %d" % (total, depth))
    print("the address table's own samples: %d (%.2f%%)" % (table_own, 100.0 * table_own / max(total, 1)))
    print("the table is reached by (first frame that is neither the table nor the entry), the share of the table's samples:")
    for caller, n in callers.most_common(top):
        print("  %6.2f%%  %8d  %s" % (100.0 * n / max(table_own, 1), n, caller))
    print("  %6.2f%%  %8d  (the chain ends in the table or in libc: no caller)" % (100.0 * ended / max(table_own, 1), ended))
    print("  %6.2f%%  %8d  (the chain is deeper than the sample: hidden)" % (100.0 * hidden / max(table_own, 1), hidden))
    print("the frame directly above the table (not the table): the share of the table's samples")
    for caller, n in direct.most_common(top):
        print("  %6.2f%%  %8d  %s" % (100.0 * n / max(table_own, 1), n, caller))


if __name__ == "__main__":
    main()
