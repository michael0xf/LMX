# Every body of brackets (and, by an argument, of an atom letter or a separator) up to a given length, in five
# frames: the answers of two Graph producers compared with the diagnostic line itself. It finds every difference of
# the reported error that a new reading order brings for short bodies, accepted and refused alike. With OUT_DIR the
# sources, every answer and the script itself are kept there as evidence. Working tool of coder (2026-11-28).
#   python -I bracket_fuzz.py GRAPH_A GRAPH_B [LIMIT [ALPHABET [OUT_DIR]]]
import itertools
import os
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

DIAG = re.compile(r"P0 parse error (\d+) at (\d+):(\d+): (.*)")
FRAMES = ("y: f(%s)\n", "y: (%s)\n", "y: [%s]\n", "y: f(a %s b)\n", "y: f(g(%s))\n")


def run(graph, path):
    done = subprocess.run([graph, "0", "entry", "0", "--", "p0", path], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    out = done.stdout.replace(b"\r\n", b"\n")
    err = done.stderr.replace(b"\r\n", b"\n").decode("utf-8", "replace")
    found = [DIAG.search(line) for line in err.split("\n")]
    found = [item for item in found if item]
    if found:
        return "exit %d | %s@%s:%s %s" % (done.returncode, found[0].group(1), found[0].group(2), found[0].group(3), found[0].group(4))
    tree = [line for line in out.decode("utf-8", "replace").split("\n") if line.startswith(("structure", "frame", "atom", "Square", "  "))]
    return "exit %d | tree %s" % (done.returncode, " ; ".join(tree))


def main():
    graphs = sys.argv[1:3]
    limit = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    alphabet = sys.argv[4] if len(sys.argv) > 4 else "()[]"
    out = sys.argv[5] if len(sys.argv) > 5 else None
    if out:
        os.makedirs(os.path.join(out, "sources"), exist_ok=True)
        shutil.copy(os.path.abspath(__file__), os.path.join(out, "bracket_fuzz.py"))
    jobs = []
    for size in range(limit + 1):
        for letters in itertools.product(alphabet, repeat=size):
            word = "".join(letters)
            for index, frame in enumerate(FRAMES):
                name = "%d_%d_%s.lmx" % (size, index, word or "empty")
                path = name if not out else os.path.join(out, "sources", name)
                if out:
                    with open(path, "w", newline="\n") as handle:
                        handle.write(frame % word)
                jobs.append((frame % word, path))
    same = different = 0
    pairs = {}
    to_33 = at_5 = 0
    rows = []
    with ThreadPoolExecutor(max_workers=6) as pool:
        results = pool.map(lambda job: (job[0], run(graphs[0], job[1]), run(graphs[1], job[1])), jobs)
        for text, a, b in results:
            mark = "SAME" if a == b else "DIFFERENT"
            rows.append((text.strip().replace("\n", " / "), mark, a, b))
            if a == b:
                same += 1
            else:
                different += 1
                pairs.setdefault((a.split("| ", 1)[1], b.split("| ", 1)[1]), []).append(text.strip())
                if b.split("| ", 1)[1].startswith("33@") and a.split("| ", 1)[1].startswith("5@"):
                    to_33 += 1
                if b.split("| ", 1)[1].startswith("5@") and a.split("| ", 1)[1].startswith("5@"):
                    at_5 += 1
    print("FUZZ alphabet %s up to %d bytes | sources %d | SAME %d | DIFFERENT %d | different answer pairs %d" % (alphabet, limit, len(jobs), same, different, len(pairs)))
    accepted_diff = [1 for (a, b) in pairs if ("tree" in a) != ("tree" in b)]
    print("pairs where one side is accepted and the other refused: %d" % len(accepted_diff))
    print("refused by both, the diagnostic differs: %d (5 -> 33: %d; code 5 kept, place or text differs: %d)" % (different, to_33, at_5))
    for (a, b), texts in sorted(pairs.items(), key=lambda item: (-len(item[1]), item[0])):
        print("base: %s\n  candidate: %s\n  sources (%d): %s" % (a, b, len(texts), "  ".join(texts[:12]) + (" ..." if len(texts) > 12 else "")))
    if out:
        with open(os.path.join(out, "answers.tsv"), "w", newline="\n") as handle:
            handle.write("source\tmark\tbase\tcandidate\n")
            for text, mark, a, b in rows:
                handle.write("%s\t%s\t%s\t%s\n" % (text.replace("\t", " "), mark, a.replace("\t", " "), b.replace("\t", " ")))
        print("evidence written: %s (sources/, answers.tsv, bracket_fuzz.py)" % os.path.abspath(out))


if __name__ == "__main__":
    main()
