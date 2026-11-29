# Places of the generator where the temporary counter is read into a variable and set back to variable + 1 LATER
# (not on the next line): between the two lines an emitter that allocates a temporary rolls the counter back.
#   python -I counter_gap.py SOURCE...
import io
import re
import sys

READ = re.compile(r"^\s+(?:int: )?([a-z_][a-z_0-9]*) (?::= |)(?:\(cast: \(int\) \)\()?((?:tn_cell|next)\[0\])\)?\s*$")
WRITE = re.compile(r"^\s*((?:tn_cell|next)\[0\]) := \(?([a-z_][a-z_0-9]*) \+ 1")

for source in sys.argv[1:]:
    lines = io.open(source, encoding="utf-8").read().split("\n")
    pending = {}
    for number, line in enumerate(lines, 1):
        m = READ.match(line)
        if m and not re.match(r"^\s*(?:tn_cell|next)\[0\]", line):
            pending[(m.group(1), m.group(2))] = number
        m = WRITE.match(line)
        if m and (m.group(2), m.group(1)) in pending:
            start = pending.pop((m.group(2), m.group(1)))
            if number - start > 1:
                calls = sum(1 for text in lines[start:number] if re.search(r"lm_compiler_[a-z_0-9]+\(", text) and "fprintf" not in text)
                print("%s:%d-%d %s read, written back %d lines later; emitter calls between: %d" % (
                    source.replace("\\", "/").split("/")[-1], start, number, m.group(2), number - start, calls))
