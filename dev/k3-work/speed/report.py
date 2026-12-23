#!/usr/bin/env python3
"""report.py (speed, 23 December 2026): reads the records of deep.c. A measurement only.

usage: report.py BINARY SAMPLES tree [MINPCT]         the call tree from the entry down, inclusive shares
       report.py BINARY SAMPLES self [TOP]            self time by function
       report.py BINARY SAMPLES askers [TOP]          for each utility function group: who asks (the first two callers
                                                      that are not utilities)
"""
import bisect
import collections
import re
import struct
import subprocess
import sys

INNER, OUTER = 40, 24
UTIL = re.compile(r"^(Names|Types|Records|Text|Memory|Tables|Arena|Scan|RuntimeRecords|Ownership)_|^Printer_arena_name_word|"
                  r"^Graph_cell_asked|^L1Graph_(cell_name|slot|slots)")


def short(name):
    name = re.sub(r"_[0-9a-f]{16}$", "", name)
    return name[2:] if name.startswith("l_") else name


def load(binary, samples):
    out = subprocess.run(["nm", "-n", binary], capture_output=True, text=True, check=True).stdout
    syms = [(int(p[0], 16), p[2]) for p in (l.split() for l in out.splitlines()) if len(p) == 3 and p[1] in ("t", "T")]
    addrs = [a for a, _ in syms]
    cache = {}

    def sym(pc):
        if pc not in cache:
            i = bisect.bisect_right(addrs, pc) - 1
            cache[pc] = short(syms[i][1]) if pc and i >= 0 and pc <= addrs[-1] + 65536 else None
        return cache[pc]

    data = open(samples, "rb").read()
    size = (INNER + OUTER) * 8
    out = []
    for at in range(0, len(data) - size + 1, size):
        rec = struct.unpack("<%dQ" % (INNER + OUTER), data[at:at + size])
        inner = [sym(x) for x in rec[:INNER]]
        outer = [sym(x) for x in rec[INNER:] if x]
        out.append((inner, outer))
    return out


def main():
    samples = load(sys.argv[1], sys.argv[2])
    what = sys.argv[3]
    n = len(samples)
    print("samples", n, "(5 ms of CPU each)")
    if what == "tree":
        least = float(sys.argv[4]) if len(sys.argv) > 4 else 2.0
        tree = {}
        for inner, outer in samples:
            node, last = tree, None
            for name in reversed(outer):
                if name is None or name == last:
                    continue
                last = name
                cell = node.setdefault(name, [0, {}])
                cell[0] += 1
                node = cell[1]

        def show(node, depth):
            for name, (count, sub) in sorted(node.items(), key=lambda kv: -kv[1][0]):
                if 100.0 * count / n >= least:
                    print("%5.1f %s%s" % (100.0 * count / n, "  " * depth, name[:110]))
                    show(sub, depth + 1)

        show(tree, 0)
    elif what == "self":
        top = int(sys.argv[4]) if len(sys.argv) > 4 else 30
        c = collections.Counter(inner[0] or "outside the binary" for inner, _ in samples)
        for name, k in c.most_common(top):
            print("%5.1f %s" % (100.0 * k / n, name[:110]))
    elif what == "askers":
        top = int(sys.argv[4]) if len(sys.argv) > 4 else 25
        askers = collections.Counter()
        first = collections.defaultdict(collections.Counter)
        for inner, outer in samples:
            chain = [x for x in inner if x]
            if not chain or not UTIL.search(chain[0]):
                continue
            entry = None
            for i, name in enumerate(chain):
                if UTIL.search(name):
                    entry = name
                    continue
                up = next((x for x in chain[i + 1:] if x != name and not UTIL.search(x)), "-")
                key = name + "  <- " + up
                askers[key] += 1
                first[key][entry] += 1
                break
        print("in utilities: %.1f %% of the samples" % (100.0 * sum(askers.values()) / n))
        for key, k in askers.most_common(top):
            asked = ", ".join("%s %d%%" % (a[:60], 100 * v // k) for a, v in first[key].most_common(3))
            print("%5.1f %s\n        asks: %s" % (100.0 * k / n, key[:170], asked))


if __name__ == "__main__":
    main()
