# One refused case of the parser suite, written with its expectation fixed by a decision (not by a run): the source
# and the entry of tests/parser/current/expectations.json. Refuses an existing path. The entry is checked afterwards
# against the Graph producer given (the candidate must give exactly the diagnostic; the base may differ -- both
# answers are printed for the comparative receipt). Working tool of coder (2026-11-28).
#   python -I suite_add_refusal.py REPO NAME SOURCE_TEXT DIAGNOSTIC AUTHORITY GRAPH_CANDIDATE [GRAPH_BASE]
import io
import json
import os
import re
import subprocess
import sys


def answer(graph, path):
    done = subprocess.run([graph, "0", "entry", "0", "--", "p0", path], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    err = done.stderr.replace(b"\r\n", b"\n").decode("utf-8", "replace")
    found = re.search(r"P0 parse error (\d+) at (\d+):(\d+): (.*)", err)
    return "exit %d | %s" % (done.returncode, ("%s@%s:%s %s" % found.groups()) if found else "no diagnostic")


def main():
    repo, name, text, diagnostic, authority = sys.argv[1:6]
    graphs = sys.argv[6:]
    text = text.replace("\\n", "\n")
    folder = os.path.join(repo, "tests", "parser", "current")
    source = os.path.join(folder, name + ".lmx")
    rel = "tests/parser/current/" + name + ".lmx"
    if os.path.exists(source):
        raise SystemExit("exists: " + source)
    data = json.load(io.open(os.path.join(folder, "expectations.json"), encoding="utf-8"))
    if rel in {entry["path"] for entry in data}:
        raise SystemExit("the expectations hold " + rel)
    io.open(source, "w", encoding="utf-8", newline="\n").write(text)
    data.append({"path": rel, "exit": 1, "authority": authority, "diagnostic": diagnostic})
    io.open(os.path.join(folder, "expectations.json"), "w", encoding="utf-8", newline="\n").write(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    print("written %s | `%s` | fixed expectation %s | expectations %d entries" % (rel, text.strip(), diagnostic, len(data)))
    for graph in graphs:
        print("  %s: %s" % (os.path.basename(os.path.dirname(os.path.dirname(graph))), answer(graph, source)))


if __name__ == "__main__":
    main()
