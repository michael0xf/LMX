# partial_places.py: every `partial(F, X)` of the tracked texts of html/ and docs/spec, by balanced brackets: file, line, kind of X, the text.
# kind: one = `(5)`, a single expression in round brackets; several = `(2 3)`; empty = `()`; square = `[5]`; other = no bracket.
import subprocess,re,collections
R=subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip()+'/'
files=subprocess.run(['git','grep','-lI','partial(','--','html','docs/spec',':!html/search-index'],capture_output=True,text=True,cwd=R).stdout.split('\n')[:-1]
O,C='([{',')]}'
def close(t,i):
    d=0
    for k in range(i,min(len(t),i+600)):
        if t[k] in O:d+=1
        elif t[k] in C:
            d-=1
            if d==0:return k
    return -1
def parts(s):
    out=[];d=0;b=''
    for c in s:
        if c in O:d+=1
        elif c in C:d-=1
        if d==0 and c in ' ,;\n\t':
            if b:out.append(b)
            b=''
        else:b+=c
    if b:out.append(b)
    return out
SIGN=set('+ - * / % ** = != < > <= >= && || := & | ^ << >>'.split())
rows=[];n=collections.Counter()
for f in files:
    t=open(R+f,encoding='utf-8',errors='replace').read()
    for m in re.finditer(r'(?<![\w.])partial\(',t):
        e=close(t,m.end()-1)
        if e<0:continue
        w=parts(t[m.end():e])
        if len(w)<2:continue
        x=w[-1]
        if x[0]=='(' and x[-1]==')' and close(x,0)==len(x)-1:
            q=parts(x[1:-1]); k='empty' if not q else 'one' if len(q)==1 or (len(q)%2==1 and all(z in SIGN for z in q[1::2])) else 'several'
        elif x[0]=='[':k='square'
        else:k='other'
        a=t.count('\n',0,m.start())+1; rows.append((f,a,k,' '.join(t[m.start():e+1].split())[:220])); n[k]+=1
open(R+'dev/k3-work/texts/html-review/partial-one-argument-places.tsv','w',encoding='utf-8').write('file\tline\tkind\ttext\n'+''.join('%s\t%d\t%s\t%s\n'%r for r in rows))
print(dict(n)); one=[r for r in rows if r[2]=='one']; print(len(one),'of one in',len({r[0] for r in one}),'files; without json',len([r for r in one if not r[0].endswith('.json')]),'in',len({r[0] for r in one if not r[0].endswith('.json')}))
