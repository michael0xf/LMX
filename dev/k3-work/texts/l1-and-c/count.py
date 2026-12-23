import sys,re,collections
node=re.compile(r'^([ |`-]*)(\w+) 0x([0-9a-f]+) ?(.*)$')
class N: __slots__=('d','k','r','ch','a')
def T(r):
    m=re.findall(r"'([^']*)'(?::'([^']*)')?",r)
    return (m[0][1] or m[0][0]) if m else ''
cv=collections.Counter();con=collections.Counter();args=collections.Counter();pars=collections.Counter();callee=collections.Counter();sz=collections.Counter()
mem=collections.Counter();addr=collections.Counter();loc=collections.Counter();order=0;rec=collections.Counter();va=collections.Counter();res=collections.Counter();incdec=collections.Counter();nfun=0;order2=0;orderw=[]
def strip(n):
    while n.k in('ParenExpr','ImplicitCastExpr','CStyleCastExpr') and n.ch: n=n.ch[-1]
    return n
def const(n):
    n=strip(n)
    if n.k in('IntegerLiteral','CharacterLiteral','UnaryExprOrTypeTraitExpr'): return True
    if n.k in('UnaryOperator','BinaryOperator') and n.ch: return all(const(c) for c in n.ch)
    return False
def hascall(n): return n.k=='CallExpr' or any(hascall(c) for c in n.ch)
def walk(n,fn):
    global order,order2
    k=n.k
    if k=='ImplicitCastExpr':
        cs=re.findall(r'<([A-Z]\w+)>',n.r); c=cs[-1] if cs else ''
        if c in('IntegralCast','IntegralToFloating'):
            f=T(n.ch[0].r); t=T(n.r)
            (con if const(n.ch[0]) else cv)[f+' -> '+t]+=1
    elif k=='CallExpr':
        a=n.ch[1:]; args[len(a)]+=1
        c=strip(n.ch[0]); 
        if c.k=='DeclRefExpr' and ' Function ' in c.r:
            nm=re.search(r"Function 0x\w+ '([^']*)'",c.r)[1]; callee['l_ method' if nm.startswith('l_') else 'other: '+nm]+=1
            if '...' in c.r: va[nm]+=1
        else: callee['through a pointer']+=1
        if sum(hascall(x) for x in a)>=2: order+=1
        t=T(n.r)
        if 'struct' in t and '*' not in t: rec['call answers '+t]+=1
    elif k=='BinaryOperator':
        o=re.findall(r"'([^']*)'",n.r)[-1]
        if o not in('&&','||','=',',') and len(n.ch)==2 and hascall(n.ch[0]) and hascall(n.ch[1]): order2+=1
        if o=='=' and '*' not in T(n.r) and T(n.r).startswith('struct'): rec['assigned '+T(n.r)]+=1
    elif k=='UnaryExprOrTypeTraitExpr':
        sz[re.sub(r".*(sizeof|alignof)\s*",r'\1 ',n.r)]+=1
    elif k=='MemberExpr':
        mem[T(strip(n.ch[0]).r) if n.ch else '?']+=1
    elif k=='UnaryOperator' and n.r.rstrip().find("'&'")>=0:
        s=strip(n.ch[0]); addr[s.k+(' local' if s.k=='DeclRefExpr' and ' Var ' in s.r else ' formal' if s.k=='DeclRefExpr' and 'ParmVar' in s.r else ' function' if s.k=='DeclRefExpr' and ' Function ' in s.r else '')]+=1
    elif k=='VarDecl':
        t=T(n.r); loc['record' if t.startswith('struct') and '*' not in t else 'array' if '[' in t else 'pointer' if '*' in t else t]+=1
    for c in n.ch: walk(c,fn)
def fun(n):
    global nfun
    if any(c.k=='CompoundStmt' for c in n.ch) and " static" in n.r or (any(c.k=='CompoundStmt' for c in n.ch) and ' main ' in n.r):
        nfun+=1; p=[c for c in n.ch if c.k=='ParmVarDecl']; pars[len(p)]+=1
        if any(T(c.r).startswith('struct') and '*' not in T(c.r) for c in p): rec['formal by value']+=1
        for c in n.ch: walk(c,n)
st=[]
root=None
def close(to):
    while st and st[-1].d>=to:
        x=st.pop()
        if x.k=='FunctionDecl': fun(x)
        elif st and st[0].k=='FunctionDecl': st[-1].ch.append(x)
def wrapch(): pass
for line in sys.stdin:
    m=node.match(line.rstrip('\n'))
    if not m: continue
    d=len(m[1]);
    close(d)
    n=N(); n.d=d;n.k=m[2];n.r=m[4];n.ch=[];n.a=m[3]
    if n.k=='TranslationUnitDecl': continue
    st.append(n)
close(0)
print('functions with a body',nfun)
for n,c in (('conversions of a value at run time',cv),('conversions of a constant',con),('actuals of a call',args),('formals of a function',pars),('callee',callee),('variable arguments',va),('sizeof, alignof',sz),('fields read or written, by what stands left',mem),('address of',addr),('locals',loc),('records by value',rec)):
    print('==',n,sum(c.values()))
    print('   '+'; '.join('%s %d'%(a,b) for a,b in (sorted(c.items()) if n[:7] in('actuals','formals') else c.most_common(22))))
print('calls with a call in two or more actuals',order,'; operators with a call on both sides',order2)
