"""The supplement to the regression list of the two small fixes (plan 29.3, д1 and д2): the fixtures the first list
does not hold that the fixes can touch.

    python sf12_supplement_list.py HAVE.tsv OUT.tsv

- д1 (the printer's branch of a reference to data): every fixture that declares a reference to data (`@: name int`)
  and every fixture whose expectation prints one (`@: name int @target`);
- д2 (the binding of the fields of the arguments Structure in lmx_graph_launch_value): every fixture with a recorded
  expected answer 5 -- a miss that answered 5 can answer 3 now.
A row's pin is taken from the first list that holds it: the newest witness list with pins
(declaration-form-name-not-looked-up-20261123/witness-rows.tsv: name, class, pin, before, after), then the graph
baseline lists `steps/witnesses/*/graph-baseline.tsv` (name, exit, runs, answer, verdict; the newest file wins), else
`0 1 0` (a success expected; a row that refuses answers its letter all the same, and the two sets are compared by
the answer and the AFTER blocks). Fixtures without an expectation file are listed apart: they are not graph-check rows
with an AFTER block.
"""
import glob
import io
import os
import re
import subprocess
import sys

REPO = "C:/Nyasha_Planet/LMX"
GRAPH = REPO + "/selfbuild/tests/graph"
WITNESS = REPO + "/steps/witnesses/declaration-form-name-not-looked-up-20261123/witness-rows.tsv"


def pins():
    found = {}
    for line in io.open(WITNESS, encoding="utf-8").read().splitlines()[1:]:
        r = line.split("\t")
        if len(r) >= 3 and r[2].split():
            found[r[0]] = r[2]
    baselines = subprocess.run(["git", "-C", REPO, "log", "--format=%ct", "-n", "1", "--name-only", "--",
                                "steps/witnesses/*/graph-baseline.tsv"], capture_output=True, text=True).stdout
    # every graph-baseline list by the commit that touched it last: the newest wins
    files = subprocess.run(["git", "-C", REPO, "ls-files", "steps/witnesses/*/graph-baseline.tsv"], capture_output=True,
                           text=True).stdout.split()
    dated = []
    for path in files:
        stamp = subprocess.run(["git", "-C", REPO, "log", "--format=%ct", "-n", "1", "--", path], capture_output=True,
                               text=True).stdout.strip()
        dated.append((int(stamp or 0), path))
    order = []
    for _, path in sorted(dated):
        for line in io.open(REPO + "/" + path, encoding="utf-8").read().splitlines()[1:]:
            r = line.split("\t")
            if len(r) >= 4 and r[0] not in found:
                found[r[0]] = " ".join(r[1:4])
                order.append((r[0], os.path.basename(os.path.dirname(path))))
    return found, dict(order)


def main():
    have = set(line.split("\t")[0] for line in io.open(sys.argv[1], encoding="utf-8").read().splitlines()[1:] if line.strip())
    pins_all, origin = pins()
    rows, no_expected = [], []
    for name in sorted(set(f.rsplit(".", 1)[0] for f in os.listdir(GRAPH) if f.endswith((".lm3", ".lm2")))):
        if name in have:
            continue
        source = "%s/%s.lm3" % (GRAPH, name)
        if not os.path.isfile(source):
            source = "%s/%s.lm2" % (GRAPH, name)
        expected = "%s/%s.expected" % (GRAPH, name)
        text = io.open(source, encoding="utf-8", errors="replace").read()
        declares = re.search(r"^\s*@: [A-Za-z_][A-Za-z0-9_]* int( |$)", text, re.M) is not None
        prints = os.path.isfile(expected) and re.search(r"^\s*@: [^ ]+ int @", io.open(expected, encoding="utf-8", errors="replace").read(), re.M)
        words = pins_all.get(name, "0 1 0").split()
        pin = " ".join(words[:3])
        entry = words[3] if len(words) > 3 else ""
        answer = words[2] if len(words) >= 3 else ""
        if not os.path.isfile(expected):
            if declares or answer == "5":
                no_expected.append((name, pin, "declares" if declares else "", origin.get(name, "")))
            continue
        if declares or prints or answer == "5":
            why = []
            if declares:
                why.append("d1:declares")
            if prints:
                why.append("d1:prints")
            if answer == "5":
                why.append("d2:expects 5")
            rows.append("\t".join([name, "sf12 supplement (" + ", ".join(why) + ")", "sf12", pin, entry]))
    with io.open(sys.argv[2], "w", encoding="utf-8", newline="\n") as handle:
        handle.write("name\tkind\tsource\tpin\tentry\n" + "\n".join(rows) + "\n")
    print("supplement rows: %d; without an expectation (not run): %s" % (len(rows), no_expected))
    for row in rows:
        r = row.split("\t")
        print("%-40s %-10s %-5s %s" % (r[0], r[3], r[4], r[1]))


if __name__ == "__main__":
    main()
