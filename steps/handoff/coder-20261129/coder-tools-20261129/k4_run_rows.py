"""Run graph rows (lmxtool graph-check, three modes) for K4 on the baseline set and on the candidate set.

    python k4_run_rows.py BASELINE|CANDIDATE OUT_DIR NAME [NAME ...]

The row is  graph-check REPO STAGE BASE FRONTEND RUNTIME GRAPH OUT SOURCE EXPECTED 0 1 0 Main ; the source and the
expected file are taken from the candidate stage's tests/graph. One line per row: name, tool exit, verdict of each
mode, the AFTER values of int places of the native run. Exit 1 when any row's tool exit is not 0.
"""
import io
import os
import subprocess
import sys

CF = "C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01"
T = CF + "/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121"
STABLE = CF + "/sol-typed297-stable01"
STAGE = CF + "/coder-k4-build-01"
BASE = CF + "/cold-candidate48/full48/g2/frontend"
REPO = "C:/Nyasha_Planet/LMX"
SETS = {
    "BASELINE": (CF + "/sol-k4-caller01", STABLE + "/typed297-g/g2/tool/lmxtool-tool.exe", STABLE + "/typed297-g/g2/frontend/l2trans.exe",
                 STABLE + "/typed297-g/g2/runtime", STABLE + "/typed297-g2-graph/graph_trans-prod.exe"),
    "CANDIDATE": (STAGE, STABLE + "/typed297-g/g2/tool/lmxtool-tool.exe", STABLE + "/typed297-g/g2/frontend/l2trans.exe",
                  STAGE + "/coder-k4-rt01", STAGE + "/coder-k4-graph01/graph_trans-prod.exe"),
}


def after_values(path):
    if not os.path.isfile(path):
        return "-"
    values = []
    keep = False
    with io.open(path, encoding="utf-8", errors="replace") as handle:
        for line in handle:
            line = line.rstrip("\r\n")
            if line == "GRAPH-AFTER-BEGIN":
                keep = True
                continue
            if line == "GRAPH-AFTER-END":
                break
            if keep and (line.startswith("int: ") or line.startswith("size_t: ")):
                values.append(line)
    return " ".join(values) if values else "-"


def main():
    which, out, names = sys.argv[1], sys.argv[2], sys.argv[3:]
    stage, tool, frontend, runtime, graph = SETS[which]
    os.makedirs(out, exist_ok=True)
    failed = 0
    for name in names:
        row = "%s/%s-%s" % (out, which.lower()[:4], name)
        if os.path.exists(row):
            print("%s: output exists, skipped" % name)
            continue
        command = [tool, "0", "entry", "0", "--", "graph-check", REPO, stage, BASE, frontend, runtime, graph, row,
                   "%s/tests/graph/%s.lm3" % (STAGE, name), "%s/tests/graph/%s.expected" % (STAGE, name), "0", "1", "0", "Main"]
        done = subprocess.run(command, cwd=stage, capture_output=True, text=True, errors="replace")
        with io.open(row + ".log", "w", encoding="utf-8", newline="\n") as handle:
            handle.write(done.stdout)
            handle.write(done.stderr)
        verdicts = []
        for line in done.stdout.splitlines():
            parts = line.split()
            if len(parts) >= 4 and parts[0] == "GRAPH-CHECK":
                verdicts.append("%s=%s" % (parts[1], parts[3]))
        failed += done.returncode != 0
        print("%-34s exit %d | %s | native AFTER: %s" % (name, done.returncode, " ".join(verdicts), after_values(row + "/native/run.log")))
    raise SystemExit(1 if failed else 0)


if __name__ == "__main__":
    main()
