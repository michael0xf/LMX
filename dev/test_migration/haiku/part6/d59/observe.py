import csv, re, subprocess, sys
from pathlib import Path
NL = chr(10)
HAIKU = Path("C:/Nyasha_Planet/LMX/dev/test_migration/haiku/part6")
GRAPH = Path("C:/Nyasha_Planet/LMX/selfbuild/tests/graph")
REPO = Path("C:/Nyasha_Planet/LMX")
RUN = REPO / "dev/test_migration/sonnet/run_texts.py"
VALCMP = HAIKU / "valcmp.py"
def find_batch(name):
    for b in ["g4","g5","g7","g8","g9"]:
        for r in csv.DictReader(open(HAIKU/"attempts"/b/"decision.tsv", encoding="utf-8"), delimiter=chr(9)):
            if r["name"] == name:
                return b
    return None
names = sys.argv[1:]
for n in names:
    b = find_batch(n)
    if b is None:
        print(n, "no batch"); continue
    att = HAIKU/"attempts"/b/n
    dump = HAIKU/"d59"/(Path(n).stem + ".dump.txt")
    o = subprocess.run(["python","-I","-B",str(RUN),"--exit","0","--graph",str(att)],capture_output=True,text=True,encoding="utf-8",errors="replace")
    out = o.stdout + o.stderr
    dump.write_text(out, encoding="utf-8", newline=NL)
    m = re.search(r"((build|run) answered [0-9]+)", out)
    status = "PASS" if re.search(r"^exit 0 PASS", out, re.M) else (m.group(1) if m else "other")
    exp = GRAPH / (Path(n).stem + ".expected")
    if exp.exists():
        v = subprocess.run(["python","-I","-B",str(VALCMP),str(exp),str(dump)],capture_output=True,text=True,encoding="utf-8",errors="replace").stdout
        vals = v.strip().split(NL)[-1]
        nsame = v.count("SAME ")
        ndiff = v.count("DIFF")
        vs = f"{vals}; записей SAME {nsame}, DIFF {ndiff}"
    else:
        vs = "нет .expected"
    print(f"{n} [{b}] -> {status} | {vs}")
