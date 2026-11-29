# Working tool of coder: where the time of a reading in parts of a large file goes (the corpus in parts of the slice
# P0/MIX A2 timed out on two files of more than a megabyte read line by line).
#   first N: N cuts at the starts of the first N lines -- the tree is small there, the time is the parser's own work
#            per cut and the fixed cost of a run of the tool mode;
#   last N:  N cuts at the starts of the last N lines -- the tree is whole there; the control of the tool mode
#            (lm_graph_p0_parts_repeat counts the nodes of the tree before and after every repeated continue) grows
#            with the tree built so far.
# Each run reads the file whole first.   python -I a2_cutcost.py GRAPH FILE N [N ...]
import subprocess
import sys
import time

graph, path = sys.argv[1], sys.argv[2]
data = open(path, "rb").read()
starts = [0] + [k + 1 for k, byte in enumerate(data) if byte == 10]


def run(word, offsets):
    began = time.time()
    done = subprocess.run([graph, "0", "entry", "0", "--", "p0", path, "parts", "offsets:" + ",".join(str(item) for item in offsets)],
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=1800)
    parts = [line for line in done.stdout.replace(b"\r\n", b"\n").split(b"\n") if line.startswith(b"PARTS ")]
    spent = time.time() - began
    print("%-5s %5d cuts | exit %d | %7.2f s | %s" % (word, len(offsets), done.returncode, spent,
                                                     parts[-1].decode("ascii", "replace") if parts else done.stderr[-200:]))
    return spent


began = time.time()
done = subprocess.run([graph, "0", "entry", "0", "--", "p0", path], stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=600)
print("whole        | exit %d | %7.2f s | file %d bytes, %d lines" % (done.returncode, time.time() - began, len(data), len(starts) - 1))
for count in [int(item) for item in sys.argv[3:]]:
    run("first", [item for item in starts[1:count + 1] if 0 < item < len(data)])
previous = None
for count in [int(item) for item in sys.argv[3:]]:
    spent = run("last", [item for item in starts[-(count + 1):-1] if 0 < item < len(data)])
    if previous:
        print("      %d cuts more: %.2f s, %.2f ms a cut" % (count - previous[0], spent - previous[1], 1000.0 * (spent - previous[1]) / (count - previous[0])))
    previous = (count, spent)
