import json, os, re, subprocess, sys
G="/opt/apps/LMX/build2/opus-lw/stage-linux-s5-14/opus-linux-s5-14-graph02/graph_trans-prod.exe"
REPO="/opt/apps/LMX/build2/opus-lw/str08-battery/repo"
REC="/opt/apps/LMX/build2/opus-lw/str08-battery/item2/out"
EXP=REPO+"/tests/parser/current/expectations.json"
OUT="/home/mtk/bat14/item3"
def atoi_after(text, needle):
    at=text.find(needle)
    if at<0: return None
    m=re.match(rb"\s*(-?\d+)", text[at+len(needle):])
    return int(m.group(1)) if m else None
rows=json.load(open(EXP))
k=0
tot=dict(rows=0,nested=0,empty=0,multiline=0,mix=0)
fails=[]; bytediff=[]; seen=[]
for e in rows:
    if e.get("exit")==1:  # refused: the bounds case keeps -1, no dir, no counter
        continue
    src=REPO+"/"+e["path"]
    p=subprocess.run([G,"0","entry","0","--","p0",src,"bounds"],stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    out=p.stdout
    flines=[l for l in out.split(b"\n") if l.startswith(b"FAIL")]
    c={w:atoi_after(out,b" "+w+b" ") for w in (b"rows",b"nested",b"empty",b"multiline",b"mix")}
    bad = (p.returncode!=0) or flines
    if bad: fails.append((k,e["path"],p.returncode,len(flines)))
    for w in (b"rows",b"nested",b"empty",b"multiline",b"mix"):
        v=c.get(w)
        if v is not None: tot[w.decode()]+=v
    rec=os.path.join(REC,str(k),"stdout")
    same=None
    if os.path.exists(rec):
        old=open(rec,"rb").read()
        same=(old==out)
        if not same: bytediff.append((k,e["path"],len(old),len(out)))
    seen.append((k,e["path"],p.returncode,bool(flines),same,c.get("rows"),c.get("nested"),c.get("empty"),c.get("multiline"),c.get("mix")))
    k+=1
with open(OUT+"/bounds_rows.tsv","w") as f:
    f.write("idx\tname\trc\tfail_lines\tstdout_same_as_str08\trows\tnested\tempty\tmultiline\tmix\n")
    for r in seen: f.write("\t".join(str(x) for x in r)+"\n")
with open(OUT+"/bounds_fails.tsv","w") as f:
    f.write("idx\tname\trc\tfail_lines\n")
    for r in fails: f.write("\t".join(str(x) for x in r)+"\n")
print("cases run:",k)
print("totals: rows %d nested %d empty %d multiline %d mix %d"%(tot["rows"],tot["nested"],tot["empty"],tot["multiline"],tot["mix"]))
print("failed cases:",len(fails))
print("stdout byte-identical to str08 records:",sum(1 for r in seen if r[4] is True),"of",len(seen),"(records missing:",sum(1 for r in seen if r[4] is None),")")
print("byte-differing:",len(bytediff))
for r in bytediff[:10]: print("  BYTEDIFF",r)
print("failing names:")
for r in fails: print("  FAIL",r[0],r[1],"rc",r[2],"faillines",r[3])
