"""apply.py (haiku, 27 Dec 2026; opus's task: one `return:` per group, section 74 of WALK-NOTES-20261222). DRY RUN ONLY: it reads join228 and
checks the anchors of the change; it writes nothing. The edit (the count of `return` fields at DATA level and the refusal in words) waits for
the words mechanism that is named in NOTES.md, and for opus's reading of this script.

Usage: python3 -I -B apply.py C:/Nyasha_Planet/worktrees/join228
"""
import sys

ROOT = sys.argv[1].rstrip("/")
WALK = ROOT + "/lmx-dev/kernel-3/kernel/walk.lm2"
PROGRAMS = {
    "lmx-dev/kernel-3/programs/root_own_local.lm2": (5, 30, "RootOwnLocal"),
    "lmx-dev/kernel-3/tests/package_file_root.lm2": (4, 10, "PackageFileRoot"),
}

with open(WALK, encoding="utf-8", newline="") as f:
    lines = f.read().split("\n")

anchors = {
    "declares_result definition": [i for i, s in enumerate(lines) if s.strip() == "declares_result:"],
    "result definition (after state_group_to_ref_lmx)": [i for i, s in enumerate(lines)
        if s.strip() == "result:" and any(t.strip() == "state_group_to_ref_lmx:" for t in lines[max(0, i - 8):i])],
    "state_group_to_ref_lmx definition": [i for i, s in enumerate(lines) if s.strip() == "state_group_to_ref_lmx:"],
    "return field test in result": [i for i, s in enumerate(lines) if 'Printer\\arena_name_word\\equals(arena label "return") != 0' in s],
}
ok = True
for name, found in anchors.items():
    print("%-36s %s" % (name, [i + 1 for i in found]))
    if len(found) != 1:
        ok = False

for rel, (a, b, group) in PROGRAMS.items():
    path = ROOT + "/" + rel
    with open(path, encoding="utf-8", newline="") as f:
        src = f.read().split("\n")
    la, lb = src[a - 1], src[b - 1]
    same = la.strip() == "return: int" and lb.strip() == "return: int"
    at_data = (len(la) - len(la.lstrip(" "))) == 4 and (len(lb) - len(lb.lstrip(" "))) == 4
    print("%s: lines %d and %d are `return: int` at DATA level of %s: %s" % (rel, a, b, group, same and at_data))
    if not (same and at_data):
        ok = False

print("anchors OK" if ok else "anchors NOT as expected: stop")
