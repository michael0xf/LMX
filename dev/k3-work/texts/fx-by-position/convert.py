# convert.py ROOT [write]: the calls of FxKernel's members are given by position (LMX_grammar/semantics 7.5.1: a call through a pointer takes its arguments by position; every member of FxKernel is a pointer to a method)
# The order is that of the signatures in docs/spec/patterns/LMX_Fn_Receivers/src/kernel_contracts.lmx. Where the names stand in that order, `name := ` alone is taken away; any other call is shown and nothing is written (mac-opus, 2 January 2027)
import re,subprocess,sys,collections
R=sys.argv[1].rstrip('/')+'/'; write='write' in sys.argv[2:]
ORDER={'signature':'subject','normalizeType':'token','signatureData':'inputs result labels','raise':'name payload','fieldNames':'source','renameFields':'target indices labels','acceptsRequirement':'candidate requirement consumer',
 'frameSlot':'frame index demand','arrayInfo':'source','arrayRead':'source index','arrayAdmit':'target value','arrayWrite':'target index value'}
fs=sorted(f for f in subprocess.run(['grep','-rlE',r'FxKernel\\','docs/spec','tests/doc_examples','tests/spec_revision_examples'],capture_output=True,text=True,cwd=R).stdout.split('\n'))
n=collections.Counter(); odd=[]; out={}
for f in fs:
    if not f or '/retired/' in f or '/history/' in f or not f.endswith(('.md','.lmx','.lm2','.lm3')): continue
    t=open(R+f,encoding='utf-8',newline='').read(); cut=[]
    for m in re.finditer(r'FxKernel\\(\w+)\(',t):
        d=1;i=m.end();names=[];start=i;place=0;seen=0;first=True
        while i<len(t) and d:
            c=t[i]
            if c=='"':
                i=t.index('"',i+1)+1; continue
            if c in '([': d+=1
            elif c in ')]': d-=1
            elif d==1:
                if c==',': place+=1
                a=re.match(r'([A-Za-z_]\w*)([ \t]*:=[ \t]*)',t[i:])
                if a and not re.match(r'[\w\\.]',t[i-1]):
                    names.append((a[1],place)); cut.append((i,i+a.end(),m.start())); i+=a.end(); continue
            i+=1
        if not names: continue
        want=ORDER.get(m[1],'').split(); line=t.count('\n',0,m.start())+1
        if any(p>=len(want) or want[p]!=k for k,p in names): odd.append('%s:%d %s %s'%(f,line,m[1],names))
        n[m[1]]+=1
    if cut:
        for a,b,_ in sorted(cut,reverse=True): t=t[:a]+t[b:]
        out[f]=t
print(sum(n.values()),'calls in',len(out),'files',dict(n))
if odd: print('NOT IN ORDER',len(odd)); print('\n'.join(odd)); sys.exit(1)
if write:
    for f,t in out.items(): open(R+f,'w',encoding='utf-8',newline='').write(t)
    print('written')
