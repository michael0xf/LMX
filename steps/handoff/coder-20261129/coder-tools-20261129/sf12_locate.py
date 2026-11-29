"""Find the statement where the interpreter of a red row stops: keep the first N statements of a line range of the
fixture, drop the rest, run the variant in the interpreter on both sets and read the interpreter's exit letter.

    python sf12_locate.py NAME FIRST LAST OUT_DIR

FIRST..LAST (1-based, inclusive) is the range of the statements that are cut; the first N of them stay. The variant
keeps the fixture's own expectation file; only the interpreter's letter is read (`l2_eternal_driver: exit N,
expected 0` or `42 checks, 0 roots`).
"""
import io
import os
import re
import subprocess
import sys

CF = "C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01"
BASE = CF + "/cold-candidate48/full48/g2/frontend"
REPO = "C:/Nyasha_Planet/LMX"
SETS = {
    "baseline": (CF + "/coder-k5-build-01", CF + "/coder-k5-build-01/coder-k5-tool01/lmxtool-tool.exe",
                 CF + "/coder-k5-build-01/coder-k5-feh01/l2trans.exe", CF + "/coder-k5-build-01/coder-k5-rt02",
                 CF + "/coder-k5-build-01/coder-k5-graph02/graph_trans-prod.exe"),
    "candidate": (CF + "/coder-sf12-build-01", CF + "/coder-sf12-build-01/coder-sf12-tool01/lmxtool-tool.exe",
                  CF + "/coder-sf12-build-01/coder-sf12-feh01/l2trans.exe", CF + "/coder-sf12-build-01/coder-sf12-rt02",
                  CF + "/coder-sf12-build-01/coder-sf12-graph02/graph_trans-prod.exe"),
}


def letter(path):
    """The interpreter's answer: the tool's line `graph: run answered N` (the driver's `42 checks, 0 roots` only says
    that the answer equals the expected one, whatever it is)."""
    if not os.path.isfile(path):
        return "-"
    with io.open(path, encoding="utf-8", errors="replace") as handle:
        text = handle.read()
    match = re.search(r"graph: run answered (\d+)", text)
    return match.group(1) if match else "?"


def main():
    name, first, last, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    fixtures = sys.argv[5] if len(sys.argv) > 5 else CF + "/coder-sf12-build-01/tests/graph"
    source = "%s/%s.lm3" % (fixtures, name)
    if not os.path.isfile(source):
        source = "%s/%s.lm2" % (fixtures, name)
    lines = io.open(source, encoding="utf-8").read().split("\n")
    os.makedirs(out, exist_ok=True)
    for keep in range(0, last - first + 2):
        text = lines[:first - 1] + lines[first - 1:first - 1 + keep] + lines[last:]
        variant = "%s/%s-keep%02d" % (out, name, keep)
        with io.open(variant + ".lm3", "w", encoding="utf-8", newline="\n") as handle:
            handle.write("\n".join(text))
        answers = []
        for which, (stage, tool, frontend, runtime, graph) in sorted(SETS.items()):
            row = variant + "-" + which
            command = [tool, "0", "entry", "0", "--", "graph-check", REPO, stage, BASE, frontend, runtime, graph, row,
                       variant + ".lm3", "%s/%s.expected" % (fixtures, name), "1", "1", "3"]
            done = subprocess.run(command, cwd=stage, capture_output=True, text=True, errors="replace")
            with io.open(row + ".log", "w", encoding="utf-8", newline="\n") as handle:
                handle.write(done.stdout)
                handle.write(done.stderr)
            answers.append("%s=%s" % (which, letter(row + "/interp.log")))
        kept = lines[first - 1 + keep - 1].strip() if keep else "(nothing of the range)"
        print("keep %2d: %-22s | last kept: %s" % (keep, " ".join(answers), kept[:90]))


if __name__ == "__main__":
    main()
