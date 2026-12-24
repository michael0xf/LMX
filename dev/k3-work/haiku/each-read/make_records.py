# make_records.py SRC TREE (haiku, 24 December 2026): copies the sources of the head-line probe into TREE/tests/parser/current/ and writes the
# parser-set reference with one record per source. Format as the reference of the parser set: the header line `== index path-bytes expected-bytes`
# followed by six zeros (mode split offset line phase catalogue), then the path (path-bytes, no line feed) immediately followed by the expected text.
# The expected text is a dummy (x line feed), so every record is printed with what the Reader read.
import os, sys
SRC, TREE = sys.argv[1], sys.argv[2]
dst = os.path.join(TREE, "tests", "parser", "current")
os.makedirs(dst, exist_ok=True)
names = sorted(f for f in os.listdir(SRC) if f.endswith(".lmx"))
out = []
for i, n in enumerate(names):
    data = open(os.path.join(SRC, n), "rb").read()
    open(os.path.join(dst, n), "wb").write(data)
    path = "tests/parser/current/" + n
    expected = b"x\n"
    out.append("== %d %d %d 0 0 0 0 0 0\n" % (i, len(path.encode()), len(expected)))
    out.append(path + expected.decode())
ref = os.path.join(TREE, "lmx-dev", "kernel-3", "tests", "parser-set-reference.txt")
open(ref, "w", encoding="utf-8", newline="\n").write("".join(out))
print("records", len(names), "reference", ref)
