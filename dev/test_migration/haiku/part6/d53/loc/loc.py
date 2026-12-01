import re, subprocess, sys
from pathlib import Path
NL = chr(10)
RUN = "C:/Nyasha_Planet/LMX/dev/test_migration/sonnet/run_texts.py"
def answer(path):
    o = subprocess.run(["python","-I","-B",RUN,"--exit","0",str(path)],capture_output=True,text=True,encoding="utf-8",errors="replace").stdout
    m = re.search(r"((build|run) answered [0-9]+)", o)
    if m: return m.group(1)
    return "PASS" if re.search(r"^exit 0 PASS", o, re.M) else "none"
def variants(src, drops, prefix):
    lines = Path(src).read_text(encoding="utf-8").split(NL)
    res = []
    for pat in drops:
        keep = [l for l in lines if pat not in l]
        if len(keep) == len(lines):
            res.append((pat, "NOT FOUND")); continue
        p = Path(prefix + "_" + re.sub(r"[^A-Za-z0-9]+", "_", pat)[:30] + ".lm2")
        p.write_text(NL.join(keep), encoding="utf-8", newline=NL)
        res.append((pat, answer(p)))
    return res
if __name__ == "__main__":
    src = sys.argv[1]; prefix = sys.argv[2]; drops = sys.argv[3:]
    for pat, a in variants(src, drops, prefix):
        print(f"drop [{pat}] -> {a}")
