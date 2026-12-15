# The answer of two Graph producers on every probe source of the directories given, with the diagnostic itself:
# per source, the process exit and the line `P0 parse error N at L:C: text` (or the first line of the tree), for the
# base and for the candidate, and SAME / DIFFERENT. The expectations written before the run stay in each directory.
#   python -I probe_pairs.py GRAPH_BASE GRAPH_CANDIDATE DIR [DIR ...]
import glob
import os
import re
import subprocess
import sys
import time

DIAG = re.compile(r"P0 parse error (\d+) at (\d+):(\d+): (.*)")
NT_STATUS = 0xC0000000


def started(done):
    return (done.returncode & 0xFFFFFFFF) < NT_STATUS


def answer(graph, path):
    command = [graph, "0", "entry", "0", "--", "p0", path]
    done = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if not started(done):
        # A process that did not start is no verdict: once more, and a second failure stops the comparison.
        time.sleep(1.0)
        done = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if not started(done):
            raise SystemExit("NOT READ: %s did not start twice (exit %d) for %s" % (graph[-60:], done.returncode, path[-60:]))
    out = done.stdout.replace(b"\r\n", b"\n").decode("utf-8", "replace").split("\n")
    err = done.stderr.replace(b"\r\n", b"\n").decode("utf-8", "replace").split("\n")
    found = [DIAG.search(line) for line in err]
    found = [item for item in found if item]
    if found:
        return "exit %d | %s@%s:%s %s" % (done.returncode, found[0].group(1), found[0].group(2), found[0].group(3), found[0].group(4))
    tree = [line for line in out if line.startswith(("structure", "frame", "atom", "Square", "  "))]
    return "exit %d | tree, %d lines" % (done.returncode, len(tree))


def main():
    base, candidate = sys.argv[1:3]
    same = differ = 0
    for folder in sys.argv[3:]:
        for path in sorted(glob.glob(os.path.join(folder, "*.lmx"))):
            a, b = answer(base, path), answer(candidate, path)
            mark = "SAME" if a == b else "DIFFERENT"
            same += mark == "SAME"
            differ += mark == "DIFFERENT"
            print("%-9s %s | base: %s" % (mark, os.path.basename(path), a))
            if mark == "DIFFERENT":
                print("          candidate: %s" % b)
    print("probes %d | SAME %d | DIFFERENT %d" % (same + differ, same, differ))


if __name__ == "__main__":
    main()
