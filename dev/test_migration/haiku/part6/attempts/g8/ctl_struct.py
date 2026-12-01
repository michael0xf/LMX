from pathlib import Path
import re, subprocess
nl = chr(10)
def run(name):
    o = subprocess.run(["python","-I","-B","C:/Nyasha_Planet/LMX/dev/test_migration/sonnet/run_texts.py","--exit","0",name],capture_output=True,text=True,encoding="utf-8",errors="replace").stdout
    m = re.search(r"(build|run) answered [0-9]+|exit [01] PASS", o)
    return m.group(0) if m else o[:80]
lines = Path("struct_actual_declaration.lm3").read_text(encoding="utf-8").split(nl)
hits = [i for i, l in enumerate(lines) if l.strip().startswith("Sum") and "bump_case" in l and "add(" in l]
print("declaration call lines:", hits)
for i in hits:
    lines[i] = lines[i].replace("int: b bump_case", "7 bump_case").replace("int: b ", "")
    lines[i] = "        Sum" + chr(92) + "add(7)"
Path("struct_actual_declaration.control.lm3").write_text(nl.join(lines), encoding="utf-8", newline=nl)
print("declaration control ->", run("struct_actual_declaration.control.lm3"), "| attempt ->", run("struct_actual_declaration.lm3"))
lines = Path("struct_actual_named_unknown_refused.lm3").read_text(encoding="utf-8").split(nl)
hits = [i for i, l in enumerate(lines) if l.strip().startswith("Step") and "data" in l]
print("unknown call lines:", hits)
for i in hits:
    lines[i] = lines[i].replace("data :=", "x :=")
Path("struct_actual_named_unknown_refused.control.lm3").write_text(nl.join(lines), encoding="utf-8", newline=nl)
print("unknown-name control ->", run("struct_actual_named_unknown_refused.control.lm3"), "| attempt ->", run("struct_actual_named_unknown_refused.lm3"))
