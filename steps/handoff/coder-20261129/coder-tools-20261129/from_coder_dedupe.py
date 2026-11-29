# Working tool of coder: remove the doubled heading of the 18:10 section of the hand-off file (the section file and the
# updater both wrote it).   python -I from_coder_dedupe.py FROM_CODER_MD
import io
import sys

path = sys.argv[1]
lines = io.open(path, encoding="utf-8").read().split("\n")
hits = [k for k, line in enumerate(lines) if line.startswith("## Состояние на 18:10 (")]
if len(hits) != 2 or lines[hits[0] + 1] != "" or lines[hits[1] + 1] != "":
    raise SystemExit("FROM-CODER-REFUSED: %r" % hits)
del lines[hits[1]:hits[1] + 2]
io.open(path, "w", encoding="utf-8", newline="\n").write("\n".join(lines))
print("removed the second heading of the 18:10 section")
