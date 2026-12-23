"""The places of two kinds in the kernel's C, from clang's dump on stdin: comparisons < <= > >= of a char, and two calls whose order C leaves open. places.py lmx.c <folder>"""
import sys,re,os
src=open(sys.argv[1],encoding='latin-1').read().split('\n'); out=sys.argv[2]
node=re.compile(r'^([ |`-]*)(\w+) 0x[0-9a-f]+ ?(.*)$')
class N: pass
line=[0]; st=[]; ch=[]; od=[]
def strip(n):
    while n.k in('ParenExpr','ImplicitCastExpr','CStyleCastExpr') and n.ch: n=n.ch[-1]
    return n
def calls(n,acc):
    if n.k=='CallExpr':
        c=strip(n.ch[0]); m=re.search(r"Function 0x\w+ '([^']*)'",c.r); acc.append(m[1] if m else '(pointer)')
    for c in n.ch: calls(c,acc)
    return acc
def isch(n):
    return n.k=='ImplicitCastExpr' and '<IntegralCast>' in n.r and n.ch and "'char' <LValueToRValue>" in n.ch[0].r
def walk(n,f):
    if n.k=='BinaryOperator':
        o=re.findall(r"'([^']*)'",n.r)[-1]
        if o in('<','>','<=','>=') and any(isch(c) for c in n.ch): ch.append((n.l,f))
        if o not in('&&','||',',') and len(n.ch)==2:
            a,b=calls(n.ch[0],[]),calls(n.ch[1],[])
            if a and b: od.append((n.l,f,o,a,b))
    if n.k=='CallExpr':
        w=[calls(x,[]) for x in n.ch[1:]]; w=[x for x in w if x]
        if len(w)>1: od.append((n.l,f,'actuals',w[0],sum(w[1:],[])))
    for c in n.ch: walk(c,f)
def close(d):
    while st and st[-1].d>=d:
        x=st.pop()
        if x.k=='FunctionDecl':
            m=re.search(r"(\w+) '[^']*'(?: static)?",x.r)
            if any(c.k=='CompoundStmt' for c in x.ch) and m and (m[1].startswith('l_') or m[1]=='main'): walk(x,m[1])
        elif st and st[0].k=='FunctionDecl': st[-1].ch.append(x)
for t in sys.stdin:
    m=node.match(t.rstrip('\n'))
    if not m: continue
    close(len(m[1])); n=N(); n.d=len(m[1]); n.k=m[2]; n.r=m[3]; n.ch=[]
    g=re.match(r'(?:prev 0x\w+ )?<([^>]*)>(.*)',n.r); first=None
    if g:
        for part in re.split(r', ',g[1],1)+[g[2][:80]]:
            q=re.match(r' ?(?:line|/[^:]*|<stdin>|[\w./-]+\.[ch]):(\d+):\d+',part)
            if q: line[0]=int(q[1])
            if first is None: first=line[0]
    n.l=first or line[0]
    if n.k!='TranslationUnitDecl': st.append(n)
close(0)
def text(l): return src[l-1].strip()[:260] if 0<l<=len(src) else ''
short=lambda s: re.sub(r'_[0-9a-f]{8,16}$','',s)[2:] if s.startswith('l_') else s
with open(os.path.join(out,'char-comparisons.tsv'),'w') as f:
    f.write('# C line\tmethod\ttext of the C\n')
    for l,m in sorted(set(ch)): f.write('%d\t%s\t%s\n'%(l,short(m),text(l)))
with open(os.path.join(out,'call-order.tsv'),'w') as f:
    f.write('# C line\tmethod\tsign\tcalls on the one side\tcalls on the other\ttext of the C\n')
    for l,m,o,a,b in sorted(od,key=lambda x:(sorted(map(short,x[3]+x[4])),x[0])): f.write('%d\t%s\t%s\t%s\t%s\t%s\n'%(l,short(m),o,' '.join(map(short,a)),' '.join(map(short,b)),text(l)))
print('comparisons',len(ch),'rows',len(set(ch)),'; pairs of calls',len(od),'different sets of methods',len(set(tuple(sorted(set(map(short,a+b)))) for _,_,_,a,b in od)))
