import sys

path = sys.argv[1]
data = open(path, "rb").read()
lines = data.split(b"\n")
for i, line in enumerate(lines, 1):
    print("line %d len=%d" % (i, len(line)))
    print("  repr: " + repr(line))
    print("  hex : " + " ".join("%02x" % b for b in line))
