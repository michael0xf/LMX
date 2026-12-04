"""Make the line ends of text files LF (the author's rule: LF everywhere, working tree and index; tools/check_docs.py).

    python -I -B dev/pointer_forms/coder/p2911/lf_fix.py FILE [FILE ...]

coder, 4 December 2026. For receipts that Windows tools wrote with CRLF. A file with no CR is left untouched.
"""
import sys

CR = bytes([13])
LF = bytes([10])

changed = 0
for name in sys.argv[1:]:
    data = open(name, "rb").read()
    if CR not in data:
        continue
    fixed = data.replace(CR + LF, LF).replace(CR, LF)
    open(name, "wb").write(fixed)
    changed += 1
    print("LF: %s (%d -> %d bytes)" % (name, len(data), len(fixed)))
print("files changed: %d of %d" % (changed, len(sys.argv) - 1))
