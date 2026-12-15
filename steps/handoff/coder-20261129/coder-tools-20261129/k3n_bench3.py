"""Speed measure of the K3n slice 1 on the shapes whose cost is linear in the number of calls (a structural call as a
statement of a loop of Main, interpreted): one run of each set per round, the rounds alternate.

    python -u k3n_bench3.py ROUNDS N

  statement  no `return` part in the data (the common structural call): one more lookup of the part on the candidate;
  scalar     `return: int`, the result consumed: the path that did not change;
  ref        `return: @`, the call as a statement: the path of K3 that did not change;
  block      the result described by a block, the call as a statement: the new path (no baseline: it answered 5).
(A reference result stored into a reference place of the root in a loop is not measured: that shape grows superlinearly
on the baseline already, see k3n_bench2.py.)
"""
import os
import statistics
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import k3n_bench  # noqa: E402

OUT = k3n_bench.OUT + "-linear"
D = r'''D:
    int: seen 0
%s    C:
        node\seen := node\seen + 1
%s    end: C
end: D
---
Main:
    node\n := 0
    while: node\n < %d
        %s
        node\n := node\n + 1
'''
PROGRAMS = {
    "statement": ("", "", "D\\C()", True),
    "scalar": ("    return: int\n", "        return: 7\n", "node\\acc := node\\acc + D\\C()", True),
    "ref": ("    return: @\n", "        return: node\\seen\n", "D\\C()", True),
    "block": ("    return:\n        int: seen\n    end: return\n", "        return: node\\seen\n", "D\\C()", False),
}
HEADER = "int: acc 0\nint: n 0\n"


def main():
    rounds = int(sys.argv[1]) if len(sys.argv) > 1 else 9
    count = int(sys.argv[2]) if len(sys.argv) > 2 else 16000
    os.makedirs(OUT, exist_ok=True)
    for name, (part, body, statement, both) in PROGRAMS.items():
        path = "%s/%s.lm3" % (OUT, name)
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(HEADER + (D % (part, body, count, statement)))
        sets = ["baseline", "candidate"] if both else ["candidate"]
        codes = {}
        for label in sets:
            codes[label] = k3n_bench.run(k3n_bench.SETS[label], path)[1]
        samples = dict((label, []) for label in sets)
        for _ in range(rounds):
            for label in sets:
                samples[label].append(k3n_bench.run(k3n_bench.SETS[label], path)[0])
        medians = dict((label, statistics.median(values)) for label, values in samples.items())
        line = "%-10s" % name
        for label in sets:
            line += " | %s median %.3f s min %.3f s exit %d" % (label, medians[label], min(samples[label]), codes[label])
        if both:
            base, cand = medians["baseline"], medians["candidate"]
            line += " | change %+.1f %% of the whole run" % ((cand - base) / base * 100.0)
        print(line, flush=True)


if __name__ == "__main__":
    main()
