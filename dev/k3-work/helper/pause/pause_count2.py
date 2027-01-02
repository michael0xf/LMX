# pause_count2.py GDBOUT PROGRAM NAME (helper, 2 January 2027; opus's check, with the break on the collector): for each stop of the collector (a line
# "Breakpoint N, ..."), the frames from the stop up to main, in the order gdb prints them (frame 0 is the collector). A frame of the program's own method is a
# function l_<group>_... where <group> is a top-level group of PROGRAM that is not a launch, lane, executor, supervisor, acceptance harness or kernel group.
# Prints one line for the row (stops, stops with a program frame) and, for every stop, its frames, the program's ones marked with *.
import re
import sys

gdbout, prog, name = sys.argv[1], sys.argv[2], sys.argv[3]
excluded = re.compile(r"(Acceptance|Launch|Lane|Executor|Supervisor|Stub|Collection|Thread|Exchange|Turn|Graph|Arena|Records|Names|Kernel)", re.I)
groups = set()
for line in open(prog, encoding="utf-8", errors="replace"):
    m = re.match(r"^([A-Za-z_][A-Za-z0-9_]*)\s*:\s*$", line)
    if m and not excluded.search(m.group(1)):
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
text = open(gdbout, encoding="utf-8", errors="replace").read()
exited = re.findall(r"\[Inferior 1 \(process \d+\) (exited[^\]]*)\]", text)
with_prog = [s for s in stops if pat and any(pat.match(f) for f in s)]
print("ROW %s stops=%d with_program_frame=%d program_groups=%s exit=%s" % (
    name, len(stops), len(with_prog), sorted(groups), exited[0] if exited else "none"))
for k, frames in enumerate(stops[:12], 1):
    marked = [("*" + f) if (pat and pat.match(f)) else f for f in frames]
    print("  stop %d: %s" % (k, " <- ".join(marked[:40])))
