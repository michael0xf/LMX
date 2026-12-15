"""Run a graph row list through lmxtool graph-check on the baseline set (K3n part 1 as published, cbad3b912) or the
candidate set (K3n part 2, the tail of `return`).

    python k3n2_regress.py LIST.tsv OUT_ROOT BASELINE|CANDIDATE

A row is done when OUT_ROOT/<set>/<name>.verdict exists (the run can be resumed). Columns of the verdict file: tool
exit, verdict of each mode, the driver's lines of each mode, the AFTER block of each mode. The fixture texts and
expectations are read from the candidate stage (equal to the working tree of the slice for all 1419 files).
"""
import hashlib
import io
import os
import re
import subprocess
import sys

CF = "C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01"
FIXTURES = CF + "/coder-k3n2-build-01"
BASE = CF + "/cold-candidate48/full48/g2/frontend"
REPO = "C:/Nyasha_Planet/LMX"
SETS = {
    # K3n part 1 as published: the second chain of the slice (coder-k3n-r2-*)
    "BASELINE": (CF + "/coder-k3n-build-01", CF + "/coder-k3n-build-01/coder-k3n-r2-tool01/lmxtool-tool.exe",
                 CF + "/coder-k3n-build-01/coder-k3n-r2-feh01/l2trans.exe", CF + "/coder-k3n-build-01/coder-k3n-r2-rt02",
                 CF + "/coder-k3n-build-01/coder-k3n-r2-graph02/graph_trans-prod.exe"),
    "CANDIDATE": (FIXTURES, FIXTURES + "/coder-k3n2-tool01/lmxtool-tool.exe", FIXTURES + "/coder-k3n2-feh01/l2trans.exe",
                  FIXTURES + "/coder-k3n2-rt02", FIXTURES + "/coder-k3n2-graph02/graph_trans-prod.exe"),
}
MODES = ("interp", "native", "forced")


def after(path):
    if not os.path.isfile(path):
        return "-"
    with open(path, encoding="utf-8", errors="replace") as handle:
        match = re.search(r"GRAPH-AFTER-BEGIN\n(.*?)GRAPH-AFTER-END\n", handle.read(), re.S)
    return hashlib.sha256(match.group(1).encode("utf-8")).hexdigest()[:16] if match else "-"


def driver(path):
    if not os.path.isfile(path):
        return "-"
    with open(path, encoding="utf-8", errors="replace") as handle:
        for line in handle:
            match = re.search(r"l2_eternal_driver: (?:exit (\d+), expected (\d+)|(\d+) checks)", line)
            if match:
                if match.group(3):
                    return "ok"
                return "exit%s/expected%s" % (match.group(1), match.group(2))
    return "-"


def rows(path):
    with io.open(path, encoding="utf-8") as handle:
        for line in handle.read().splitlines()[1:]:
            if line.strip():
                name, kind, source, pin, entry = line.split("\t")
                yield name, kind, source, pin, entry


def run_set(list_path, out_root, which):
    stage, tool, frontend, runtime, graph = SETS[which]
    out = out_root + "/" + which.lower()
    os.makedirs(out, exist_ok=True)
    done = 0
    failed = []
    for name, kind, source, pin, entry in rows(list_path):
        verdict = "%s/%s.verdict" % (out, name)
        if os.path.exists(verdict):
            continue
        source_file = "%s/tests/graph/%s.lm3" % (FIXTURES, name)
        expected = "%s/tests/graph/%s.expected" % (FIXTURES, name)
        if not (os.path.isfile(source_file) and os.path.isfile(expected)):
            text = "MISSING fixture"
        else:
            row = "%s/%s" % (out, name)
            command = [tool, "0", "entry", "0", "--", "graph-check", REPO, stage, BASE, frontend, runtime, graph, row,
                       source_file, expected] + pin.split() + ([entry] if entry else [])
            done_run = subprocess.run(command, cwd=stage, capture_output=True, text=True, errors="replace")
            with io.open(row + ".log", "w", encoding="utf-8", newline="\n") as handle:
                handle.write(done_run.stdout)
                handle.write(done_run.stderr)
            verdicts = []
            for line in done_run.stdout.splitlines():
                parts = line.split()
                if len(parts) >= 4 and parts[0] == "GRAPH-CHECK":
                    verdicts.append("%s=%s" % (parts[1], parts[3]))
            text = "exit %d | %s | %s | %s" % (
                done_run.returncode, " ".join(verdicts),
                " ".join("%s:%s" % (mode, driver("%s/%s" % (row, "interp.log" if mode == "interp" else mode + "/run.log")))
                         for mode in MODES),
                " ".join("%s:%s" % (mode, after("%s/%s" % (row, "interp.log" if mode == "interp" else mode + "/run.log")))
                         for mode in MODES))
            if done_run.returncode != 0:
                failed.append(name)
        with io.open(verdict, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text + "\n")
        done += 1
    print("%s: %d rows run now, failed %d %s" % (which, done, len(failed), failed))
    raise SystemExit(1 if failed else 0)


def main():
    list_path, out_root, which = sys.argv[1:4]
    run_set(list_path, out_root, which)


if __name__ == "__main__":
    main()
