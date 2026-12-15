"""opus, 2026-11-30: find local declarations inside nested blocks of a function in .lm2 files (L2: "a machine function
reads a name of its unit: it has no unit" when a local is declared below the function's top level), before a build.

    python -I check_nested_decl.py FILE...

A declaration is a line `TYPE: name ...` whose TYPE is not a statement word; it is nested when its depth is 2 or more
(a function body is depth 1). Exit 1 when any is found.
"""
import re
import sys

WORDS = {"if", "else", "while", "for", "return", "end", "fn", "sub", "case", "default", "break", "continue", "throw",
         "throws", "predef", "include", "define", "struct", "type", "fnptr", "prototype", "send", "c.array", "const",
         "until", "do", "switch", "label", "goto"}
DECL = re.compile(r"^((?:c\.)?[A-Za-z_][A-Za-z0-9_]*@*|@+|const): (?:\(|[a-z_][A-Za-z0-9_]*(?:\s|$))")
bad = 0
for path in sys.argv[1:]:
    with open(path, encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            text = line.rstrip("\n").rstrip("\r")
            body = text.lstrip(" ")
            if not body or body.startswith("#"):
                continue
            depth = (len(text) - len(body)) // 4
            m = DECL.match(body)
            if not m or depth < 2:
                continue
            word = m.group(1).rstrip("@")
            if word in WORDS:
                continue
            print("%s:%d: depth %d: %s" % (path, n, depth, body[:90]))
            bad += 1
print("nested declarations:", bad)
sys.exit(1 if bad else 0)
