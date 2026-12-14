"""Compare the whole C of two translated closures after a spelling change that must not change the program.

usage: c_compare.py OLD.c NEW.c RECORDS      (RECORDS: the layout record names, comma separated)

The old graph words "c.Name" are mapped to "Name"; lines that differ only in the source byte offset of a comment are counted
apart. Any other difference is printed and is a real change of the output.
"""
import re
import sys
from pathlib import Path

old = Path(sys.argv[1]).read_text(encoding="utf-8", errors="replace").split("\n")
new = Path(sys.argv[2]).read_text(encoding="utf-8", errors="replace").split("\n")
records = set(sys.argv[3].split(",")) | {"sizeof", "offsetof"}
pattern = re.compile(r'"c\.(' + "|".join(sorted(map(re.escape, records), key=len, reverse=True)) + r')"')
old = [pattern.sub(lambda m: '"' + m.group(1) + '"', line) for line in old]
mask = re.compile(r'(lm_comment\([^"]*"[^"]*",) \d+,')
other = []
masked_same = 0
for i, (a, b) in enumerate(zip(old, new)):
    if a == b:
        continue
    if a.lstrip().startswith("lm_comment(") and mask.sub(r"\1 N,", a) == mask.sub(r"\1 N,", b):
        masked_same += 1
    else:
        other.append(i)
print("lines:", len(old), len(new), "| comment offset lines only:", masked_same, "| other differences:", len(other))
for i in other[:10]:
    print(i + 1, "\n  old:", old[i][:220], "\n  new:", new[i][:220])
