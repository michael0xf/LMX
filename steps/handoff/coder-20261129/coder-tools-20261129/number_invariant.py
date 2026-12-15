# Private debug copy of a generated C file: every emission of one invariant text gets its ordinal appended, so a run
# names the site that fired. Working tool of coder (2026-11-27); the copy is never committed.
#   python -I number_invariant.py IN_C OUT_C "TEXT"
import io
import sys

source, target, text = sys.argv[1], sys.argv[2], sys.argv[3]
data = io.open(source, encoding="utf-8", errors="replace").read()
needle = "lmx: invariant: " + text
count = data.count(needle)
out = []
pos = 0
number = 0
while True:
    at = data.find(needle, pos)
    if at < 0:
        out.append(data[pos:])
        break
    out.append(data[pos:at + len(needle)])
    number += 1
    out.append(" #%d" % number)
    pos = at + len(needle)
io.open(target, "w", encoding="utf-8", newline="").write("".join(out))
print("sites numbered:", number)
