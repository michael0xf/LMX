# Debug helper for convert_dotted.py: show how the script sees one line.
#   python -I convert_debug.py SOURCE LINE_NUMBER
import io
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(sys.argv[0])))
import convert_dotted as c  # noqa: E402

line = io.open(sys.argv[1], encoding="utf-8", newline="").read().split("\n")[int(sys.argv[2]) - 1]
for call in c.CALL_RE.finditer(line):
    kind = call.group(1)
    open_index = call.end() - 1
    close_index = c.close_paren(line, open_index)
    print(kind, "open", open_index, "close", close_index)
    if close_index < 0:
        continue
    args = c.split_args(line[open_index + 1:close_index])
    slot = {"fprintf": 1, "fputs": 0, "snprintf": 2, "sprintf": 1}[kind]
    print("  args", len(args), [a.strip()[:40] for a in args])
    if len(args) <= slot:
        continue
    literal = args[slot].strip()
    print("  literal ok", literal[0] == '"', literal.endswith('"'), literal.endswith('\\"'))
    content = literal[1:-1]
    masked = c.mask(content)
    specs = [m.group(0) for m in c.SPEC.finditer(masked) if m.group(0) != "%%"]
    print("  specs", specs)
    for m in c.TOKEN.finditer(masked):
        print("  token", repr(m.group(0)), "at", m.start())
