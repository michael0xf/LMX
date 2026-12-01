"""Run graph rows (lmxtool graph-check, three modes) for K3n on the baseline set or the candidate set.

    python k3n_run_rows.py BASELINE|CANDIDATE OUT_DIR NAME=EXIT=ANSWER [NAME=EXIT=ANSWER ...]
        (the name may carry no pin: NAME -> exit 0, answer 0)

The row is  graph-check REPO STAGE BASE FRONTEND RUNTIME GRAPH OUT SOURCE EXPECTED EXIT 1 ANSWER Main . The source
and the expected file are read from the stage that holds the fixtures (FIXTURE_STAGE). One line per row: name, tool
exit, verdict of each mode, the driver's line of each mode (the answer of the program and the expected one). Exit 1
when a row's output exists or the tool's exit is not 0.
"""
import io
import os
import subprocess
import sys

CF = "C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01"
STABLE = CF + "/sol-typed297-stable01/typed297-g/g2"
REPO = "C:/Nyasha_Planet/LMX"
BASE = CF + "/cold-candidate48/full48/g2/frontend"
CAND = CF + "/coder-k3n-build-01"
FIXTURE_STAGE = CAND
SETS = {
    # the accepted set of HEAD (K4): stage coder-k4-build-01
    "BASELINE": (CF + "/coder-k4-build-01", STABLE + "/tool/lmxtool-tool.exe", STABLE + "/frontend/l2trans.exe",
                 CF + "/coder-k4-build-01/coder-k4-rt01", CF + "/coder-k4-build-01/coder-k4-graph01/graph_trans-prod.exe"),
    "CANDIDATE": (CAND, CAND + "/coder-k3n-tool01/lmxtool-tool.exe", CAND + "/coder-k3n-feh01/l2trans.exe",
                  CAND + "/coder-k3n-rt02", CAND + "/coder-k3n-graph02/graph_trans-prod.exe"),
}
# the expected files: those of the fixture stage when they exist, else an empty file (exploration)
SETS["BASELINE"] = SETS["BASELINE"]


def block(path, tag):
    if not os.path.isfile(path):
        return None
    lines, keep = [], False
    with io.open(path, encoding="utf-8", errors="replace") as handle:
        for line in handle:
            line = line.rstrip("\r\n")
            if line == "GRAPH-%s-BEGIN" % tag:
                keep = True
                continue
            if line == "GRAPH-%s-END" % tag:
                break
            if keep:
                lines.append(line)
    return "\n".join(lines) + "\n" if lines else None


def driver_lines(path):
    if not os.path.isfile(path):
        return []
    with io.open(path, encoding="utf-8", errors="replace") as handle:
        return [line.strip() for line in handle if "l2_eternal_driver" in line or line.startswith("graph:")]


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
        source = "%s/tests/graph/%s.lm3" % (FIXTURE_STAGE, name)
        expected = "%s/tests/graph/%s.expected" % (FIXTURE_STAGE, name)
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
            parts2 = line.split()
            if len(parts2) >= 4 and parts2[0] == "GRAPH-CHECK":
                verdicts.append("%s=%s" % (parts2[1], parts2[3]))
        failed += done.returncode != 0
        drivers = "; ".join("%s: %s" % (mode, " | ".join(driver_lines("%s/%s/run.log" % (row, mode))))
                            for mode in ("interp", "native", "forced"))
        print("%-32s exit %d | %s\n    %s" % (name, done.returncode, " ".join(verdicts), drivers))
    print("rows %d, failed %d" % (len(sys.argv[3:]), failed))
    raise SystemExit(1 if failed else 0)


if __name__ == "__main__":
    main()
