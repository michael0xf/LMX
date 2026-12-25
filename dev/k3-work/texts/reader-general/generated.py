# generated.py write OUT.lm2 | check PRINTED: every combination of prefix, postfix and infix signs around names, to depth 2, without brackets and with all the brackets that the table prescribes
# (set by the parser below, which knows the table and nothing of the Reader). The two graphs have to be the same but for the cells of the brackets themselves
import sys,re,itertools
PRE={'-':130,'+':130,'~':130,'!':140,'@':160,'\\':140,'++':140,'--':140}; POST={'@':155,'++':150,'--':150}
INF={'\\':(150,0),'+':(100,0),'*':(110,0),'**':(131,1),'=':(70,0),'&&':(30,0),':=':(10,1)}
SIGNS=sorted(set(PRE)|set(POST)|{'**','->','-=','+=','~=','!=','@=','&&'},key=len,reverse=True)
def fused(run):      # does the scanner cut this run of signs as it was put together?
    s=''.join(run); out=[]
    while s:
        k='\\' if s[0]=='\\' else '@' if s[0]=='@' else next(x for x in SIGNS if s.startswith(x)); out.append(k); s=s[len(k):]
    return out!=list(run)
def tree(toks):
    pos=0
    def expr(least):
        nonlocal pos
        kind,s=toks[pos]; pos+=1
        left=(s,) if kind=='name' else ('pre',s,expr(PRE[s]+1))
        while pos<len(toks):
            kind,s=toks[pos]
            if kind=='post':
                if POST[s]<least: break
                pos+=1; left=('post',s,left)
            else:
                p,right=INF[s]
                if p<least: break
                pos+=1; left=('inf',s,left,expr(p if right else p+1))
        return left
    t=expr(0); assert pos==len(toks); return t
def full(t,top=1):
    if len(t)==1: return t[0]
    s=t[1]+full(t[2],0) if t[0]=='pre' else full(t[2],0)+t[1] if t[0]=='post' else full(t[2],0)+('\\' if t[1]=='\\' else ' %s '%t[1])+full(t[3],0)
    return s if top else '('+s+')'
def text(toks): return ''.join(' %s '%s if k=='inf' and s!='\\' else s for k,s in toks)
def operand(name,pres,posts): return [('pre',p) for p in pres]+[('name',name)]+[('post',p) for p in posts]
def cases():
    P=[()]+[(a,) for a in PRE]; P2=P+[x for x in itertools.product(PRE,PRE) if not fused(x)]; Q=[()]+[(a,) for a in POST]; Q2=Q+[x for x in itertools.product(POST,POST) if not fused(x)]
    seen=set()
    def give(*parts):
        toks=[]
        for p in parts: toks+=[p] if isinstance(p,tuple) else p
        for i,(k,s) in enumerate(toks):     # signs glued across a path: the run between two names
            if k=='inf' and s=='\\':
                a=i
                while toks[a-1][0]=='post': a-=1
                b=i
                while toks[b+1][0]=='pre': b+=1
                if fused([x[1] for x in toks[a:b+1]]): return
        w=text(toks)
        if w.startswith('---'): return     # a fence
        if w not in seen: seen.add(w); out.append((w,full(tree(toks))))
    out=[]
    for a in P2:
        for b in Q2: give(operand('f',a,b))
    for a in P2:
        for b in Q: give([('name','p')],('inf','\\'),operand('f',a,b))
    for a,b,c,d in itertools.product(P,Q,P,Q): give(operand('p',a,b),('inf','\\'),operand('f',c,d))
    for a,b in itertools.product(P,P): give([('name','p')],('inf','\\'),operand('f',a,()),('inf','\\'),operand('g',b,()))
    for s in INF:
        if s!='\\':
            for a,b,c in itertools.product(P,Q,P): give(operand('p',a,b),('inf',s),operand('f',c,()),('inf','\\'),[('name','g')])
    return out
def norm(s): # the printed graph as nested lists, a nameless cell with one thing in it being that thing, and a path begun by a bracketed path one path
    toks=re.findall(r'\{|\}|[^\s{}]+',s); i=0
    def many():
        nonlocal i
        r=[]
        while i<len(toks) and toks[i]!='}':
            h=toks[i]; i+=1
            if i<len(toks) and toks[i]=='{': i+=1; k=many(); i+=1; r.append(k[0] if h=='.' and len(k)==1 else (h,k[0][1]+tuple(k[1:])) if h=='\\' and len(k)>1 and k[0][0]=='\\' and len(k[0][1])>1 and isinstance(k[0],tuple) else (h,tuple(k)))
            else: r.append(h)
        return r
    return many()
