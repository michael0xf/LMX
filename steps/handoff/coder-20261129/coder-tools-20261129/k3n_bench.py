"""Speed measure of the K3n slice 1: the interpreter of the baseline Graph (HEAD, K4) and of the candidate Graph on
three loops. One run of each per round, the rounds alternate, medians and minima are reported.

    python k3n_bench.py [ROUNDS] [N]

The programs (interp mode, `graph_trans-prod.exe 0 entry 0 -- run SRC 1 Main`):
  statement  D\\C() as a statement, D without a `return` part (the common structural call: one more lookup of
             the `return` part per launch on the candidate);
  scalar     `return: int`, `node\\acc := node\\acc + D\\C()` (the path that did not change);
  block      the result described by a block, consumed (the new path; the baseline refuses it: no comparison).
"""
import io
import os
import statistics
import subprocess
import sys
import time

CF = "C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01"
SETS = {
    "baseline": CF + "/coder-k4-build-01/coder-k4-graph01/graph_trans-prod.exe",
    "candidate": CF + "/coder-k3n-build-01/coder-k3n-graph02/graph_trans-prod.exe",
}
OUT = "C:/Users/mtkra/AppData/Local/Temp/lmx_coder_assemble/k3n-bench01"
DATA = r'''D:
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
    # name: (the return part of D, the body's last line, the statement of the loop)
    "statement": ("", "", "D\\C()"),
    "scalar": ("    return: int\n", "        return: 7\n", "node\\acc := node\\acc + D\\C()"),
    "block": ("    return:\n        int: seen\n    end: return\n", "        return: node\seen\n    end: C\nend: D\n---\nMain:\n    node\\n := 0\n    while: node\\n < %d\n        node\\acc := D\\C()\n        node\\n := node\\n + 1\n", None),
}


def source(name, count):
    if name == "block":
        # the block description names the field `seen` of a Structure of one place
        return ("int: acc 0\nint: n 0\n@: r 0\nD:\n    int: seen 0\n    One:\n        int: seen 0\n    end: One\n    return:\n        int: seen\n    end: return\n"
                "    C:\n        node\\seen := node\\seen + 1\n        return: node\\One\n    end: C\nend: D\n---\nMain:\n    node\\acc := 0\n    node\\n := 0\n"
                "    while: node\\n < %d\n        node\\r := D\\C()\n        node\\acc := node\\acc + node\\r\\seen\n        node\\n := node\\n + 1\n") % count
    part, body, statement = PROGRAMS[name]
    return "int: acc 0\nint: n 0\n" + (DATA % (part, body, count, statement))


def run(graph, path):
    started = time.perf_counter()
    done = subprocess.run([graph, "0", "entry", "0", "--", "run", path, "1", "Main"], capture_output=True, text=True,
                          errors="replace", cwd=os.path.dirname(graph))
    return time.perf_counter() - started, done.returncode


def main():
    rounds = int(sys.argv[1]) if len(sys.argv) > 1 else 9
    count = int(sys.argv[2]) if len(sys.argv) > 2 else 200000
    os.makedirs(OUT, exist_ok=True)
    paths = {}
    for name in PROGRAMS:
        paths[name] = "%s/%s.lm3" % (OUT, name)
        with io.open(paths[name], "w", encoding="utf-8", newline="\n") as handle:
            handle.write(source(name, count))
    for name in PROGRAMS:
        codes = {}
        for label, graph in SETS.items():
            if name == "block" and label == "baseline":
                continue
            # warm-up, and the exit of the program
            spent, code = run(graph, paths[name])
            codes[label] = code
        samples = {label: [] for label in SETS if not (name == "block" and label == "baseline")}
        for _ in range(rounds):
            for label in samples:
                spent, code = run(graph=SETS[label], path=paths[name])
                samples[label].append(spent)
        line = "%-10s" % name
        for label, values in samples.items():
            line += " | %s median %.3f s min %.3f s (exit %d)" % (label, statistics.median(values), min(values), codes[label])
        if "baseline" in samples and "candidate" in samples:
            base, cand = statistics.median(samples["baseline"]), statistics.median(samples["candidate"])
            line += " | change %+.1f %%" % ((cand - base) / base * 100.0)
        print(line)


if __name__ == "__main__":
    main()
