#!/usr/bin/env python3
"""analyze_chains.py (helper, 22 December 2026): the searches of one count by the chain of their five nearest callers
(instrument_chains.py). Names every return address with addr2line (-f, -C) of the -g binary, at the address minus one byte.
The asker of a search is the first caller of its chain that is not a function of Names (the helpers of the name lookup);
prints the total, the askers by count, and the largest chains with their callers.
usage: analyze_chains.py BINARY NAMES_PROBE_TXT [TOP]"""
import collections
import subprocess
import sys


def main():
    binary, probe = sys.argv[1], sys.argv[2]
    top = int(sys.argv[3]) if len(sys.argv) > 3 else 25
    chains = []
    for line in open(probe, encoding="utf-8"):
        if line.startswith("site "):
            parts = line.split()
            chains.append((int(parts[1]), [int(x, 16) for x in parts[2:7]]))
    total = sum(c for c, _ in chains)
    print("calls in the chains: %d, distinct chains: %d" % (total, len(chains)))
    if not chains:
        return
    addrs = sorted(set(a for _, frames in chains for a in frames if a != 0))
    query = "\n".join("0x%x" % (a - 1) for a in addrs) + "\n"
    out = subprocess.run(["addr2line", "-f", "-C", "-e", binary], input=query, capture_output=True, text=True, check=True).stdout.splitlines()
    fn_of = {}
    for i, a in enumerate(addrs):
        fn_of[a] = out[2 * i] if 2 * i < len(out) else "?"

    def name(a):
        return "-" if a == 0 else fn_of.get(a, "?")

    askers = collections.Counter()
    for count, frames in chains:
        asker = "(only Names)"
        for a in frames:
            n = name(a)
            if a != 0 and not n.startswith("l_Names_"):
                asker = n
                break
        askers[asker] += count
    print("askers (the first caller outside Names), share of all searches:")
    for fn, n in askers.most_common(top):
        print("  %10d  %6.2f%%  %s" % (n, 100.0 * n / total, fn))
    print("the largest chains (count, then the five callers, nearest first):")
    for count, frames in sorted(chains, key=lambda c: -c[0])[:top]:
        print("  %10d  %s" % (count, "  <-  ".join(name(a) for a in frames)))


if __name__ == "__main__":
    main()