C=cases()
if sys.argv[1]=='back':       # back OUT.lm2 PROBE.lm2: each text and its bracketed form is read, written by toLmx, and read again; `backcheck PRINTED` compares the two graphs
    q=lambda x:x.replace('\\','\\\\')
    src=open(sys.argv[3],encoding='utf-8').read(); i=src.index('    text:\n        text :@char')
    L=[x for c in C for x in c]
    body='''    text:
        text :@char
        return: int
        shown:
            home :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
            at :size_t 0U
            while: text[at] != 0
                past :size_t at
                while: text[past] != '\\n'
                    past := past + 1U
                refused :@P0Document 0
                graph :@KernelLmx L1Graph\\arena_bytes_count_refusal\\read(home text + at past + 1U - at @refused)
                again :@KernelLmx 0
                made :@KernelLmx 0
                if: graph != 0
                    made := Writer\\arena_structure\\text(home graph)
                if: made != 0
                    written :@char (cast: (@char) made\\storage)
                    again := L1Graph\\arena_bytes_count_refusal\\read(home written length(made) @refused)
                    k :size_t 0U
                    while: k < length(made)
                        c.printf("%c" (cast: (int) written[k]))
                        k := k + 1U
                c.printf("|")
                if: again = 0
                    c.printf("REFUSED|REFUSED\\n")
                if: again != 0
                    k :size_t 0U
                    while: k < length(graph)
                        ProbeShape\\arena_cell_deep\\shown(home (cast: (@@) graph\\storage) + k, 1)
                        k := k + 1U
                    c.printf("|")
                    k := 0U
                    while: k < length(again)
                        ProbeShape\\arena_cell_deep\\shown(home (cast: (@@) again\\storage) + k, 1)
                        k := k + 1U
                    c.printf("~\\n")
                at := past + 1U
            return: 0
    ---
    return: int
    run:
'''+''.join('        ProbeShape\\text\\shown("%s")\n'%''.join(q(x)+'\\n' for x in L[k:k+40]) for k in range(0,len(L),40))+'        return: 0\nend: ProbeShape\n'
    open(sys.argv[2],'w',encoding='utf-8').write(src[:i]+body); print(len(L),'texts')
elif sys.argv[1]=='backcheck':
    L=[x for c in C for x in c]; R=open(sys.argv[2],encoding='utf-8',errors='replace').read(); R=re.split(r'(?<=~)\n|(?<=REFUSED\|REFUSED)\n',R); bad=0; longer=0
    for w,r in zip(L,R):
        out,a,b=r.rstrip('~').rsplit('|',2); out=out.strip()
        if a!=b or a=='REFUSED':
            bad+=1
            if len(sys.argv)>3 or bad<=20: print('%-20s written %-22r %s | %s'%(w,out,a,b))
        elif out!=w: longer+=1
    print(len(L),'texts,',len(R)-1,'answers;',bad,'read back otherwise;',longer,'written otherwise than they stood, with the same graph')
elif sys.argv[1]=='write':
    q=lambda x:x.replace('\\','\\\\')
    src=open(sys.argv[3],encoding='utf-8').read(); i=src.index('    text:\n        text :@char'); 
    L=[x for c in C for x in c]
    body='''    text:
        text :@char
        return: int
        shown:
            home :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
            at :size_t 0U
            while: text[at] != 0
                past :size_t at
                while: text[past] != '\\n'
                    past := past + 1U
                refused :@P0Document 0
                graph :@KernelLmx L1Graph\\arena_bytes_count_refusal\\read(home text + at past + 1U - at @refused)
                if: graph = 0
                    c.printf("REFUSED")
                if: graph != 0
                    k :size_t 0U
                    while: k < length(graph)
                        ProbeShape\\arena_cell_deep\\shown(home (cast: (@@) graph\\storage) + k, 1)
                        k := k + 1U
                c.printf("\\n")
                at := past + 1U
            return: 0
    ---
    return: int
    run:
'''+''.join('        ProbeShape\\text\\shown("%s")\n'%''.join(q(x)+'\\n' for x in L[k:k+40]) for k in range(0,len(L),40))+'        return: 0\nend: ProbeShape\n'
    open(sys.argv[2],'w',encoding='utf-8').write(src[:i]+body); print(len(C),'texts')
else:
    R=[x for x in open(sys.argv[2],encoding='utf-8',errors='replace').read().split('\n')]
    R=R[:2*len(C)]; bad=0
    for k,(a,b) in enumerate(C):
        x,y=R[2*k],R[2*k+1]
        if 'REFUSED' in x+y or norm(x)!=norm(y):
            bad+=1
            if len(sys.argv)>3 or bad<=25: print('%-16s %-24s |%s |%s'%(a,b,x,y))
    print(len(C),'texts,',bad,'not the same')
