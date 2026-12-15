import re, subprocess
from pathlib import Path
nl = chr(10)
BASE = Path("C:/Nyasha_Planet/LMX/selfbuild/tests/graph/slot_atom_rhs.lm3")
LOG = Path("_ddmin_slot_atom_rhs.log")
def answer(text):
    tmp = Path("_ddmin_tmp.lm3")
    tmp.write_text(text, encoding="utf-8", newline=nl)
    o = subprocess.run(["python","-I","-B","C:/Nyasha_Planet/LMX/dev/test_migration/sonnet/run_texts.py","--exit","0",str(tmp)],capture_output=True,text=True,encoding="utf-8",errors="replace").stdout
    m = re.search(r"((build|run) answered [0-9]+)", o)
    if m:
        return m.group(1)
    return "PASS" if re.search(r"^exit 0 PASS", o, re.M) else "none"
lines = BASE.read_text(encoding="utf-8").split(nl)
base_ans = answer(nl.join(lines))
LOG.write_text("base: " + base_ans + nl, encoding="utf-8")
assert base_ans == "run answered 3", base_ans
changed = True
while changed:
    changed = False
    i = 0
    while i < len(lines):
        l = lines[i]
        if l.strip() == "" or l.lstrip().startswith("#"):
            i += 1
            continue
        cand = lines[:i] + lines[i+1:]
        a = answer(nl.join(cand))
        with LOG.open("a", encoding="utf-8") as f:
            f.write(f"try delete {i+1} {l[:60]!r} -> {a}" + nl)
        if a == "run answered 3":
            lines = cand
            changed = True
            continue
        i += 1
Path("slot_atom_rhs.minimal.lm3").write_text(nl.join(lines), encoding="utf-8", newline=nl)
with LOG.open("a", encoding="utf-8") as f:
    f.write("DONE" + nl)
