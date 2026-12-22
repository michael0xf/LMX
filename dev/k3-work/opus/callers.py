"""The leaves (group\\method) of one source file with the number of their callers in the kernel and the tests.
  python callers.py <a kernel-3 folder> kernel/source_document.lm2 [<another version of that file: only what it no longer holds>]
A call is counted as `group\\method` anywhere outside comments, in the file itself too, and as a bare `method(` inside the same group (a sibling)."""
import re, sys
from pathlib import Path
def leaves(text):
    out, group = [], None
    for number, line in enumerate(text.split("\n"), 1):
        if m := re.match(r"^    ([A-Za-z_0-9]+):\s*$", line): group = m[1]
        elif m := re.match(r"^        ([A-Za-z_0-9]+):\s*$", line): out.append((group, m[1], number))
    return out
def code(path): return "\n".join(l for l in path.read_text(encoding="utf-8", errors="replace").split("\n") if not l.lstrip().startswith("#"))
base, name = Path(sys.argv[1]), sys.argv[2]
own = (base / name).read_text(encoding="utf-8")
kept = {(g, m) for g, m, _ in leaves(Path(sys.argv[3]).read_text(encoding="utf-8"))} if len(sys.argv) > 3 else set()
texts = {p: code(p) for d in ("kernel", "tests") for p in sorted((base / d).glob("*.lm2"))}
rows = leaves(own); lines = own.split("\n"); starts = [n for _, _, n in rows] + [len(lines) + 1]
for i, (g, m, n) in enumerate(rows):
    if (g, m) in kept: continue
    paths = {p.name: len(re.findall(re.escape(g) + r"\\" + re.escape(m) + r"(?![A-Za-z_0-9])", t)) for p, t in texts.items()}
    siblings = sum(len(re.findall(r"(?<![\\A-Za-z_0-9])" + re.escape(m) + r"\(", "\n".join(l for l in lines[starts[j]:starts[j + 1] - 1] if not l.lstrip().startswith("#")))) for j, (h, _, _) in enumerate(rows) if h == g)
    total = sum(paths.values()) + siblings
    print(f"{total:4d}  {g}\\{m}  :{n}  " + ", ".join(f"{k} {v}" for k, v in paths.items() if v) + (f", siblings {siblings}" if siblings else ""))
