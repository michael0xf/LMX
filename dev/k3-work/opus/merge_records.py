# python -I dev/k3-work/opus/merge_records.py BASE_REF THEIRS_REF OUT, from the root: main's parser-set-reference with the records that THEIRS moved against BASE,
# by record and never by line; a record that both main and THEIRS moved to different texts is told and main's is kept (exit 1)
import re,subprocess,sys
def raw(ref): return subprocess.run(["git","show",ref],capture_output=True,check=True).stdout
def load(b):
    r={}; order=[]; i=0
    while True:
        m=re.compile(rb"== (\d+) (\d+) (\d+)[^\n]*\n").search(b,i)
        if not m: break
        e=m.end()+int(m[2])+int(m[3]); n=int(m[1]); r[n]=b[m.start():e]; order.append((n,m.start(),e)); i=e
    return r,order
base,_=load(raw(sys.argv[1])); theirs,_=load(raw(sys.argv[2])); mb=raw("origin/main:lmx-dev/kernel-3/tests/parser-set-reference.txt"); main,order=load(mb)
out=b""; at=0; took=[]; both=[]
for n,a,e in order:
    out+=mb[at:a]; t=main[n]
    if theirs.get(n,base.get(n))!=base.get(n) and theirs[n]!=main[n]:
        if main[n]!=base.get(n): both.append(n)
        else: t=theirs[n]; took.append(n)
    out+=t; at=e
open(sys.argv[3],"wb").write(out+mb[at:]); print("taken",len(took),took); print("moved by both, main's kept:",both); sys.exit(1 if both else 0)
