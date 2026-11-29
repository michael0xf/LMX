from pathlib import Path
import re, subprocess
BS = chr(92); NL = chr(10)
SRC = Path("C:/Nyasha_Planet/LMX/dev/test_migration/haiku/batches/s2/selfbuild/tests/os_twins")
OUT = Path(__file__).resolve().parent
def run(path):
    o = subprocess.run(["python","-I","-B","C:/Nyasha_Planet/LMX/dev/test_migration/sonnet/run_texts.py","--exit","7",str(path)],capture_output=True,text=True,encoding="utf-8",errors="replace").stdout
    first = next((l for l in o.split(NL) if l.startswith("exit ") or "answered" in l), "")
    import re as _r
    m = _r.search(r"(build|run) answered [0-9]+", o)
    st = "PASS" if " PASS " in (first + " ") and first.startswith("exit 0") else "FAIL"
    return (m.group(0) if m else st)
def rep(text, old, new, count=1):
    n = text.count(old)
    assert n >= 1, ("missing", old[:40])
    return text.replace(old, new) if count == 0 else text.replace(old, new, count)
node_call = lambda area, head, args: "node" + BS + area + BS + head + "(" + args + ")"
cases = {}
# unit twins
t = (SRC / "calls_unit_below_unit.lm2").read_text(encoding="utf-8")
cases["calls_unit_below_unit"] = rep(t, "        helper: v" + NL, "        " + node_call("helper_case", "helper", "v") + NL)
t = (SRC / "root_colon_above_unit.lm2").read_text(encoding="utf-8")
cases["root_colon_above_unit"] = rep(t, "os_bump: 3" + NL, node_call("os_bump_case", "os_bump", "3") + NL)
t = (SRC / "root_vertical_above_unit.lm2").read_text(encoding="utf-8")
cases["root_vertical_above_unit"] = rep(t, "os_bump:" + NL + "    3" + NL, node_call("os_bump_case", "os_bump", "3") + NL)
t = (SRC / "named_call_below_unit.lm2").read_text(encoding="utf-8")
cases["named_call_below_unit"] = rep(t, "    os_bump: n" + NL, "    " + node_call("os_bump_case", "os_bump", "n") + NL)
# os twins
t = (SRC / "calls_unit_below_os.lm2").read_text(encoding="utf-8")
cases["calls_unit_below_os"] = t.replace("                helper: v" + NL, "                " + node_call("helper_case", "helper", "v") + NL).replace("                helper: 1" + NL, "                " + node_call("helper_case", "helper", "1") + NL)
t = (SRC / "root_colon_above_os.lm2").read_text(encoding="utf-8")
cases["root_colon_above_os"] = rep(t, "os_bump: 3" + NL, node_call("os_bump_case", "os_bump", "3") + NL)
t = (SRC / "root_vertical_above_os.lm2").read_text(encoding="utf-8")
cases["root_vertical_above_os"] = rep(t, "os_bump:" + NL + "    3" + NL, node_call("os_bump_case", "os_bump", "3") + NL)
t = (SRC / "named_call_below_os.lm2").read_text(encoding="utf-8")
cases["named_call_below_os"] = rep(t, "    os_bump: n" + NL, "    " + node_call("os_bump_case", "os_bump", "n") + NL)
for name, text in cases.items():
    (OUT / (name + ".pos.lm2")).write_text(text, encoding="utf-8", newline="\n")
    (OUT / (name + ".ctrl.lm2")).write_text((SRC / (name + ".lm2")).read_text(encoding="utf-8"), encoding="utf-8", newline="\n")
    print(name, "pos ->", run(OUT / (name + ".pos.lm2")), "| ctrl ->", run(OUT / (name + ".ctrl.lm2")))
