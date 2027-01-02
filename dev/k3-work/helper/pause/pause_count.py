# pause_count.py GDBOUT PROGRAM NAME (helper, 2 January 2027; opus's check): counts the stops of the collection's pause in one row, and the stops at which the backtrace
# holds a frame of the program's own method (a function named l_<group>_... where <group> is a top-level group of the program file). Prints one line for the row and,
# for the first stops with such a frame, the names of the frames. A stop is a line beginning "Breakpoint"; its frames are the lines beginning "#N".
import re
import sys

gdbout, prog, name = sys.argv[1], sys.argv[2], sys.argv[3]
groups = set()
for line in open(prog, encoding="utf-8", errors="replace"):
    m = re.match(r"^([A-Za-z_][A-Za-z0-9_]*)\s*:\s*$", line)
    if m:
        groups.add(m.group(1))
pat = re.compile(r"^l_(" + "|".join(sorted(re.escape(g) for g in groups)) + r")_") if groups else None
frame_re = re.compile(r"^#\d+\s+(?:0x[0-9a-fA-F]+ in )?(\S+) \(")
stops = []
cur = None
for raw in open(gdbout, encoding="utf-8", errors="replace"):
    line = raw.rstrip("\n")
    if re.match(r"^Breakpoint \d+, ", line):
        cur = []
        stops.append(cur)
        continue
    m = frame_re.match(line)
    if m and cur is not None:
        cur.append(m.group(1))
with_prog = []
for frames in stops:
    if pat and any(pat.match(f) for f in frames):
        with_prog.append(frames)
exited = "exited normally" in open(gdbout, encoding="utf-8", errors="replace").read()
print("ROW %s stops=%d with_program_frame=%d groups=%s exited_normally=%s" % (
    name, len(stops), len(with_prog), sorted(groups), exited))
for frames in with_prog[:3]:
    print("  program-frame stop: " + " <- ".join(frames[:12]))
