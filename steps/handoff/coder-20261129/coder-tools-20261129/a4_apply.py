# Working tool of coder: the prepared cases of the slice P0/MIX A4 (p0mix-a4/prepared/, written by a4_controls.py
# before any candidate of A4 ran) go into the parser corpus and its expectations. A source or a print of the same name
# that exists with other bytes stops the tool before anything is written. The modules of A4 are applied apart, by
# `git apply` of p0mix-a4/patch/a4-dry.patch (the tree with the published follow-up of A2 is its base).
#   python -I a4_apply.py REPO
import io
import json
import os
import sys

repo = sys.argv[1]
PREP = repo + "/build2/coder-grammar-20261127/p0mix-a4/prepared/"
SRC = PREP + "tests/parser/current/"
DST = repo + "/tests/parser/current/"


def refuse(message):
    raise SystemExit("A4-APPLY-REFUSED: " + message)


with io.open(PREP + "entries.json", encoding="utf-8") as handle:
    entries = json.load(handle)
if len(entries) != 18:
    refuse("the preparation holds %d entries, expected 18" % len(entries))
names = sorted(os.listdir(SRC))
if len(names) != 25:
    refuse("the preparation holds %d files, expected 25" % len(names))
for name in names:
    if os.path.exists(DST + name):
        with io.open(SRC + name, "rb") as a, io.open(DST + name, "rb") as b:
            if a.read() != b.read():
                refuse("a file of the name exists with other bytes: " + name)
with io.open(DST + "expectations.json", encoding="utf-8") as handle:
    data = json.load(handle)
known = {(e.get("path"), str(e.get("parts")), str(e.get("graph"))) for e in data}
fresh = [e for e in entries if (e["path"], str(e.get("parts")), str(e.get("graph"))) not in known]
for name in names:
    if not os.path.exists(DST + name):
        with io.open(SRC + name, "rb") as a, io.open(DST + name, "wb") as b:
            b.write(a.read())
data.extend(fresh)
with io.open(DST + "expectations.json", "w", encoding="utf-8", newline="\n") as handle:
    handle.write(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
print("A4-APPLIED: %d files of the preparation under tests/parser/current; %d entries added (expectations %d)" % (
    len(names), len(fresh), len(data)))
print("next: git apply p0mix-a4/patch/a4-dry.patch; inputs_rehash.py selfbuild src/l2src/l2_graph_tool.lm2 tools/suite.lm2; the stage; the chain")
