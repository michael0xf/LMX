import re, subprocess, sys
from pathlib import Path
NL = chr(10)
HAIKU = Path("C:/Nyasha_Planet/LMX/dev/test_migration/haiku/part6")
RUN = "C:/Nyasha_Planet/LMX/dev/test_migration/sonnet/run_texts.py"
OUT = HAIKU / "d65" / "probe65.tsv"
TMP = HAIKU / "d65" / "_probe_tmp.lm3"
def answer(text, ext):
    tmp = TMP.with_suffix(ext)
    tmp.write_text(text, encoding="utf-8", newline=NL)
    o = subprocess.run(["python","-I","-B",RUN,"--exit","0",str(tmp)],capture_output=True,text=True,encoding="utf-8",errors="replace").stdout
    m = re.search(r"((build|run) answered [0-9]+)", o)
    if m: return m.group(1)
    return "PASS" if re.search(r"^exit 0 PASS", o, re.M) else "none"
for arg in sys.argv[1:]:
    p = Path(arg)
    ext = p.suffix
    lines = p.read_text(encoding="utf-8").split(NL)
    base = answer(NL.join(lines), ext)
    hits = []
    for i, l in enumerate(lines):
        if not l.strip() or l.lstrip().startswith("#"):
            continue
        cand = lines[:i] + lines[i+1:]
        if answer(NL.join(cand), ext) == "PASS":
            hits.append((i+1, l.strip()[:80]))
    with OUT.open("a", encoding="utf-8", newline=NL) as f:
        f.write(f"{p.name}\tbase {base}\t" + " | ".join(f"L{n}: {t}" for n, t in hits) + NL)
    print("done", p.name, base, len(hits), flush=True)
print("ALL", flush=True)
