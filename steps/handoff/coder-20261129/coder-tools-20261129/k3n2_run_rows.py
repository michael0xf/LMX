"""Run graph rows (lmxtool graph-check, three modes) for K3n part 2 on the candidate set (the stage of the slice).

    python k3n2_run_rows.py OUT_DIR NAME[=EXIT=ANSWER] ...

The row is  graph-check REPO STAGE BASE FRONTEND RUNTIME GRAPH OUT SOURCE EXPECTED EXIT 1 ANSWER Main . Without an
expected file of a fixture (exploration) an empty one is used. One line per row: name, tool exit, verdict of each
mode, the interpreter's exit letter and the AFTER hashes of the three modes. Exit 1 when a row's output exists or the
tool's exit is not 0.
"""
import hashlib
import io
import os
import re
import subprocess
import sys

CF = "C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01"
REPO = "C:/Nyasha_Planet/LMX"
BASE = CF + "/cold-candidate48/full48/g2/frontend"
SETS = {
    "CANDIDATE": (CF + "/coder-k3n2-build-01", CF + "/coder-k3n2-build-01/coder-k3n2-tool01/lmxtool-tool.exe",
                  CF + "/coder-k3n2-build-01/coder-k3n2-feh01/l2trans.exe", CF + "/coder-k3n2-build-01/coder-k3n2-rt02",
                  CF + "/coder-k3n2-build-01/coder-k3n2-graph02/graph_trans-prod.exe"),
    # the accepted set of part 1: to show the answers before this slice
    "BASELINE": (CF + "/coder-k3n-build-01", CF + "/coder-k3n-build-01/coder-k3n-r2-tool01/lmxtool-tool.exe",
                 CF + "/coder-k3n-build-01/coder-k3n-r2-feh01/l2trans.exe", CF + "/coder-k3n-build-01/coder-k3n-r2-rt02",
                 CF + "/coder-k3n-build-01/coder-k3n-r2-graph02/graph_trans-prod.exe"),
}
FIXTURES = CF + "/coder-k3n2-build-01/tests/graph"
MODES = ("interp", "native", "forced")


def read(path):
    return io.open(path, encoding="utf-8", errors="replace").read() if os.path.isfile(path) else ""


def after(text):
    match = re.search(r"GRAPH-AFTER-BEGIN\n(.*?)GRAPH-AFTER-END\n", text, re.S)
    return hashlib.sha256(match.group(1).encode("utf-8")).hexdigest()[:16] if match else "-"


def letter(text):
    match = re.search(r"l2_eternal_driver: exit (\d+), expected", text)
    if match:
        return "exit" + match.group(1)
    return "ok" if "42 checks, 0 roots" in text else "?"


def main():
    which, out = sys.argv[1], sys.argv[2]
    stage, tool, frontend, runtime, graph = SETS[which]
    os.makedirs(out, exist_ok=True)
    failed = 0
    for item in sys.argv[3:]:
        parts = item.split("=")
        name = parts[0]
        code = int(parts[1]) if len(parts) > 1 else 0
        answer = parts[2] if len(parts) > 2 else "0"
        row = "%s/%s-%s" % (out, which.lower()[:4], name)
        if os.path.exists(row):
            print("%-32s output exists, skipped" % name)
            failed += 1
            continue
        source = "%s/%s.lm3" % (FIXTURES, name)
        expected = "%s/%s.expected" % (FIXTURES, name)
        if not os.path.isfile(expected):
            expected = row + ".empty"
            os.makedirs(row, exist_ok=True)
            open(expected, "wb").close()
        command = [tool, "0", "entry", "0", "--", "graph-check", REPO, stage, BASE, frontend, runtime, graph, row,
                   source, expected, str(code), "1", answer, "Main"]
        done = subprocess.run(command, cwd=stage, capture_output=True, text=True, errors="replace")
        with io.open(row + ".log", "w", encoding="utf-8", newline="\n") as handle:
            handle.write(done.stdout)
            handle.write(done.stderr)
        verdicts = []
        for line in done.stdout.splitlines():
            words = line.split()
            if len(words) >= 4 and words[0] == "GRAPH-CHECK":
                verdicts.append("%s=%s" % (words[1], words[3]))
        texts = [read("%s/interp.log" % row), read("%s/native/run.log" % row), read("%s/forced/run.log" % row)]
        afters = [after(text) for text in texts]
        line = "%-30s exit %d | %s | interp %s | AFTER equal in the three modes: %s" % (
            name, done.returncode, " ".join(verdicts), letter(texts[0]), "yes" if afters[0] == afters[1] == afters[2] else "NO")
        print(line)
        with io.open(row + ".after", "w", encoding="utf-8", newline="\n") as handle:
            match = re.search(r"GRAPH-AFTER-BEGIN\n(.*?)GRAPH-AFTER-END\n", texts[0], re.S)
            handle.write(match.group(1) if match else "")
        failed += done.returncode != 0
    print("rows %d, failed %d" % (len(sys.argv[3:]), failed))
    raise SystemExit(1 if failed else 0)


if __name__ == "__main__":
    main()
