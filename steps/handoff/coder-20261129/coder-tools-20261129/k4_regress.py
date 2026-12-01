"""Run a K4 regression row list through lmxtool graph-check on the baseline set and on the candidate set.

    python k4_regress.py LIST.tsv OUT_ROOT SET [FIRST-COUNT]

SET is BASELINE or CANDIDATE. A row is done when OUT_ROOT/<set>/<name>.verdict exists (so the run can be resumed);
one line per row is printed and appended to OUT_ROOT/<set>.txt. Columns of the verdict file: tool exit, verdict of
each mode, sha256 of native/p.lm1 and forced/p.lm1. Rows whose source names the image sample also run on the
baseline, so that the two images can be compared byte for byte (compare mode):
    python k4_regress.py LIST.tsv OUT_ROOT COMPARE
prints, for every sample row, whether the native and the forced images are equal in the two sets.
"""
import hashlib
import io
import os
import re
import subprocess
import sys

CF = "C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01"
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


def sha(path):
    if not os.path.isfile(path):
        return "-"
    with open(path, "rb") as handle:
        return hashlib.sha256(handle.read()).hexdigest()


def rows(path):
    with io.open(path, encoding="utf-8") as handle:
        for line in handle.read().splitlines()[1:]:
            name, kind, source, pin, entry = line.split("\t")
            yield name, kind, source, pin, entry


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
        source_file = "%s/tests/graph/%s.lm3" % (STAGE, name)
        expected = "%s/tests/graph/%s.expected" % (STAGE, name)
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
            text = "exit %d | %s | native %s | forced %s" % (
                done_run.returncode, " ".join(verdicts), sha(row + "/native/p.lm1")[:16], sha(row + "/forced/p.lm1")[:16])
            if done_run.returncode != 0:
                failed.append(name)
        with io.open(verdict, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text + "\n")
        with io.open(out_root + "/" + which.lower() + ".txt", "a", encoding="utf-8", newline="\n") as handle:
            handle.write("%s\t%s\t%s\t%s\n" % (name, kind, pin, text))
        done += 1
        print("%-40s %-6s %-7s %s" % (name, kind, pin, text))
    print("%s: %d rows run now, failed so far %d %s" % (which, done, len(failed), failed))


def compare(list_path, out_root):
    same = differ = 0
    for name, kind, source, pin, entry in rows(list_path):
        if "image sample" not in source:
            continue
        base = "%s/baseline/%s" % (out_root, name)
        cand = "%s/candidate/%s" % (out_root, name)
        if not (os.path.isdir(base) and os.path.isdir(cand)):
            continue
        ok = all(sha("%s/%s/p.lm1" % (base, mode)) == sha("%s/%s/p.lm1" % (cand, mode)) for mode in ("native", "forced"))
        same += ok
        differ += not ok
        print("%-40s images %s (native %s, forced %s)" % (name, "EQUAL" if ok else "DIFFER", sha(cand + "/native/p.lm1")[:12], sha(cand + "/forced/p.lm1")[:12]))
    print("image sample: %d equal, %d differ" % (same, differ))
    raise SystemExit(1 if differ else 0)


def main():
    list_path, out_root, which = sys.argv[1:4]
    limit = int(sys.argv[4]) if len(sys.argv) > 4 else 0
    if which == "COMPARE":
        compare(list_path, out_root)
    else:
        run_set(list_path, out_root, which, limit)


if __name__ == "__main__":
    main()
