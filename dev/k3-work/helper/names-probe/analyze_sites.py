#!/usr/bin/env python3
"""analyze_sites.py (helper, 22 December 2026): the searches of one count by their immediate callers. Reads the `site` lines of
names-probe.txt (instrument_sites.py) and names each caller with addr2line (-f, -C) of the -g binary, at its return address
minus one byte (the call instruction). Prints the total, then the callers by count, the largest first.
usage: analyze_sites.py BINARY NAMES_PROBE_TXT [TOP]"""
import collections
import subprocess
import sys


def main():
    binary, probe = sys.argv[1], sys.argv[2]
    top = int(sys.argv[3]) if len(sys.argv) > 3 else 25
    sites = []
    for line in open(probe, encoding="utf-8"):
        if line.startswith("site "):
            parts = line.split()
            sites.append((int(parts[1]), int(parts[2], 16)))
    total = sum(c for c, _ in sites)
    print("calls in the sites: %d, sites: %d" % (total, len(sites)))
    if not sites:
        return
    query = "\n".join("0x%x" % (addr - 1) for _, addr in sites) + "\n"
    out = subprocess.run(["addr2line", "-f", "-C", "-e", binary], input=query, capture_output=True, text=True, check=True).stdout
    names = out.splitlines()
    by_fn = collections.Counter()
    where = {}
    for i, (count, addr) in enumerate(sites):
        fn = names[2 * i] if 2 * i < len(names) else "?"
        loc = names[2 * i + 1] if 2 * i + 1 < len(names) else "?"
        by_fn[fn] += count
        where.setdefault(fn, loc)
    print("callers by count (share of all calls):")
    for fn, n in by_fn.most_common(top):
        print("  %10d  %5.2f%%  %s  %s" % (n, 100.0 * n / total, fn, where.get(fn, "?")))


if __name__ == "__main__":
    main()
