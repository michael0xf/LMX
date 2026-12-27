"""hunt227_memreport.py LOG OUT (haiku, 27 Dec 2026): reads a valgrind memcheck log written with --log-file (lines prefixed `==PID== `), and writes
to OUT: the first "Invalid read" with its three stacks (the reading stack; the stack where the block was freed; the stack where it was allocated),
and a count of all invalid reads by the function of their top frame. Frames are the function names with file and line, as valgrind prints them."""
import collections
import re
import sys

log, out = sys.argv[1], sys.argv[2]
PREFIX = re.compile(r"^==\d+==\s?")

lines = []
with open(log, encoding="utf-8", errors="replace") as f:
    for raw in f:
        lines.append(PREFIX.sub("", raw.rstrip("\n"), count=1))

blocks, cur = [], []
for line in lines:
    if line.strip() == "":
        if cur:
            blocks.append(cur)
            cur = []
    else:
        cur.append(line)
if cur:
    blocks.append(cur)

FRAME = re.compile(r"^\s*(at|by) 0x[0-9A-Fa-f]+: (.*)$")


def frames(block, start, stop_words=("Address", "Block", "Uninitialised", "Invalid", "Conditional")):
    """the frames after a header line: from line `start` until a line that begins another section"""
    out_frames = []
    for line in block[start:]:
        if any(line.lstrip().startswith(w) for w in stop_words) and not FRAME.match(line):
            break
        m = FRAME.match(line)
        if m:
            out_frames.append(m.group(2))
    return out_frames


reads = [b for b in blocks if b and b[0].startswith("Invalid read")]
top = collections.Counter()
for b in reads:
    fr = frames(b, 1)
    top[fr[0] if fr else "-"] += 1

with open(out, "w", encoding="utf-8") as f:
    f.write("invalid reads in the log: %d\n\n" % len(reads))
    f.write("top frame of each invalid read (count):\n")
    for name, n in top.most_common(20):
        f.write("  %4d  %s\n" % (n, name))
    if reads:
        b = reads[0]
        f.write("\nFIRST INVALID READ (%s):\n" % b[0])
        f.write("  reading stack:\n")
        for fr in frames(b, 1):
            f.write("    %s\n" % fr)
        for i, line in enumerate(b):
            if "free'd" in line:
                f.write("  freed (%s):\n" % line.strip()[:160])
                for fr in frames(b, i + 1):
                    f.write("    %s\n" % fr)
            if "alloc'd" in line and "Block was" in line:
                f.write("  allocated (%s):\n" % line.strip()[:160])
                for fr in frames(b, i + 1):
                    f.write("    %s\n" % fr)
            if line.strip().startswith("Address"):
                f.write("  address: %s\n" % line.strip()[:200])
        f.write("\nfirst invalid read, whole block:\n")
        for line in b:
            f.write("  " + line + "\n")
print("invalid reads: %d; top frames: %s" % (len(reads), top.most_common(5)))
