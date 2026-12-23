#!/usr/bin/env python3
"""callers_of.py (helper, 22 December 2026): the callers of one function in the eight-frame chains of one count. The searches of
each chain that passes through the function are counted to the function's immediate caller (the frame after it). Frames are
named by addr2line (-f, -C) of the -g binary, at the return address minus one byte.
usage: callers_of.py BINARY NAMES_PROBE_TXT FUNCTION_PREFIX [TOP]   e.g. l_Printer_arena_place_field
The FUNCTION_PREFIX is matched at the start of the function name (the C name carries a hash suffix)."""
import collections
import subprocess
import sys


def main():
    binary, probe, target = sys.argv[1], sys.argv[2], sys.argv[3]
    top = int(sys.argv[4]) if len(sys.argv) > 4 else 30
    chains = []
    for line in open(probe, encoding="utf-8"):
        if line.startswith("site "):
            parts = line.split()
            chains.append((int(parts[1]), [int(x, 16) for x in parts[2:]]))
    addrs = sorted(set(a for _, frames in chains for a in frames if a != 0))
    query = "\n".join("0x%x" % (a - 1) for a in addrs) + "\n"
    out = subprocess.run(["addr2line", "-f", "-C", "-e", binary], input=query, capture_output=True, text=True, check=True).stdout.splitlines()
    fn_of = {a: (out[2 * i] if 2 * i < len(out) else "?") for i, a in enumerate(addrs)}
    total = sum(c for c, _ in chains)
    through = 0
    callers = collections.Counter()
    for count, frames in chains:
        names = [fn_of.get(a, "?") if a else "-" for a in frames]
        for i, n in enumerate(names):
            if n.startswith(target):
                through += count
                caller = names[i + 1] if i + 1 < len(names) else "(end of the eight frames)"
                callers[caller] += count
                break
    print("searches through %s: %d of %d (%.2f%%)" % (target, through, total, 100.0 * through / total))
    print("its immediate callers, searches (share of those through it):")
    for fn, n in callers.most_common(top):
        print("  %10d  %6.2f%%  %s" % (n, 100.0 * n / max(through, 1), fn))


if __name__ == "__main__":
    main()
