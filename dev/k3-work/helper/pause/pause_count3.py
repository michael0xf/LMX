# pause_count3.py GDBOUT PROGRAM NAME (helper, 2 January 2027; corrects pause_count2.py). A stop of the collector is the block of frames that begins at "#0";
# the counter does not depend on the "Breakpoint N," line, which gdb does not print under "silent". Program frames are the functions l_<group>_... where <group>
# is a top-level group of PROGRAM (the case's own file) that is not a harness or kernel group. Prints the stop count, the stops with a program frame, and the
# distinct chains of program frames with their counts (the program frames of each stop, from the innermost outward).
import re
import sys

gdbout, prog, name = sys.argv[1], sys.argv[2], sys.argv[3]
excluded = re.compile(r"^Acceptance")
groups = set()
for line in open(prog, encoding="utf-8", errors="replace"):
    m = re.match(r"^([A-Za-z_][A-Za-z0-9_]*)\s*:\s*$", line)
    if m and not excluded.search(m.group(1)):
        groups.add(m.group(1))
pat = re.compile(r"^l_(" + "|".join(sorted(re.escape(g) for g in groups)) + r")_") if groups else None
frame_re = re.compile(r"^#(\d+)\s+(?:0x[0-9a-fA-F]+ in )?(\S+) \(")
stops = []
cur = None
for raw in open(gdbout, encoding="utf-8", errors="replace"):
    m = frame_re.match(raw.rstrip("\n"))
    if m:
        if m.group(1) == "0":
            cur = []
            stops.append(cur)
        if cur is not None:
            cur.append(m.group(2))
    else:
        cur = None
prog_stops = [s for s in stops if pat and any(pat.match(f) for f in s)]
print("ROW %s stops=%d stops_with_program_frame=%d program_groups=%s" % (name, len(stops), len(prog_stops), sorted(groups)))
chains = {}
for s in prog_stops:
    key = " <- ".join(f for f in s if pat and pat.match(f))
    chains[key] = chains.get(key, 0) + 1
for key, count in sorted(chains.items(), key=lambda kv: -kv[1])[:8]:
    print("  %d x program frames: %s" % (count, key))
for k, s in enumerate(stops[:2], 1):
    print("  stop %d, all frames: %s" % (k, " <- ".join(s[:40])))
