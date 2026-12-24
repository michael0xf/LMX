#!/usr/bin/env python3
"""callees.py (helper, 24 December 2026): the callers and the callees of the top functions of a sample file (sampler.c, SAMPLER_DEPTH frames).

usage: callees.py BINARY SAMPLES [TOP] [K]

For each function F among the TOP by self share: its self share, its inclusive share (the samples where F stands anywhere in the
chain, each sample counted once), and for the samples where F stands in the chain, the function that called F (the frame above its
innermost occurrence) and the function F called on the way to the leaf (the frame below it), with their shares of F's inclusive samples.
A sample where F is the leaf has no callee: it is counted as "(leaf: F runs itself)". A chain that fills all the frames may hide a
deeper caller: such samples are counted as "(chain full: deeper frames hidden)" in the share of the callers.
The names come from analyze.py (nm -n of BINARY, nearest symbol at or below the address).
"""
import collections
import os
import sys

sys.path.insert(0, "/mnt/c/Nyasha_Planet/LMX/dev/k3-work/helper/sampler")
import analyze  # noqa: E402  (the reader and the names of analyze.py)


def main():
    binary, samples = sys.argv[1], sys.argv[2]
    # the third argument: the number of the top self functions, or `names=A,B` for functions named by a short name (the first symbol that
    # contains it, as in inclusive.py)
    which = sys.argv[3] if len(sys.argv) > 3 else "3"
    k = int(sys.argv[4]) if len(sys.argv) > 4 else 5
    syms = analyze.load_symbols(binary)
    addrs = [a for a, _ in syms]
    lo, hi = addrs[0], addrs[-1]

    def name(pc):
        if pc == 0:
            return None
        if pc < lo or pc > hi:
            return "outside the binary"
        import bisect
        return syms[bisect.bisect_right(addrs, pc) - 1][1]

    rows = analyze.read_samples(samples)
    depth = analyze.sample_depth()
    total = len(rows)
    self_count = collections.Counter()
    inclusive = collections.Counter()
    callers = collections.defaultdict(collections.Counter)
    callees = collections.defaultdict(collections.Counter)
    for frames in rows:
        names = [name(pc) for pc in frames]
        self_count[names[0]] += 1
        for fn in set(n for n in names if n is not None):
            inclusive[fn] += 1
        first_index = {}
        for i, n in enumerate(names):
            if n is not None and n not in first_index:
                first_index[n] = i
        full = names[-1] is not None
        for fn, i in first_index.items():
            if i + 1 < len(names) and names[i + 1] is not None:
                callers[fn][names[i + 1]] += 1
            elif full and i + 1 == len(names):
                callers[fn]["(chain full: deeper frames hidden)"] += 1
            else:
                callers[fn]["(no caller: the chain ends)"] += 1
            if i == 0:
                callees[fn]["(leaf: %s runs itself)" % fn] += 1
            elif names[i - 1] is not None:
                callees[fn][names[i - 1]] += 1

    print("samples: %d at depth %d (every share below is of these samples)" % (total, depth))
    if which.startswith("names="):
        chosen = []
        for short in which[len("names="):].split(","):
            found = [fn for fn in inclusive if fn is not None and short in fn]
            if not found:
                print("")
                print("%s: no function of this name in the samples" % short)
                continue
            chosen.append(max(found, key=lambda fn: inclusive[fn]))
    else:
        chosen = [fn for fn, _ in self_count.most_common(int(which))]
    for fn in chosen:
        n = self_count[fn]
        inc = inclusive[fn]
        print("")
        print("%s" % fn)
        print("  self %.2f%% (%d)   inclusive %.2f%% (%d)" % (100.0 * n / total, n, 100.0 * inc / total, inc))
        print("  callers of the innermost occurrence, share of its inclusive samples:")
        for c, m in callers[fn].most_common(k):
            print("    %6.2f%%  %s" % (100.0 * m / inc, c))
        print("  callees (what it calls on the way to the leaf), share of its inclusive samples:")
        for c, m in callees[fn].most_common(k):
            print("    %6.2f%%  %s" % (100.0 * m / inc, c))


if __name__ == "__main__":
    main()
