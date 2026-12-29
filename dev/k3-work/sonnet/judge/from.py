# from.py BINARY WALKOUTPUT: the GAP_FROM lines by their chain of allocators: how many, how many bytes, and the chain (the arena's own steps left out)
import bisect, collections, re, subprocess, sys
table = []
for line in subprocess.run(["nm", "-n", "--defined-only", sys.argv[1]], capture_output=True, text=True).stdout.splitlines():
    parts = line.split()
    if len(parts) == 3 and parts[1] in "tTW":
        name = re.sub(r"_[0-9a-f]{16}$", "", parts[2])
        table.append((int(parts[0], 16), name[2:] if name.startswith("l_") else name))
starts = [a for a, n in table]
shapes = collections.Counter()
size = collections.Counter()
for line in open(sys.argv[2], encoding="utf-8", errors="replace"):
    if not line.startswith("GAP_FROM "):
        continue
    words = line.split()
    chain = []
    for word in words[3:]:
        if not word.startswith("0x"):
            chain.append(word)
            continue
        i = bisect.bisect_right(starts, int(word, 16)) - 1
        name = table[i][1] if i >= 0 else word
        if not name.startswith(("lm_", "Arena_", "Records_arena_description", "Graph_arena_parent_count", "Types_arena_family")):
            chain.append(name)
    key = " < ".join(chain[:5])
    shapes[key] += 1
    size[key] += int(words[1])
for key, count in shapes.most_common():
    print("%4d pieces %7d B  %s" % (count, size[key], key[:260]))
