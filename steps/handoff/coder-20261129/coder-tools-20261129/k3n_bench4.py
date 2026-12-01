"""Speed measure with the control: the interpreter of three Graph exes on two loops (a structural call as a statement
of a loop of Main), one run of each per round, the rounds rotate.

    python -u k3n_bench4.py ROUNDS N GRAPH_BASELINE GRAPH_CONTROL GRAPH_CANDIDATE

  statement  no `return` part in the data (the common structural call);
  scalar     `return: int`, the result consumed.
The control is HEAD's kernel with one word of a comment changed: its difference from the baseline is the noise of a
rebuild (the code layout), not of an algorithm.
"""
import os
import statistics
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import k3n_bench  # noqa: E402

OUT = k3n_bench.OUT + "-control"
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
PROGRAMS = [
    ("statement", ("", "", "D\\C()")),
    ("scalar", ("    return: int\n", "        return: 7\n", "node\\acc := node\\acc + D\\C()")),
]
LABELS = ("baseline", "control", "candidate")


def main():
    rounds = int(sys.argv[1]) if len(sys.argv) > 1 else 9
    count = int(sys.argv[2]) if len(sys.argv) > 2 else 16000
    sets = dict(zip(LABELS, sys.argv[3:6]))
    os.makedirs(OUT, exist_ok=True)
    for name, (part, body, statement) in PROGRAMS:
        path = "%s/%s.lm3" % (OUT, name)
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write("int: acc 0\nint: n 0\n" + (D % (part, body, count, statement)))
        samples = dict((label, []) for label in LABELS)
        for _ in range(rounds):
            for label in LABELS:
                spent, code = k3n_bench.run(sets[label], path)
                samples[label].append(spent)
                if code != 0:
                    print("%s %s: exit %d" % (name, label, code))
        medians = dict((label, statistics.median(values)) for label, values in samples.items())
        line = "%-10s" % name
        for label in LABELS:
            line += " | %s median %.3f s min %.3f s" % (label, medians[label], min(samples[label]))
        line += " | control %+.1f %% | candidate %+.1f %% (of the baseline median)" % (
            (medians["control"] - medians["baseline"]) / medians["baseline"] * 100.0,
            (medians["candidate"] - medians["baseline"]) / medians["baseline"] * 100.0)
        print(line, flush=True)


if __name__ == "__main__":
    main()
