import re, subprocess
from pathlib import Path
nl = chr(10)
BASE = Path("C:/Nyasha_Planet/LMX/selfbuild/tests/graph/slot_atom_rhs.lm3")
LOG = Path("_ddmin2_slot_atom_rhs.log")
def answer(text):
    tmp = Path("_ddmin2_tmp.lm3")
    tmp.write_text(text, encoding="utf-8", newline=nl)
    o = subprocess.run(["python","-I","-B","C:/Nyasha_Planet/LMX/dev/test_migration/sonnet/run_texts.py","--exit","0",str(tmp)],capture_output=True,text=True,encoding="utf-8",errors="replace").stdout
    m = re.search(r"((build|run) answered [0-9]+)", o)
    if m:
        return m.group(1)
    return "PASS" if re.search(r"^exit 0 PASS", o, re.M) else "none"
lines = BASE.read_text(encoding="utf-8").split(nl)
LOG.write_text("base: " + answer(nl.join(lines)) + nl, encoding="utf-8")
# phase 1: remove assignment statements only (lines with :=), one by one, keep those whose removal changes the answer
for i in reversed(range(len(lines))):
    l = lines[i]
    if ":=" not in l or l.lstrip().startswith("#"):
        continue
    cand = lines[:i] + lines[i+1:]
    a = answer(nl.join(cand))
    with LOG.open("a", encoding="utf-8") as f:
        f.write(f"phase1 delete {i+1} {l.strip()[:70]!r} -> {a}" + nl)
    if a == "run answered 3":
        lines = cand
Path("slot_atom_rhs.noassign.lm3").write_text(nl.join(lines), encoding="utf-8", newline=nl)
with LOG.open("a", encoding="utf-8") as f:
    f.write("phase1 DONE" + nl)
