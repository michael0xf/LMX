# Dotted member tokens in EVERY string literal of the given sources (not only fprintf literals), with the token
# grammar of convert_dotted.py; comment lines, file names, c.-names and table keys are skipped. A generator that
# reaches every member through an address prints nothing but its own non-emission texts.
#   python -I dotted_any.py SOURCE...
import io
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(sys.argv[0])))
import convert_dotted as c  # noqa: E402

LITERAL = re.compile(r'"((?:[^"\\]|\\.)*)"')
total = 0
for source in sys.argv[1:]:
    for number, line in enumerate(io.open(source, encoding="utf-8", newline="").read().split("\n"), 1):
        if line.lstrip().startswith("#"):
            continue
        for lit in LITERAL.finditer(line):
            masked = c.mask(lit.group(1))
            for m in c.TOKEN.finditer(masked):
                base, member = m.group(1), m.group(2)
                if c.name_core(base) == "c" or member in c.NOT_MEMBER or member in ("description", "convert"):
                    continue
                line_break = masked.rfind(c.MASK + c.MASK, 0, m.start())
                line_start = 0 if line_break < 0 else line_break + 2
                if "#" in masked[line_start:m.start()] and '"' not in masked[line_start:m.start()]:
                    continue
                total += 1
                print("%s:%d %s.%s | %s" % (os.path.basename(source), number, base, member, lit.group(1)[max(0, m.start() - 50):m.end() + 30]))
print("dotted member tokens in string literals:", total)
