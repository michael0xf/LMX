# Two Graph producers on every probe source of the directories given: the answer (exit, the diagnostic line or the
# first lines of the tree) AND the ledger of the bounded forms (`p0 FILE boundaries`), the base and the candidate
# side by side. SAME / DIFFERENT is taken over both. Working tool of coder (2026-11-28).
#   python -I ledger_pairs.py GRAPH_BASE GRAPH_CANDIDATE DIR [DIR ...]
import glob
import os
import re
import subprocess
import sys

DIAG = re.compile(r"P0 parse error (\d+) at (\d+):(\d+): (.*)")


def answer(graph, path):
    done = subprocess.run([graph, "0", "entry", "0", "--", "p0", path], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    out = done.stdout.replace(b"\r\n", b"\n").decode("utf-8", "replace").split("\n")
    err = done.stderr.replace(b"\r\n", b"\n").decode("utf-8", "replace").split("\n")
    found = [DIAG.search(line) for line in err]
    found = [item for item in found if item]
    if found:
        return "exit %d | %s@%s:%s %s" % (done.returncode, found[0].group(1), found[0].group(2), found[0].group(3), found[0].group(4))
    tree = [line.strip() for line in out if line.startswith(("structure", "frame", "atom", "Square", "  "))]
    return "exit %d | tree: %s" % (done.returncode, " ; ".join(tree))


def ledger(graph, path):
    done = subprocess.run([graph, "0", "entry", "0", "--", "p0", path, "boundaries"], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    rows = [line for line in done.stdout.replace(b"\r\n", b"\n").decode("utf-8", "replace").split("\n") if re.match(r"^(ROUND|SQUARE|MIX) ", line)]
    return [" ".join(row.split()) for row in rows]


def fold(row):
    parts = row.split()
    if parts[2] == "RETURNED":
        parts[2] = "PRE_SCAN"
    return " ".join(parts)


def main():
    base, candidate = sys.argv[1:3]
    same = differ = trees_same = 0
    for folder in sys.argv[3:]:
        for path in sorted(glob.glob(os.path.join(folder, "*.lmx"))):
            a, b = answer(base, path), answer(candidate, path)
            la, lb = ledger(base, path), ledger(candidate, path)
            numbers = [fold(row) for row in la] == [fold(row) for row in lb]
            mark = "SAME" if a == b and la == lb else ("LABEL" if a == b and numbers else "DIFFERENT")
            same += mark == "SAME"
            differ += mark == "DIFFERENT"
            trees_same += a == b
            print("%-9s %s | %s" % (mark, os.path.basename(path), b))
            print("          base ledger: %s" % (" | ".join(la) or "none"))
            if la != lb:
                print("          cand ledger: %s" % (" | ".join(lb) or "none"))
    print("probes %d | answers equal %d | SAME %d | DIFFERENT %d (the others differ only by the label RETURNED)" % (same + differ, trees_same, same, differ))


if __name__ == "__main__":
    main()
