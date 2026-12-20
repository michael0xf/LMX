# Puts `const:` into every group (indent 4) of kernel/*.lm2 whose places are literal values only, as the files stand on origin/main.
# Run from the root of the repository: python -I dev/k3-work/sonnet/const-words/make_const.py   (writes the changed files next to this script)
# Held back (Opus, 20 December): the Python bootstrap refuses a path D\x to a place under const: (compiler.py:1659/1674), the walk's inference stays.
import re, pathlib, subprocess, os
lit = r"(-?\d[\w.]*|'(?:\\.|[^'\\])'|\"[^\"]*\")"
grp = re.compile(r"^    (\w+):\s*$")
mem = re.compile(r"^        (\w+) :@*[\w]+ " + lit + r"\s*(#.*)?$")
here = pathlib.Path(__file__).parent
names = subprocess.run(["git", "ls-tree", "--name-only", "origin/main", "lmx-dev/kernel-3/kernel/"], capture_output=True, text=True).stdout.split()
for p in names:
    if not p.endswith(".lm2"): continue
    text = subprocess.run(["git", "show", "origin/main:" + p], capture_output=True).stdout.decode("utf-8")
    lines = text.split("\n"); out = []; i = 0; n = 0
    while i < len(lines):
        m = grp.match(lines[i])
        if not m:
            out.append(lines[i]); i += 1; continue
        j = i + 1; kids = []
        while j < len(lines) and (lines[j].startswith("        ") or lines[j].strip() == ""):
            kids.append(lines[j]); j += 1
        tail = []
        while kids and kids[-1].strip() == "":
            tail.insert(0, kids.pop())
        members = [k for k in kids if k.strip() and not k.strip().startswith("#")]
        if members and all(mem.match(k) for k in members):
            out.append(lines[i]); lead = 0
            while lead < len(kids) and kids[lead].strip().startswith("#"):
                out.append(kids[lead]); lead += 1
            out.append("        const:")
            out.extend(("    " + k) if k.strip() else k for k in kids[lead:]); n += 1
        else:
            out.append(lines[i]); out.extend(kids)
        out.extend(tail); i = j
    if n:
        (here / os.path.basename(p)).write_bytes("\n".join(out).encode("utf-8"))
