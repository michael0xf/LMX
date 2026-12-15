# Working tool of coder: the guillemets of a note are for the author's words only. This tool reports every «…» of the
# files given with its context, and replaces the pairs whose text is listed by the words given after `--`.
#   python -I unquote.py FILE [-- TEXT ...]
import io
import sys

path = sys.argv[1]
text = io.open(path, encoding="utf-8", newline="").read()
pairs = []
at = 0
while True:
    start = text.find(chr(171), at)
    if start < 0:
        break
    end = text.find(chr(187), start)
    if end < 0:
        break
    pairs.append((start, end + 1, text[start + 1:end].strip()))
    at = end + 1
if "--" in sys.argv:
    words = sys.argv[sys.argv.index("--") + 1:]
    for start, end, inner in reversed(pairs):
        if inner in words:
            text = text[:start] + "`" + inner + "`" + text[end:]
    io.open(path, "w", encoding="utf-8", newline="").write(text)
    print("replaced %d of %d pairs" % (sum(1 for _, _, inner in pairs if inner in words), len(pairs)))
for _, _, inner in pairs:
    print("  «%s»" % inner[:90])
bad = [hex(ord(c)) for c in text if ord(c) == 0xAD or 0x3400 <= ord(c) <= 0x9FFF or 0x3040 <= ord(c) <= 0x30FF or 0xAC00 <= ord(c) <= 0xD7AF]
print("stray characters: %d | chars %d" % (len(bad), len(text)))
