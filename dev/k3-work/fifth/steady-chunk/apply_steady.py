# apply_steady.py TREE: the check of interpreter_records that reads `a\first\capacity` through a pointer takes an arena of its own. The interpreted text is run in the
# Thread's arena; a large chunk taken during the run stands at the head of that arena's chunks, so `first` changed between the value computed before the run and the
# read during it (6095 expected, 32807 read: 29 December, with S1). The interpreter allocates nothing in the second arena; the path and what it judges are the same.
import io, os, sys

name = os.path.join(sys.argv[1], "lmx-dev", "kernel-3", "tests", "interpreter_records.lm2")
raw = io.open(name, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
lines = raw.replace("\r\n", "\n").split("\n")
found = [k for k, line in enumerate(lines) if "return: a\\\\first\\\\capacity" in line]
assert len(found) == 1, found
k = found[0]
assert lines[k + 1].strip() == "return: 5", lines[k + 1]
line = lines[k]
for old, new in (("(cast: (@) arena)", "(cast: (@) steady)"), ("(cast: (ulonglong) arena\\first\\capacity)", "(cast: (ulonglong) steady\\first\\capacity)")):
    assert line.count(old) == 1, (old, line.count(old))
    line = line.replace(old, new)
pad = line[: len(line) - len(line.lstrip())]
lines[k : k + 2] = [
    pad + "steady :@KernelArena Arena\\chunk_size\\create(4096U)",
    pad + "if: steady = 0 || Arena\\arena_count_alignment\\allocate(steady 8U 8U) = 0",
    pad + "    return: 5",
    line,
    lines[k + 1],
    pad + "Arena\\arena\\release(steady)",
]
io.open(name, "w", encoding="utf-8", newline="").write(nl.join(lines))
print("applied steady: the path through a pointer is read in an arena of its own")
