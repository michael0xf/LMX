# Working tool of coder: the section A4 of the hand-over from_coder.md against its twin p0mix-a4/HANDOVER-A4.md (every
# correction was made in both by one script; this reads the result). Read-only.
#   python -I handover_twin_check.py REPO
import difflib
import io
import sys

repo = sys.argv[1]
a = io.open(repo + "/from_coder.md", encoding="utf-8", newline="").read()
b = io.open(repo + "/build2/coder-grammar-20261127/p0mix-a4/HANDOVER-A4.md", encoding="utf-8", newline="").read()
la = a.replace("\r\n", "\n").split("\n")
lb = b.replace("\r\n", "\n").split("\n")
heads = [i for i, line in enumerate(la) if line.startswith("## ") and " A4" in line]
print("headings of from_coder.md with A4: %s" % [(i + 1, la[i][:70]) for i in heads])
first = heads[0]
last = first + 1
while last < len(la) and not la[last].startswith("## "):
    last += 1
# Both headings are dropped: they carry the same text, printed above.
if la[first] != lb[0]:
    print("THE HEADINGS DIFFER")
    sys.exit(1)
section = la[first + 1:last]
twin = lb[1:] if lb and lb[0].startswith("#") else lb
print("the first line of the twin: %s" % lb[0][:90])
while section and section[-1] == "":
    section.pop()
while twin and twin[-1] == "":
    twin.pop()
diff = list(difflib.unified_diff(twin, section, "HANDOVER-A4.md", "the section of from_coder.md", lineterm="", n=0))
changed = [item for item in diff if item[:1] in "+-" and item[:3] not in ("+++", "---")]
print("twin lines %d | section lines %d | differing lines %d" % (len(twin), len(section), len(changed)))
for item in diff[:40]:
    print(item[:200])
sys.exit(1 if changed else 0)
