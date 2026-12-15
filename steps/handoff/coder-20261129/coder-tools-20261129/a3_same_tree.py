# The P0 trees of every source file under the roots given, read whole by the base and by the candidate of the slice P0/MIX
# A3 (`p0 FILE`), compared word for word (the process exit, stdout, and the P0 diagnostic of stderr). A difference is
# classified BEFORE it is seen: it must stand in the list predicted by the text scan (a3_predict.py) and be one of the two
# shifts of the slice -- a `py.` form the base refuses at the dot and the candidate reads like `c.`, or a prefix with an
# empty tail the base accepts and the candidate refuses with its one message. Any other difference is a problem.
# A process that did not start (an NT status of 0xC0000000 or more, no byte on either stream: the reading did not run)
# is started once more; every such start is counted in the last line and is a fact of the run, not of the reading.
#   python -I a3_same_tree.py BASE_GRAPH CAND_GRAPH PREDICT_TSV ROOT [ROOT ...]
import io
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

SUFFIXES = (".lm2", ".lm1", ".lm3", ".lmx")
MESSAGE = "surface head without a name after its prefix"
NT_STATUS = 0xC0000000


def start_failure(done):
    return (done.returncode & 0xFFFFFFFF) >= NT_STATUS and not done.stdout and not done.stderr


def run(exe, path):
    command = [exe, "0", "entry", "0", "--", "p0", path]
    done = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    again = 0
    if start_failure(done):
        again = 1
        time.sleep(1.0)
        done = subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if start_failure(done):
            # Two failures are no reading of the source: the comparison stops (a process that did not start is no verdict).
            raise SystemExit("NOT READ: %s did not start twice (exit %d) for %s" % (exe[-60:], done.returncode, path[-60:]))
    out = done.stdout.replace(b"\r\n", b"\n")
    err = b"\n".join(line for line in done.stderr.replace(b"\r\n", b"\n").split(b"\n") if not line.startswith(b"l2_eternal_driver"))
    return done.returncode, out, err.decode("utf-8", "replace"), again


def compare(pair):
    index, path = pair
    a = run(GRAPHS[0], path)
    b = run(GRAPHS[1], path)
    return index, path, a[:3], b[:3], a[:3] == b[:3], a[3] + b[3]


def main():
    global GRAPHS
    GRAPHS, predict_path, roots = sys.argv[1:3], sys.argv[3], sys.argv[4:]
    predicted = {}
    with io.open(predict_path, encoding="utf-8") as handle:
        for line in handle.read().split("\n"):
            if line.strip():
                path, empty, py = line.split("\t")
                predicted[path] = (int(empty), int(py))
    files = []
    for root in roots:
        for folder, _, names in os.walk(root):
            if os.sep + "build2" in folder:
                continue
            for name in names:
                if name.lower().endswith(SUFFIXES):
                    files.append(os.path.join(folder, name))
    files.sort()
    same = accepted = 0
    shifts = problems = retries = 0
    with ThreadPoolExecutor(max_workers=6) as pool:
        for _, path, a, b, equal, again in pool.map(compare, list(enumerate(files))):
            if again:
                retries += again
                print("STARTED AGAIN %s | %d process(es) did not start the first time" % (path.replace(os.sep, "/")[-110:], again))
            if equal:
                same += 1
                accepted += a[0] == 0
                continue
            shown = path.replace(os.sep, "/")
            line = "DIFFERENT %s | base exit %d | candidate exit %d" % (shown[-110:], a[0], b[0])
            if shown in predicted:
                base_dot = a[0] == 1 and "unexpected dot before a designator" in a[2]
                cand_empty = b[0] == 1 and MESSAGE in b[2] and a[2].find(MESSAGE) < 0
                base_empty_shift = cand_empty and predicted[shown][0] > 0
                py_shift = base_dot and b[0] == 0 and predicted[shown][1] > 0
                if base_empty_shift or py_shift:
                    shifts += 1
                    print(line + " | " + ("the py form read like `c.`" if py_shift else "the empty tail refused"))
                    continue
            problems += 1
            print(line + " | NOT A SHIFT OF THE SLICE")
            print("   base:      " + (a[2] + " " + a[1].decode("utf-8", "replace"))[:260].replace("\n", " | "))
            print("   candidate: " + (b[2] + " " + b[1].decode("utf-8", "replace"))[:260].replace("\n", " | "))
    print("A3-TREE files %d | SAME %d (accepted by both %d, refused by both %d) | shifts of the slice %d | problems %d"
          " | started again %d" % (len(files), same, accepted, same - accepted, shifts, problems, retries))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
