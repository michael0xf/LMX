# frame_names.py GDBOUT (helper, 2 January 2027): every distinct function name in the backtraces of a run, with the number of frames that carry it, kernel and
# program alike, so that a program frame whose group is not named in the case's file is not missed. Prints each name once, most frequent first.
import collections
import re
import sys

counts = collections.Counter()
stops = 0
for line in open(sys.argv[1], encoding="utf-8", errors="replace"):
    m = re.match(r"^#(\d+)\s+(?:0x[0-9a-fA-F]+ in )?(\S+) \(", line)
    if m:
        counts[m.group(2)] += 1
        if m.group(1) == "0":
            stops += 1
print("stops=%d" % stops)
for name, n in counts.most_common():
    print("%6d  %s" % (n, name))
