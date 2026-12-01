"""The complete list of the graph fixtures for the wide check (the decision of Sol of 2026-11-25: one full run of the
graph set on the final set of the wide border): every fixture of selfbuild/tests/graph with an expectation file.

    python g12_graph_list.py OUT.tsv OUT.sha256

A row's pin (`expected_exit runs answer [entry]`) is taken from the first list that holds it:
  1. the regression list of the small fixes (272 rows whose pins were run on two sets on 2026-11-25);
  2. the newest witness list with pins (declaration-form-name-not-looked-up-20261123/witness-rows.tsv);
  3. the graph baseline lists `steps/witnesses/*/graph-baseline.tsv`, the file touched last first;
  4. else `0 1 0` (a success expected): a row that refuses answers its letter all the same, and the verdict says so.
The third column of the list names the source of the pin. OUT.sha256 fixes the sources and the expectations (every
.lm3, .lm2 and .expected of the directory). Fixtures without an expectation file are counted apart.
"""
import hashlib
import io
import os
import subprocess
import sys

REPO = "C:/Nyasha_Planet/LMX"
GRAPH = REPO + "/selfbuild/tests/graph"
REGRESSION = ("C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/"
              "w21-7-smallfix-12-coder/regression.tsv")
WITNESS = "steps/witnesses/declaration-form-name-not-looked-up-20261123/witness-rows.tsv"


def pins():
    found = {}
    for line in io.open(REGRESSION, encoding="utf-8").read().splitlines()[1:]:
        r = line.split("\t")
        if len(r) >= 5:
            found[r[0]] = (r[3] + (" " + r[4] if r[4] else ""), "regression-272")
    for line in io.open(REPO + "/" + WITNESS, encoding="utf-8").read().splitlines()[1:]:
        r = line.split("\t")
        if len(r) >= 3 and r[2].split() and r[0] not in found:
            found[r[0]] = (r[2], "witness 2026-11-23")
    files = subprocess.run(["git", "-C", REPO, "ls-files", "steps/witnesses/*/graph-baseline.tsv"], capture_output=True,
                           text=True).stdout.split()
    dated = []
    for path in files:
        stamp = subprocess.run(["git", "-C", REPO, "log", "--format=%ct", "-n", "1", "--", path], capture_output=True,
                               text=True).stdout.strip()
        dated.append((int(stamp or 0), path))
    for _, path in sorted(dated, reverse=True):
        for line in io.open(REPO + "/" + path, encoding="utf-8").read().splitlines()[1:]:
            r = line.split("\t")
            if len(r) >= 4 and r[0] not in found:
                found[r[0]] = (" ".join(r[1:4]), os.path.basename(os.path.dirname(path)))
    return found


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def main():
    out, sums = sys.argv[1], sys.argv[2]
    known = pins()
    rows, no_expected, sources = [], [], {}
    for name in sorted(set(f.rsplit(".", 1)[0] for f in os.listdir(GRAPH) if f.endswith((".lm3", ".lm2")))):
        source = "%s/%s.lm3" % (GRAPH, name)
        if not os.path.isfile(source):
            source = "%s/%s.lm2" % (GRAPH, name)
        if not os.path.isfile("%s/%s.expected" % (GRAPH, name)):
            no_expected.append(name)
            continue
        pin, origin = known.get(name, ("0 1 0", "default"))
        words = pin.split()
        rows.append("\t".join([name, "graph " + origin, "graph", " ".join(words[:3]), words[3] if len(words) > 3 else ""]))
        sources[origin] = sources.get(origin, 0) + 1
    with io.open(out, "w", encoding="utf-8", newline="\n") as handle:
        handle.write("name\tkind\tsource\tpin\tentry\n" + "\n".join(rows) + "\n")
    lines = []
    for f in sorted(os.listdir(GRAPH)):
        if f.endswith((".lm3", ".lm2", ".expected")):
            lines.append("%s  tests/graph/%s\n" % (sha(GRAPH + "/" + f), f))
    with io.open(sums, "w", encoding="ascii", newline="\n") as handle:
        handle.write("".join(lines))
    print("rows with an expectation: %d; the pin from: %s; without an expectation: %d" % (len(rows), sorted(sources.items()), len(no_expected)))
    print("files fixed by SHA-256: %d; SHA-256 of the list: %s" % (len(lines), sha(out)[:16]))


if __name__ == "__main__":
    main()
