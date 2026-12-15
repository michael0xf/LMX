# The P0 trees of a whole tree (`p0 FILE`, the parser's own print) read by two Graph producers: every source file
# under the roots given, compared word for word (the process exit, stdout, and the P0 diagnostic of stderr). The
# receipt that a change of the parser reads the project's own sources into the same trees -- accepted and refused
# alike. Working tool of coder (2026-11-28).
#   python -I p0_same_tree.py GRAPH_A GRAPH_B ROOT [ROOT ...]
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

SUFFIXES = (".lm2", ".lm1", ".lm3", ".lmx")


def run(exe, path):
    done = subprocess.run([exe, "0", "entry", "0", "--", "p0", path], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    out = done.stdout.replace(b"\r\n", b"\n")
    err = b"\n".join(line for line in done.stderr.replace(b"\r\n", b"\n").split(b"\n") if not line.startswith(b"l2_eternal_driver"))
    return done.returncode, out, err


def compare(pair):
    index, path = pair
    a, b = run(GRAPHS[0], path), run(GRAPHS[1], path)
    return index, path, a, b, a == b


def main():
    global GRAPHS
    GRAPHS = sys.argv[1:3]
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
    same = accepted = differ = 0
    with ThreadPoolExecutor(max_workers=6) as pool:
        for _, path, a, b, equal in pool.map(compare, list(enumerate(files))):
            if equal:
                same += 1
                accepted += a[0] == 0
            else:
                differ += 1
                if differ <= 40:
                    print("DIFFERENT", path, "exit", a[0], b[0])
                    print("   A:", (a[2] + b" " + a[1])[:300].decode("utf-8", "replace").replace("\n", " | "))
                    print("   B:", (b[2] + b" " + b[1])[:300].decode("utf-8", "replace").replace("\n", " | "))
    print("P0-TREE files %d | SAME %d (accepted by both %d, refused by both %d) | DIFFERENT %d"
          % (len(files), same, accepted, same - accepted, differ))


if __name__ == "__main__":
    main()
