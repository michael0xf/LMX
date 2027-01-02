# arena_cmp.py GDBOUT PROGRAM NAME (helper, 2 January 2027; opus's arena check): for every stop of the collector, the argument `arena` of the collector
# (frame 0) is compared with ROOT_ARENA (the arena main gave to the root's R0). A stop with a program frame is a stop whose backtrace holds a method of the
# case's own file (groups of PROGRAM, harness groups excluded). Prints each such stop with both arenas and whether they are equal, then the totals.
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
frame_re = re.compile(r"^#(\d+)\s+(?:0x[0-9a-fA-F]+ in )?(\S+) \((.*)\)")
root = None
stops = []
cur = None
for raw in open(gdbout, encoding="utf-8", errors="replace"):
    line = raw.rstrip("\n")
    m = re.match(r"^ROOT_ARENA (0x[0-9a-fA-F]+)", line)
    if m:
        root = m.group(1)
        cur = None
        continue
    m = frame_re.match(line)
    if m:
        if m.group(1) == "0":
            am = re.search(r"arena=(0x[0-9a-fA-F]+)", m.group(3))
            cur = {"arena": am.group(1) if am else None, "frames": []}
            stops.append(cur)
        if cur is not None:
            cur["frames"].append(m.group(2))
    else:
        cur = None
print("ROW %s root_arena=%s stops=%d program_groups=%s" % (name, root, len(stops), sorted(groups)))
prog_stops = 0
equal_all = 0
equal_prog = 0
for i, s in enumerate(stops, 1):
    eq = (s["arena"] == root) if root else None
    if eq:
        equal_all += 1
    has_prog = bool(pat) and any(pat.match(f) for f in s["frames"])
    if has_prog:
        prog_stops += 1
        if eq:
            equal_prog += 1
        chain = " <- ".join(f for f in s["frames"] if pat.match(f))
        print("  stop %d: collect_arena=%s root_arena=%s equal=%s program_frames: %s" % (i, s["arena"], root, eq, chain))
print("stops_with_program_frame=%d equal_arena_in_those=%d equal_arena_in_all=%d" % (prog_stops, equal_prog, equal_all))
