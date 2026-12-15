# Working tool of coder: the hand-over names the check of the model lines of the prepared graph prints against the
# published reader (the mode `p0 FILE parts HOW` of the base set on the same fixtures). The numbers are read from the
# receipt, not typed: every prepared print must have found its equal among the reader's lines. The same replacement in
# from_coder.md and p0mix-a4/HANDOVER-A4.md; the text must be found exactly once.
#   python -I a4_handover_fix16.py REPO
import io
import os
import sys

repo = sys.argv[1]
A = repo + "/build2/coder-grammar-20261127/p0mix-a4/"
P = A + "prepared/tests/parser/current/"
receipt = A + "probe/model-check/model-check.out"
text = io.open(receipt, encoding="utf-8", errors="replace").read()
if "A4-MODEL-CHECK-END" not in text:
    raise SystemExit("A4-HANDOVER-FIX16-REFUSED: the receipt did not end")
reader = set()
for line in text.split("\n"):
    if "exit 0 | reader: PARTS " in line:
        # the line of the reader ends by ` moves V`, a count the receipt of the graph does not print
        reader.add(line.split("PARTS ", 1)[1].strip().split(" moves ")[0])
prints = sorted(name for name in os.listdir(P) if ".graph-" in name and name.endswith(".out"))
found = 0
missing = []
for name in prints:
    last = io.open(P + name, encoding="utf-8", errors="replace").read().rstrip("\n").split("\n")[-1]
    if not last.startswith("GRAPH-PARTS "):
        missing.append(name + ": the last line is not GRAPH-PARTS")
        continue
    if last[len("GRAPH-PARTS "):] in reader:
        found += 1
    else:
        missing.append(name + ": " + last)
if missing or not found:
    raise SystemExit("A4-HANDOVER-FIX16-REFUSED: %s" % missing)
print("model lines equal to the reader's line: %d of %d prints" % (found, len(prints)))
FILES = [repo + "/from_coder.md", A + "HANDOVER-A4.md"]
OLD = u"  `p0mix-a4/probe/apply-rehearsal/`); `a4_py.py` — репетиция на наборе `coder-p0a303` (тогда последнем опубликованном)\n"
NEW = (
    u"  `p0mix-a4/probe/apply-rehearsal/`); последние строки %d печатей `graph` (модель чтения, записана до всякого кандидата) —\n"
    u"  сверены в 02:46 SP со счётчиками опубликованного читателя (режим `p0 FILE parts HOW` набора `coder-p0a2f02` на тех же\n"
    u"  фикстурах: `parts`, `need-more`, `readings`, `equal`): равны на всех %d, `a4_model_check.sh`, расписка\n"
    u"  `p0mix-a4/probe/model-check/model-check.out`; `a4_py.py` — репетиция на наборе `coder-p0a303` (тогда последнем опубликованном)\n" % (found, found)
)
for path in FILES:
    body = io.open(path, encoding="utf-8", newline="").read()
    if body.count(OLD) != 1:
        raise SystemExit("A4-HANDOVER-FIX16-REFUSED: %s: the text is found %d times" % (path, body.count(OLD)))
    io.open(path, "w", encoding="utf-8", newline="").write(body.replace(OLD, NEW))
    print("written %s" % path[-40:])
