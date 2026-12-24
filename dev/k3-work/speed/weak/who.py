# names the chain of each «asked for a dropped row» line: who.py BINARY (built with -g) ERR
import bisect, re, subprocess, sys
table = []
for line in subprocess.run(["nm", "-n", sys.argv[1]], capture_output=True, text=True).stdout.splitlines():
    f = line.split()
    if len(f) == 3 and f[1] in "tTwW":
        table.append((int(f[0], 16), re.sub(r"_[0-9a-f]{16}$", "", f[2])))
starts = [a for a, _ in table]
for line in open(sys.argv[2]):
    if line.startswith("asked for") and " chain" in line:
        head, chain = line.split(" chain")
        names = [table[bisect.bisect_right(starts, int(a, 16)) - 1][1][2:] for a in chain.split() if starts[0] <= int(a, 16) < starts[-1] + 65536]
        print(head.split(" at ")[1], "<-", " <- ".join(names))
