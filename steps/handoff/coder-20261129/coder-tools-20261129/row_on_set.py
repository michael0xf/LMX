"""Run one graph row (lmxtool graph-check, three modes) on an explicitly given set: for bisecting a row over the
built stages of earlier slices.

    python row_on_set.py SET_LABEL STAGE TOOL FE RT GRAPH FIXTURES_DIR OUT_DIR NAME EXIT ANSWER

FIXTURES_DIR holds NAME.lm3 and NAME.expected. One line: label, tool exit, verdict of each mode, the interpreter's
answer (`exit N` of a refused launch) and the driver's line. The row directory is made anew.
"""
import os
import re
import shutil
import subprocess
import sys

CF = "C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01"
REPO = "C:/Nyasha_Planet/LMX"
BASE = CF + "/cold-candidate48/full48/g2/frontend"


def read(path):
    return open(path, encoding="utf-8", errors="replace").read() if os.path.isfile(path) else ""


def main():
    label, stage, tool, fe, rt, graph, fixtures, out, name, code, answer = sys.argv[1:12]
    row = "%s/%s-%s" % (out, label, name)
    if os.path.exists(row):
        shutil.rmtree(row)
    os.makedirs(row)
    command = [tool, "0", "entry", "0", "--", "graph-check", REPO, stage, BASE, fe, rt, graph, row,
               "%s/%s.lm3" % (fixtures, name), "%s/%s.expected" % (fixtures, name), code, "1", answer, "Main"]
    done = subprocess.run(command, cwd=stage, capture_output=True, text=True, errors="replace")
    with open(row + ".log", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(done.stdout)
        handle.write(done.stderr)
    verdicts = []
    for line in done.stdout.splitlines():
        words = line.split()
        if len(words) >= 4 and words[0] == "GRAPH-CHECK":
            verdicts.append("%s=%s" % (words[1], words[3]))
    interp = read(row + "/interp.log")
    native = read(row + "/native/run.log")
    forced = read(row + "/forced/run.log")

    def answer_of(text):
        match = re.search(r"graph: run answered (\d+)", text)
        if match:
            return "answered " + match.group(1)
        match = re.search(r"l2_eternal_driver: exit (\d+), expected (\d+)", text)
        if match:
            return "driver exit %s expected %s" % (match.group(1), match.group(2))
        return "completed" if "42 checks, 0 roots" in text else "?"

    print("%-14s %-34s tool exit %d | %s | interp: %s | native: %s | forced: %s" % (
        label, name, done.returncode, " ".join(verdicts), answer_of(interp), answer_of(native), answer_of(forced)))


if __name__ == "__main__":
    main()
