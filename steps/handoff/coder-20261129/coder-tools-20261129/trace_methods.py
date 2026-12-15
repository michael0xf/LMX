# Private debug copy of a generated C file: every generated method (l2_m<N>) prints its name at entry, so two runs
# of one program (a passing and a failing build) can be compared by the methods they enter. Working tool of coder
# (2026-11-27); the copy is never committed.
#   python -I trace_methods.py IN_C OUT_C
import io
import re
import sys

lines = io.open(sys.argv[1], encoding="utf-8", errors="replace").read().split("\n")
out = []
number = 0
pending = None
for line in lines:
    if pending is None:
        m = re.match(r"^([A-Za-z_][A-Za-z_0-9 *]*\bl2_m\d+)\(", line)
        if m and not line.rstrip().endswith(";"):
            pending = m.group(1).split()[-1]
    out.append(line)
    if pending is not None and line.rstrip().endswith("{"):
        out.append('    fprintf(stderr, "ENTER %s\\n");' % pending)
        number += 1
        pending = None
io.open(sys.argv[2], "w", encoding="utf-8", newline="").write("\n".join(out))
print("methods instrumented:", number)
