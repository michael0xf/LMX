import csv, re, subprocess, sys
from pathlib import Path
NL = chr(10)
HAIKU = Path("C:/Nyasha_Planet/LMX/dev/test_migration/haiku/part6")
GRAPH = Path("C:/Nyasha_Planet/LMX/selfbuild/tests/graph")
RUN = "C:/Nyasha_Planet/LMX/dev/test_migration/sonnet/run_texts.py"
TMP = Path("C:/Nyasha_Planet/LMX/dev/test_migration/haiku/part6/d53/_tmp53.lm3")
def answer(lines):
    TMP.write_text(NL.join(lines) + NL, encoding="utf-8", newline=NL)
    o = subprocess.run(["python","-I","-B",RUN,"--exit","0",str(TMP)],capture_output=True,text=True,encoding="utf-8",errors="replace").stdout
    m = re.search(r"((build|run) answered [0-9]+)", o)
    if m: return m.group(1)
    return "PASS" if re.search(r"^exit 0 PASS", o, re.M) else ("FAIL" if re.search(r"^exit 1", o, re.M) else "none")
def strip(text):
    return [l for l in text.split(NL) if l.strip() and not l.lstrip().startswith("#")]
def ddmin(lines, target):
    n = 2
    while len(lines) >= 2:
        size = max(1, len(lines) // n)
        chunks = [lines[i:i+size] for i in range(0, len(lines), size)]
        reduced = False
        for i in range(len(chunks)):
            comp = [l for j, c in enumerate(chunks) if j != i for l in c]
            if comp and answer(comp) == target:
                lines = comp
                n = max(n - 1, 2)
                reduced = True
                break
        if not reduced:
            if n >= len(lines):
                break
            n = min(len(lines), 2 * n)
    return lines
rows = []
for b in ["g3","g4","g5","g6","g7","g8","g9","g10"]:
    for r in csv.DictReader(open(HAIKU/"attempts"/b/"decision.tsv", encoding="utf-8"), delimiter=chr(9)):
        if r["class"] == "B" and (r["route"] or "").startswith(("код/фаза/значения", "код 5 после")):
            rows.append((b, r["name"], r["base"], r["attempt"]))
skip = {"receiving_names.lm2", "physical_reference_int_refused.lm3", "physical_reference_structure_refused.lm3"}
out = Path("C:/Nyasha_Planet/LMX/dev/test_migration/haiku/part6/d53/results.tsv")
if not out.exists():
    out.write_text("batch\tname\tbase\tattempt\tnew_min_lines\tnew_answer\told_min_lines\told_answer\tnew_file\told_file\n", encoding="utf-8", newline=NL)
for b, name, base_ans, att_ans in rows:
    if name in skip:
        continue
    if base_ans == att_ans:
        continue
    att_text = (HAIKU/"attempts"/b/name).read_text(encoding="utf-8")
    base_text = (GRAPH/name).read_text(encoding="utf-8")
    a_lines = strip(att_text)
    b_lines = strip(base_text)
    a0 = answer(a_lines)
    b0 = answer(b_lines)
    new_min = ddmin(a_lines, a0) if a0 not in ("none",) else a_lines
    old_min = ddmin(b_lines, b0) if b0 not in ("none",) else b_lines
    nf = HAIKU/"d53"/(Path(name).stem + ".new" + Path(name).suffix)
    of = HAIKU/"d53"/(Path(name).stem + ".old" + Path(name).suffix)
    nf.write_text(NL.join(new_min) + NL, encoding="utf-8", newline=NL)
    of.write_text(NL.join(old_min) + NL, encoding="utf-8", newline=NL)
    row = [b, name, base_ans, att_ans, str(len(new_min)), a0, str(len(old_min)), b0, nf.name, of.name]
    with out.open("a", encoding="utf-8", newline=NL) as f:
        f.write("\t".join(row) + NL)
    print("done", name, a0, b0, len(new_min), len(old_min), flush=True)
print("ALL DONE", flush=True)
