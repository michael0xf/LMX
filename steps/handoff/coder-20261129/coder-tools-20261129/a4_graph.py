# Working tool of coder for the slice P0/MIX A4 (2.3, the graph of a full parse and of a resumed one at the scale of
# the corpus; Sol, SOL-CODER-P0MIX-A4-DESIGN-REVIEW-20261128): every source under the roots given is built by the
# Graph tool from the document read whole and from the document read in parts (`check FILE parts HOW`), by lines (one
# reading of many parts: one build after the appends) and as one chunk, and the tool's own comparison tells whether
# the graph, or the answer of the parse and of the build, is the same. A source the builder refuses whole is read
# alike: the refusal is compared too. A process that did not start is no verdict (started once more; a second failure
# stops the sweep).
#   python -I a4_graph.py GRAPH OUT_TSV ROOT [ROOT ...]
import io
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

SUFFIXES = (".lm2", ".lm1", ".lm3", ".lmx")
TIMEOUT = 900
NT_STATUS = 0xC0000000


def started(done):
    return (done.returncode & 0xFFFFFFFF) < NT_STATUS


def run(exe, path, *words):
    command = [exe, "0", "entry", "0", "--", "check", path, *words]
    done = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=TIMEOUT)
    if not started(done):
        time.sleep(1.0)
        done = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=TIMEOUT)
        if not started(done):
            raise SystemExit("NOT READ: %s did not start twice (exit %d) for %s" % (exe[-60:], done.returncode, path[-60:]))
    out = done.stdout.replace(b"\r\n", b"\n")
    return done.returncode, out


GRAPH = None


def check(pair):
    index, path = pair
    code, out = run(GRAPH, path)
    accepted = 1 if code == 0 else 0
    results = []
    for how in ("lines", "chunk"):
        code, out = run(GRAPH, path, "parts", how)
        last = [line for line in out.split(b"\n") if line.startswith(b"GRAPH-PARTS ")]
        results.append((how, code, last[-1].decode("ascii", "replace") if last else ""))
    return index, path, accepted, results


def main():
    global GRAPH
    GRAPH, out_path = sys.argv[1:3]
    roots = sys.argv[3:]
    files = []
    for root in roots:
        for folder, _, names in os.walk(root):
            if os.sep + "build2" in folder:
                continue
            for name in names:
                if name.lower().endswith(SUFFIXES):
                    files.append(os.path.join(folder, name))
    files.sort()
    totals = {"lines": [0, 0, 0], "chunk": [0, 0, 0]}
    bad = []
    accepted = 0
    with io.open(out_path, "w", encoding="utf-8", newline="\n") as out:
        out.write("accepted-by-the-builder\tlines-readings\tlines-equal\tchunk-readings\tchunk-equal\tpath\n")
        with ThreadPoolExecutor(max_workers=4) as pool:
            for _, path, ok, results in pool.map(check, list(enumerate(files))):
                accepted += ok
                cells_out = []
                for how, code, last in results:
                    cells = last.split(" ") if last else []
                    readings = int(cells[6]) if len(cells) >= 9 else -1
                    equal = int(cells[8]) if len(cells) >= 9 else -2
                    totals[how][0] += readings
                    totals[how][1] += equal
                    good = code == 0 and readings > 0 and equal == readings
                    totals[how][2] += 0 if good else 1
                    if not good:
                        bad.append((path, how, code, last))
                    cells_out.append("%s=%s/%s" % (how, readings, equal))
                out.write("%d\t%s\t%s\t%s\n" % (ok, cells_out[0], cells_out[1], path.replace(os.sep, "/")))
    print("A4-GRAPH files %d | accepted by the builder whole %d | refused %d" % (len(files), accepted, len(files) - accepted))
    print("A4-GRAPH by lines: readings %d equal %d differing %d" % tuple(totals["lines"]))
    print("A4-GRAPH as one chunk: readings %d equal %d differing %d" % tuple(totals["chunk"]))
    for path, how, code, last in bad[:40]:
        print("DIFFERENT %s | %s | exit %s | %s" % (path.replace(os.sep, "/")[-90:], how, code, last))
    print("A4-GRAPH-END")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
