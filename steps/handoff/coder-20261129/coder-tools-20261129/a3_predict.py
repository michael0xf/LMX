# Working tool of coder for the slice P0/MIX A3: a TEXT scan (not the parser) that predicts which source files of the
# roots the rule of the slice can touch, so that the differences of the corpus read whole (base against candidate) are
# classified before they are seen:
#   empty  -- a surface prefix `c.` or `py.` at a place a token can start, followed at once by the end, a line break, a
#             space, a top boundary or an index bracket: the base accepts it or reads it apart, the candidate refuses it
#             with its one message;
#   py     -- `py.` followed by a word byte: refused by the base (the dot before a designator), read like `c.` by the
#             candidate.
#   python -I a3_predict.py OUT_TSV ROOT [ROOT ...]
import io
import os
import re
import sys

SUFFIXES = (".lm2", ".lm1", ".lm3", ".lmx")
STARTS = (r"(?<![A-Za-z0-9_`.\\])")
EMPTY = re.compile(STARTS + r"(?:c|py)\.(?=[\s()\[\]:;,#{}]|\Z)")
PY = re.compile(STARTS + r"py\.(?=[A-Za-z0-9_\\`\"'])")


def main():
    out_path = sys.argv[1]
    roots = sys.argv[2:]
    files = []
    for root in roots:
        for folder, _, names in os.walk(root):
            if os.sep + "build2" in folder:
                continue
            for name in names:
                if name.lower().endswith(SUFFIXES):
                    files.append(os.path.join(folder, name))
    files.sort()
    empty = py = both = 0
    with io.open(out_path, "w", encoding="utf-8", newline="\n") as out:
        for path in files:
            with io.open(path, "rb") as handle:
                text = handle.read().decode("utf-8", "replace")
            hits_empty = len(EMPTY.findall(text))
            hits_py = len(PY.findall(text))
            if hits_empty or hits_py:
                out.write("%s\t%d\t%d\n" % (path.replace(os.sep, "/"), hits_empty, hits_py))
            empty += 1 if hits_empty else 0
            py += 1 if hits_py else 0
            both += 1 if hits_empty and hits_py else 0
    print("A3-PREDICT files %d | with an empty `c.` tail %d | with a `py.` form %d | with both %d" % (len(files), empty, py, both))
    return 0


if __name__ == "__main__":
    sys.exit(main())
