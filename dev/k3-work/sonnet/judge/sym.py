# sym.py BINARY WHOFILE: name the return addresses of the WHO lines by the binary's symbol table
import bisect, collections, re, subprocess, sys
table = []
for line in subprocess.run(["nm", "-n", "--defined-only", sys.argv[1]], capture_output=True, text=True).stdout.splitlines():
    parts = line.split()
    if len(parts) == 3 and parts[1] in "tTW":
        table.append((int(parts[0], 16), re.sub(r"_[0-9a-f]{16}$", "", parts[2])[2:] if parts[2].startswith("l_") else parts[2]))
starts = [a for a, n in table]
print("symbols", len(table))
counts = collections.Counter()
for line in open(sys.argv[2], encoding="utf-8", errors="replace"):
    if not line.startswith("WHO "):
        continue
    chain = []
    for word in line.split()[1:]:
        if not word.startswith("0x"):
            break
        i = bisect.bisect_right(starts, int(word, 16)) - 1
        chain.append(table[i][1] if i >= 0 else word)
    outer = chain[1:2] + [c for c in chain[2:] if not c.startswith(("Reader_state", "Names_", "RowTable"))]
    counts[" < ".join(outer)] += 1
for chain, count in counts.most_common():
    print(count, chain[:420])

# the chains of the dead records: the record, then who holds it, up to the first reachable one
chains = collections.OrderedDict()
def fn(word):
    if not word.startswith("0x"):
        return "-"
    i = bisect.bisect_right(starts, int(word, 16)) - 1
    return table[i][1].replace("Emit_emit_", "") if i >= 0 else word
for line in open(sys.argv[2], encoding="utf-8", errors="replace"):
    if line.startswith("CHAIN "):
        m = re.match(r"CHAIN (\S+) d=(\d+) by=(\S+) reach=(-?\d+) name:(.*)", line.rstrip("\n"))
        if m:
            chains.setdefault(m.group(1), []).append("%s%s by %s" % (m.group(5).strip() or "(none)", "" if m.group(4) == "0" else " [in graph]", fn(m.group(3))))
shapes = collections.Counter(" <- ".join(c[:next((i + 1 for i, x in enumerate(c) if "[in graph]" in x), len(c))]) for c in chains.values())
for shape, count in shapes.most_common():
    print(count, shape[:330])
