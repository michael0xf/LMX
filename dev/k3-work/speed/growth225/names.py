import re, sys
lines = [l.split() for l in open(sys.argv[1])]
bad = [l for l in lines if len(l) != 2]
if bad: print("odd nm lines:", len(bad), "of", len(lines), bad[:3], file=sys.stderr)
nm = sorted((int(l[0], 16), l[1]) for l in lines if len(l) == 2)
at = [a for a, b in nm]
import bisect
for l in open(sys.argv[2]):
    a, c = l.split(); i = bisect.bisect_right(at, int(a, 16)) - 1
    print(re.sub(r"_[0-9a-f]{16}$", "", nm[i][1])[2:], c)
