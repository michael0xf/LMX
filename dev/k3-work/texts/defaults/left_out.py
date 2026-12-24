# left_out.py FOLDER…: the calls of kernel methods that leave out a formal with a default. Such a default is read from the graph of the program by a path, at each call, and the method that calls comes to need the pointer to that graph,
# and so does everybody who calls it: a method held by its address is then refused (23-24 December: writer.lm2, `saved`). A later folder's file stands in place of an earlier one's of the same name. By the text, not by the translator: a
# call whose actuals it cannot count is passed over
import os,re,sys
files={}
for d in sys.argv[1:]:
    for f in sorted(os.listdir(d)):
        if f.endswith('.lm2'): files[f]=os.path.join(d,f)
def code(l):
    out='';q=None
    for i,c in enumerate(l):
        if q:
            if c==q and l[i-1]!='\\': q=None
        elif c in '"\'': q=c
        elif c=='#': break
        out+=c
    return out.rstrip()
groups={}   # (Module, group) -> [name, has default]
for f,p in files.items():
    L=[code(l) for l in open(p,encoding='utf-8').read().split('\n')]
    module=None
    for i,l in enumerate(L):
        m=re.match(r'^    ([A-Z]\w*):$',l)
        if m: module=m.group(1); continue
        m=re.match(r'^        ([a-z_]\w*):$',l)
        if not (m and module): continue
        formals=[]; k=i+1; block=False
        while k<len(L):
            x=L[k]
            if x.strip()=='' : k+=1; continue
            ind=len(x)-len(x.lstrip())
            if ind<=8: break
            if ind>12: k+=1; continue
            s=x.strip()
            if s.startswith('return:'): k+=1; continue
            b=re.match(r'^(?:const: )?@*[\w.]+: (.*)$',s) if not s.endswith(':') else None
            if s.startswith('const: ') and ':' in s[7:]: s=s[7:]; b=None
            v=re.match(r'^(\w+) :(\S+)(?: (.*))?$',s)
            if v: formals.append((v.group(1),v.group(3) is not None))
            elif b: formals+= [(n,False) for n in b.group(1).split()]
            elif ',' in s and re.match(r'^\w+ :',s):
                for one in s.split(', '):
                    v=re.match(r'^(\w+) :(\S+)(?: (.*))?$',one)
                    if v: formals.append((v.group(1),v.group(3) is not None))
            elif s.endswith(':'): break
            k+=1
        groups[(module,m.group(1))]=formals
def actuals(s,i):
    # s[i] is '('; the actuals, by commas where there is one at the first level, else by spaces
    depth=0;q=None;parts=[];cur='';comma=False;j=i+1
    toks=[]
    while j<len(s):
        c=s[j]
        if q:
            cur+=c
            if c==q and s[j-1]!='\\': q=None
        elif c in '"\'': q=c;cur+=c
        elif c in '([': depth+=1;cur+=c
        elif c in ')]':
            if depth==0: break
            depth-=1;cur+=c
        elif c==',' and depth==0: comma=True;parts.append(cur);cur=''
        else: cur+=c
        j+=1
    else: return None
    parts.append(cur)
    if comma: return [p.strip() for p in parts if p.strip()]
    if not cur.strip(): return []
    if re.search(r' (\+|-|\*|/|%|&&|\|\||=|!=|<|>|<=|>=|&|\||<<|>>) ',cur): return None
    out=[];w='';depth=0;q=None
    for c in cur.strip():
        if q: w+=c; q=None if c==q else q; continue
        if c in '"\'': q=c
        if c in '([': depth+=1
        if c in ')]': depth-=1
        if c==' ' and depth==0:
            if w: out.append(w)
            w=''
        else: w+=c
    out.append(w); joined=[]
    for w in out:
        if joined and joined[-1].startswith('(cast:') and joined[-1].endswith(')'): joined[-1]+=' '+w
        else: joined.append(w)
    return joined
n=0
for f,p in files.items():
    for k,l in enumerate(open(p,encoding='utf-8').read().split('\n'),1):
        s=code(l)
        for m in re.finditer(r'\b([A-Z]\w*)\\(\w+)\\(\w+)\(',s):
            F=groups.get((m.group(1),m.group(2)))
            if not F or not any(d for _,d in F): continue
            a=actuals(s,m.end()-1)
            if a is None or any(':=' in x for x in a) or len(a)>=len(F): continue
            left=[x for x,d in F[len(a):] if d]
            if left and len(left)==len(F)-len(a): n+=1; print(f'{f}:{k}: {m.group(1)}\\{m.group(2)}\\{m.group(3)} leaves out {" ".join(left)}')
print(n,'calls')
