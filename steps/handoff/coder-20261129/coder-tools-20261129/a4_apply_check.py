# Working tool of coder: the rehearsal of a4_apply.py on a SCRATCH copy of the corpus (the directory tests/parser/current
# exported from HEAD by `git archive` and a copy of p0mix-a4/prepared/ under the same relative path), never on the tree.
# It reads the result and tells whether the tool of the slice A4 does what the hand-over says: 25 files of the
# preparation under the corpus, 18 entries added, the entries before A4 and their text unchanged.
#   python -I a4_apply_check.py REPO TREE
import io
import json
import os
import subprocess
import sys

repo, tree = sys.argv[1:3]
prep = repo + "/build2/coder-grammar-20261127/p0mix-a4/prepared/"
corpus = tree + "/tests/parser/current/"
REL = "tests/parser/current/"
problems = []


def git(*words):
    return subprocess.run(["git", "-C", repo] + list(words), stdout=subprocess.PIPE, check=True).stdout


old_bytes = git("show", "HEAD:" + REL + "expectations.json")
new_bytes = io.open(corpus + "expectations.json", "rb").read()
old_text = old_bytes.decode("utf-8")
new_text = new_bytes.decode("utf-8")
old = json.loads(old_text)
new = json.loads(new_text)
if len(old) != 697:
    problems.append("the expectations of HEAD hold %d entries, expected 697" % len(old))
if len(new) != 715:
    problems.append("the written expectations hold %d entries, expected 715" % len(new))
if new[:len(old)] != old:
    problems.append("the entries before A4 are not the same list")
if not new_text.startswith(old_text[:-3] + ","):
    problems.append("the text before the added entries differs from the text of HEAD")
if b"\r" in new_bytes:
    problems.append("a CR in the written file")
if not new_text.endswith("\n]\n"):
    problems.append("the written file does not end by a line break")
with io.open(prep + "entries.json", encoding="utf-8") as handle:
    entries = json.load(handle)
if new[len(old):] != entries:
    problems.append("the added entries differ from the preparation")
names = sorted(os.listdir(prep + REL))
if len(names) != 25:
    problems.append("the preparation holds %d files, expected 25" % len(names))
for name in names:
    with io.open(prep + REL + name, "rb") as a, io.open(corpus + name, "rb") as b:
        if a.read() != b.read():
            problems.append("the bytes differ from the preparation: " + name)
head = set(git("ls-tree", "--name-only", "HEAD", REL).decode("utf-8").split("\n"))
added = sorted(name for name in os.listdir(corpus) if REL + name not in head)
if added != names:
    problems.append("the files added under the corpus are not the 25 of the preparation: %d added" % len(added))
# Only the added entries are asked for their files: the entries before A4 are the published ones, and some of them name
# sources and prints under other directories of the repository that the scratch export does not hold.
for entry in new[len(old):]:
    if not os.path.exists(corpus + entry["path"].split("/")[-1]):
        problems.append("an entry without its source: " + entry["path"])
    if entry.get("stdout_file") and not os.path.exists(corpus + entry["stdout_file"].split("/")[-1]):
        problems.append("an entry without its print: " + entry["stdout_file"])
graph = [entry for entry in new if "graph" in entry]
marks = [entry for entry in new if "boundaries" in str(entry.get("parts", ""))]
if len(graph) != 13 or len(marks) != 5:
    problems.append("entries with the property graph %d (expected 13), with boundaries %d (expected 5)" % (len(graph), len(marks)))
sources = [name for name in added if name.lower().endswith((".lmx", ".lm2", ".lm1", ".lm3"))]
prints = [name for name in added if name.endswith(".out")]
print("A4-APPLY-CHECK: entries %d (before A4 %d, added %d) | with the property graph %d | with boundaries %d | files added %d "
      "(sources %d, prints %d) | entries before A4 and their text unchanged: %s" % (
          len(new), len(old), len(new) - len(old), len(graph), len(marks), len(added), len(sources), len(prints),
          "yes" if not problems else "see the problems"))
if problems:
    print("A4-APPLY-CHECK: PROBLEMS %d" % len(problems))
    for item in problems:
        print("  - " + item)
else:
    print("A4-APPLY-CHECK: no problem")
sys.exit(1 if problems else 0)
