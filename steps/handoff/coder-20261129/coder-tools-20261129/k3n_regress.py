"""Run a graph row list through lmxtool graph-check on the baseline set (HEAD, K4) or the candidate set (K3n).

    python k3n_regress.py LIST.tsv OUT_ROOT BASELINE|CANDIDATE [FIRST-COUNT]
    python k3n_regress.py LIST.tsv OUT_ROOT COMPARE        (verdicts and AFTER blocks of the two sets, row by row)

A row is done when OUT_ROOT/<set>/<name>.verdict exists (the run can be resumed). Columns of the verdict file: tool
exit, verdict of each mode, sha256 of native/p.lm1 and forced/p.lm1, the driver's lines of each mode.
"""
import hashlib
import io
import os
import re
import subprocess
import sys

CF = "C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01"
STABLE = CF + "/sol-typed297-stable01/typed297-g/g2"
FIXTURES = CF + "/coder-k3n-build-01"
BASE = CF + "/cold-candidate48/full48/g2/frontend"
REPO = "C:/Nyasha_Planet/LMX"
SETS = {
    "BASELINE": (CF + "/coder-k4-build-01", STABLE + "/tool/lmxtool-tool.exe", STABLE + "/frontend/l2trans.exe",
                 CF + "/coder-k4-build-01/coder-k4-rt01", CF + "/coder-k4-build-01/coder-k4-graph01/graph_trans-prod.exe"),
    "CANDIDATE": (FIXTURES, FIXTURES + "/coder-k3n-tool01/lmxtool-tool.exe", FIXTURES + "/coder-k3n-feh01/l2trans.exe",
                  FIXTURES + "/coder-k3n-rt02", FIXTURES + "/coder-k3n-graph02/graph_trans-prod.exe"),
}
MODES = ("interp", "native", "forced")


def sha(path):
    if not os.path.isfile(path):
        return "-"
    with open(path, "rb") as handle:
        return hashlib.sha256(handle.read()).hexdigest()


def rows(path):
    with io.open(path, encoding="utf-8") as handle:
        for line in handle.read().splitlines()[1:]:
            if line.strip():
                name, kind, source, pin, entry = line.split("\t")
                yield name, kind, source, pin, entry


def after(path):
    if not os.path.isfile(path):
        return "-"
    with io.open(path, encoding="utf-8", errors="replace") as handle:
        match = re.search(r"GRAPH-AFTER-BEGIN\n(.*?)GRAPH-AFTER-END\n", handle.read(), re.S)
    return hashlib.sha256(match.group(1).encode("utf-8")).hexdigest()[:16] if match else "-"


def driver(path):
    if not os.path.isfile(path):
        return "-"
    with io.open(path, encoding="utf-8", errors="replace") as handle:
        for line in handle:
            match = re.search(r"l2_eternal_driver: (?:exit (\d+), expected (\d+)|(\d+) checks)", line)
            if match:
                if match.group(3):
                    return "ok"
                return "exit%s/expected%s" % (match.group(1), match.group(2))
    return "-"


def run_set(list_path, out_root, which, limit):
    stage, tool, frontend, runtime, graph = SETS[which]
    out = out_root + "/" + which.lower()
    os.makedirs(out, exist_ok=True)
    done = 0
    failed = []
    for name, kind, source, pin, entry in rows(list_path):
        verdict = "%s/%s.verdict" % (out, name)
        if os.path.exists(verdict):
            continue
        if limit and done >= limit:
            break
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
        with io.open(out_root + "/" + which.lower() + ".txt", "a", encoding="utf-8", newline="\n") as handle:
            handle.write("%s\t%s\t%s\t%s\n" % (name, kind, pin, text))
        done += 1
    print("%s: %d rows run now, failed so far %d %s" % (which, done, len(failed), failed))


def compare(list_path, out_root):
    same = changed = 0
    for name, kind, source, pin, entry in rows(list_path):
        base = "%s/baseline/%s.verdict" % (out_root, name)
        cand = "%s/candidate/%s.verdict" % (out_root, name)
        if not (os.path.isfile(base) and os.path.isfile(cand)):
            print("%-34s MISSING VERDICT" % name)
            continue
        b = open(base, encoding="utf-8").read().strip()
        c = open(cand, encoding="utf-8").read().strip()
        # the answers (exit of each mode) and the AFTER blocks must agree; the pins may differ for the new rows
        def answers(text):
            return re.search(r"\| ([^|]*ok[^|]*|[^|]*exit\d+[^|]*) \| ([^|]*)$", text).groups()
        ba, ca = answers(b), answers(c)
        agree = ba == ca
        same += agree
        changed += not agree
        print("%-34s %s %s | %s\n%-34s   candidate %s | %s" % (
            name, "SAME " if agree else "DIFF ", " | ".join(ba), pin, "", " | ".join(ca)))
    print("rows: %d with the same answers and AFTER blocks, %d different" % (same, changed))
    raise SystemExit(1 if changed else 0)


def main():
    list_path, out_root, which = sys.argv[1:4]
    limit = int(sys.argv[4]) if len(sys.argv) > 4 else 0
    if which == "COMPARE":
        compare(list_path, out_root)
    else:
        run_set(list_path, out_root, which, limit)


if __name__ == "__main__":
    main()
