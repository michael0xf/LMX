"""For each migrated row: the after-print of the NEW text on a tool against the migrated golden (and of the OLD text against the old golden): number of differing lines and the lines.
    python mig_golden_cmp.py TOOL > out"""
import difflib
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path("C:/Nyasha_Planet/LMX")
TOOL = Path(sys.argv[1])
NEW = ROOT / "dev/pointer_forms/sonnet/s5/tests/graph"
OLD = ROOT / "selfbuild/tests/graph"


def after(path):
    done = subprocess.run([str(TOOL), "0", "entry", "0", "--", "run", str(path), "1"], capture_output=True, timeout=300, stdin=subprocess.DEVNULL)
    text = (done.stdout + done.stderr).decode("utf-8", "replace")
    text = text.replace(chr(13) + chr(10), chr(10))
    m = re.search(r"GRAPH-AFTER-BEGIN\n(.*?)GRAPH-AFTER-END", text, re.S)
    answer = re.search(r"graph: run answered (\d+)", text)
    return (m.group(1) if m else ""), (answer.group(1) if answer else "ok")


for p in sorted(NEW.glob("*.lm3")):
    name = p.stem
    new_after, new_answer = after(p)
    old_after, old_answer = after(OLD / p.name)
    new_golden = NEW / (name + ".expected")
    old_golden = OLD / (name + ".expected")
    ng = new_golden.read_text(encoding="utf-8") if new_golden.exists() else (old_golden.read_text(encoding="utf-8") if old_golden.exists() else None)
    og = old_golden.read_text(encoding="utf-8") if old_golden.exists() else None
    nd = [l for l in difflib.unified_diff((ng or "").splitlines(), new_after.splitlines(), lineterm="", n=0) if l[:1] in "+-" and l[:3] not in ("+++", "---")] if ng is not None else None
    od = [l for l in difflib.unified_diff((og or "").splitlines(), old_after.splitlines(), lineterm="", n=0) if l[:1] in "+-" and l[:3] not in ("+++", "---")] if og is not None else None
    print("%s\tnew:%s\tdiff_new_vs_golden:%s\told:%s\tdiff_old_vs_golden:%s" % (name, new_answer, "-" if nd is None else len(nd), old_answer, "-" if od is None else len(od)))
    if nd:
        for l in nd[:6]:
            print("    N " + l[:130])
