# Dotted member tokens still present in the string literals of c.fprintf / c.fputs / c.snprintf / c.sprintf calls of the
# given generator sources, with the same token grammar as convert_dotted.py. A clean generator prints nothing.
#   python -I dotted_left.py SOURCE...
import io
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(sys.argv[0])))
import convert_dotted as c  # noqa: E402

total = 0
for source in sys.argv[1:]:
    for number, line in enumerate(io.open(source, encoding="utf-8", newline="").read().split("\n"), 1):
        if line.lstrip().startswith("#"):
            continue
        for call in c.CALL_RE.finditer(line):
            kind = call.group(1)
            open_index = call.end() - 1
            close_index = c.close_paren(line, open_index)
            if close_index < 0:
                continue
            args = c.split_args(line[open_index + 1:close_index])
            slot = {"fprintf": 1, "fputs": 0, "snprintf": 2, "sprintf": 1}[kind]
            if len(args) <= slot:
                continue
            literal = args[slot].strip()
            if len(literal) < 2 or literal[0] != '"' or not literal.endswith('"') or literal.endswith('\\"'):
                continue
            masked = c.mask(literal[1:-1])
            for m in c.TOKEN.finditer(masked):
                base, member = m.group(1), m.group(2)
                if c.name_core(base) == "c" or member in c.NOT_MEMBER:
                    continue
                line_break = masked.rfind(c.MASK + c.MASK, 0, m.start())
                line_start = 0 if line_break < 0 else line_break + 2
                if "#" in masked[line_start:m.start()] and '"' not in masked[line_start:m.start()]:
                    continue
                total += 1
                print("%s:%d %s %s.%s | %s" % (os.path.basename(source), number, "WRITE" if masked[m.end():m.end() + 1] == ":" else "read", base, member, literal[1:-1][:110]))
print("dotted member tokens left in call literals:", total)
