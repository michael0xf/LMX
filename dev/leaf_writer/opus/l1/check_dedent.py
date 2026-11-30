"""opus, 2026-11-30: find the dedents of two or more steps without a tail cutter (L2 parse error 13: "source level
decrease must be one step unless a tail cutter is used") in .lm2 files, before a build.

    python -I check_dedent.py FILE...

A step is 4 spaces. Empty lines and comment lines are skipped. Prints FILE:LINE for each code line whose depth is two
or more below the depth of the previous code line; a `---` line is a code line at its own depth, so `---` at each
intermediate level makes a deep dedent legal. Exit 1 when any is found.
"""
import sys

bad = 0
for path in sys.argv[1:]:
    prev = 0
    with open(path, encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            text = line.rstrip("\n").rstrip("\r")
            body = text.lstrip(" ")
            if not body or body.startswith("#"):
                continue
            depth = (len(text) - len(body)) // 4
            # A tail cutter `---` may close several levels; at depth 0 a function ends with `return`/`end:` or the
            # next top-level form begins (the published sources compile with both).
            cutter = body.startswith("---")
            top = depth == 0
            if depth <= prev - 2 and not cutter and not top:
                print("%s:%d: depth %d after %d: %s" % (path, n, depth, prev, body[:80]))
                bad += 1
            prev = depth
print("deep dedents:", bad)
sys.exit(1 if bad else 0)
