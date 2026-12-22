# python -I dev/k3-work/opus/orc.py <a parser-set-reference.txt>, from the root of the repository: the records that the file moves against main, beside the oracle (dev/k3-actors/fable/ORACLE-*.txt)
from pathlib import Path
import re,sys,difflib,subprocess
sys.stdout.reconfigure(encoding="utf-8")
def load(b):
    r={}; i=0
    while True:
        m=re.compile(rb"== (\d+) (\d+) (\d+)[^\n]*\n").search(b,i)
        if not m: break
        a=m.end(); nb,tb=int(m[2]),int(m[3]); r[int(m[1])]=(b[a:a+nb].decode(),b[a+nb:a+nb+tb].decode()); i=a+nb+tb
    return r
new=load(Path(sys.argv[1]).read_bytes()); old=load(subprocess.run(["git","show","origin/main:lmx-dev/kernel-3/tests/parser-set-reference.txt"],capture_output=True).stdout)
o={}
for f in ("ORACLE-PATHS-20261222.txt","ORACLE-OPERATIONS-20261222.txt"): o.update(load(Path("dev/k3-actors/fable/"+f).read_bytes()))
moved=[n for n in new if new[n][1]!=old.get(n,("",""))[1]]
def same(e,g):
    e,g=e.strip(),g.strip()
    if e==g: return "agree"
    if e.startswith("REFUSED") and g.startswith("REFUSED"):
        ec,ep=e.split()[1:3]; gc,gp=g.split()[1:3]
        if ec in ("?",gc) and ep=="?:?": return "agree, open place %s %s"%(gc,gp)
        return "both refuse"
    return "DIFFER"
print("moved",len(moved),"no oracle:",[n for n in moved if n not in o])
for n in moved:
    if n not in o: continue
    v=same(o[n][1],new[n][1]); 
    if v=="agree": continue
    src=Path(new[n][0]).read_text(encoding="utf-8")
    print("==",n,v,repr(src[:160]))
    if v!="DIFFER":
        gp=new[n][1].split()[2]; l,c=map(int,gp.split(":")); ln=src.split("\n")[l-1] if l<=len(src.split("\n")) else ""; print("   reader",new[n][1].strip(),"oracle",o[n][1].strip(),"at:",repr(ln[max(0,c-1):c+3]))
    else: print("\n".join(l for l in difflib.unified_diff(o[n][1].split("\n"),new[n][1].split("\n"),"oracle","reader",lineterm="",n=1))[:900])
print("agree exactly:",[n for n in moved if n in o and same(o[n][1],new[n][1])=="agree"])
