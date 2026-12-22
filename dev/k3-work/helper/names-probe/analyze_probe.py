#!/usr/bin/env python3
"""analyze_probe.py (helper, 22 December 2026): reads names-probe.txt of the instrumented run (instrument.py) and names the
frames of its repeat chains with `nm -n` of the -g binary of that run.

usage: analyze_probe.py BINARY NAMES_PROBE_TXT [TOP]

Frame 0 is the caller of name_index_address_find (its return address), frame 1 the caller of that, and so on. A chain is the
four return addresses of a call that asks the same address as the call just before it.
"""
import bisect
import collections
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
    binary, probe = sys.argv[1], sys.argv[2]
    top = int(sys.argv[3]) if len(sys.argv) > 3 else 12
    syms = load_symbols(binary)
    addrs = [a for a, _ in syms]

    def name(addr):
        if addr == 0:
            return "-"
        if addr < addrs[0] or addr > addrs[-1]:
            return "outside"
        return syms[bisect.bisect_right(addrs, addr) - 1][1]

    chains = []
    for line in open(probe, encoding="utf-8"):
        if line.startswith("chain "):
            parts = line.split()
            chains.append((int(parts[1]), [int(x, 16) for x in parts[2:6]]))
        else:
            print(line.rstrip())
    chains.sort(key=lambda c: -c[0])
    total_repeats = sum(c for c, _ in chains)
    print()
    print("repeat chains recorded: %d distinct, %d calls in them" % (len(chains), total_repeats))
    print("the top chains (count, then frame 0 .. frame 3):")
    for count, frames in chains[:top]:
        print("  %8d  %s" % (count, "  <-  ".join(name(f) for f in frames)))
    by_caller = collections.Counter()
    by_any = collections.Counter()
    for count, frames in chains:
        by_caller[name(frames[0])] += count
        for f in frames:
            by_any[name(f)] += count
    print("repeats by the immediate caller (frame 0):")
    for fn, n in by_caller.most_common(top):
        print("  %8d  %s" % (n, fn))
    print("repeats by any frame of the four (a caller anywhere up the chain):")
    for fn, n in by_any.most_common(top):
        print("  %8d  %s" % (n, fn))


if __name__ == "__main__":
    main()
