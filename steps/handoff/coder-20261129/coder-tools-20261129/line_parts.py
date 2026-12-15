# Working tool of coder: print the parts of long lines of a source that hold the given words, with context.
#   python -I line_parts.py FILE FROM_LINE TO_LINE WORD [WORD ...]
import io
import sys

path, first, last = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
words = sys.argv[4:]
with io.open(path, encoding="utf-8", errors="replace") as handle:
    lines = handle.read().split("\n")
for number in range(first, last + 1):
    line = lines[number - 1]
    if line.strip() == "":
        continue
    if len(line) < 200 and not words:
        print("%d: %s" % (number, line))
        continue
    hits = []
    for word in words:
        start = 0
        while True:
            at = line.find(word, start)
            if at < 0:
                break
            hits.append(at)
            start = at + len(word)
    if not hits:
        if len(line) < 200:
            print("%d: %s" % (number, line))
        continue
    hits.sort()
    shown = []
    for at in hits:
        lo, hi = max(0, at - 160), min(len(line), at + 420)
        if shown and lo <= shown[-1][1]:
            shown[-1][1] = max(shown[-1][1], hi)
        else:
            shown.append([lo, hi])
    print("%d: (line length %d, %d hits)" % (number, len(line), len(hits)))
    for lo, hi in shown:
        print("    ...%s..." % line[lo:hi].replace("\n", "\\n"))
