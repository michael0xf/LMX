# callers.py PRODUCT_C NAME (helper, 2 January 2027): lists every call line of the function NAME in a product's C file (indented lines only, so the
# definition and the prototypes are not counted) with the line number and the name of the function the call sits in (the last column-0 function header before it).
import re
import sys

src = open(sys.argv[1], encoding="utf-8", errors="replace").read().split("\n")
target = sys.argv[2]
header = re.compile(r"^[A-Za-z_][\w \*]*?\b(l_\w+)\s*\(")
cur = None
hits = 0
for i, line in enumerate(src, 1):
    m = header.match(line)
    if m and not line.rstrip().endswith(";"):
        cur = m.group(1)
    if line[:1] in (" ", "\t") and (target + "(") in line:
        hits += 1
        print("line %d in %s: %s" % (i, cur, line.strip()[:150]))
print("calls: %d" % hits)
