"""namecheck.py WT BASE : every Module\\group\\member path written on the lines this tree adds to lmx-dev/kernel-3 (diff BASE..HEAD of WT) must exist in the sources
of WT: a module header `Name:`, a group header (4 spaces), a method header or a constant (8 spaces) of it. Prints the paths that do not."""
import pathlib, re, subprocess, sys
wt = pathlib.Path(sys.argv[1]); base = sys.argv[2]
known = set(); groups = set()
for p in sorted((wt / "lmx-dev/kernel-3").rglob("*.lm2")):
    mod = grp = None
    for line in p.read_text(encoding="utf-8").split("\n"):
        m = re.match(r"^([A-Z][A-Za-z0-9_]*):\s*$", line)
        if m: mod = m.group(1); grp = None; continue
        g = re.match(r"^    ([a-z][a-z0-9_]*):\s*$", line)
        if g and mod: grp = g.group(1); groups.add((mod, grp)); continue
        if grp and mod:
            mm = re.match(r"^        ([a-z][a-z0-9_]*)(?::\s*$| :)", line)
            if mm: known.add((mod, grp, mm.group(1)))
diff = subprocess.run(["git", "-C", str(wt), "diff", "-U0", base, "HEAD", "--", "lmx-dev/kernel-3"], capture_output=True, text=True, encoding="utf-8").stdout
added = [l[1:] for l in diff.split("\n") if l.startswith("+") and not l.startswith("+++")]
bad = {}
for l in added:
    code = l.split("#", 1)[0]
    code = re.sub(r'"(?:[^"\\]|\\.)*"', '""', code)
    for m in re.finditer(r"\b([A-Z][A-Za-z0-9_]*)\\\\?([a-z][a-z0-9_]*)\\\\?([a-z][a-z0-9_]*)\b", code):
        t = m.groups()
        if t not in known and (t[0], t[1]) in groups or (t[0], t[1]) not in groups and re.match(r"^[A-Z]", t[0]) and any(t[0] == k[0] for k in known):
            if t not in known: bad.setdefault(t, l.strip()[:110])
for t, l in sorted(bad.items()): print("UNKNOWN %s\\%s\\%s   in: %s" % (t[0], t[1], t[2], l))
print("checked %d added lines, %d known members, %d unknown paths" % (len(added), len(known), len(bad)))
