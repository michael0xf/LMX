import re,sys
p=sys.argv[1]; L=open(p,encoding='utf-8').read().split('\n')
# methods: labels at 12 spaces
M=[]; cur=None
for n,l in enumerate(L,1):
    m=re.match(r'^            ([a-z_A-Z]+):$',l)
    if m: cur=[m.group(1),n,[]]; M.append(cur); continue
    if re.match(r'^        \S',l): cur=None
    if cur is not None: cur[2].append((n,l))
RUN=re.compile(r'\\(computed|statement|walked|run|called|pointed|placed|written_place|source_value|given|entered|bound|reached|loaded_item|listed|dispatched|started|material|materialized|aimed|slot|assigned|filled|executed|handed|asked)\(state')
CALL=re.compile(r'\\(computed|statement|walked|run|called|pointed|source_value|entered|body|dispatched|given|listed)\(state')
MADE=re.compile(r'(\\(create|create_shape|made|write|fresh|filled|copied|place|record|interned|intern|given|handed|copy|merge|selected|slice)\(|state\\(answer|target|supplied|result|material|slot_owner|stored_into|thrown|payload)|magnitude)')
out=[]
for name,start,B in M:
    calls=[n for n,l in B if CALL.search(l) and not l.strip().startswith('#')]
    if not calls: continue
    decl={}
    for n,l in B:
        for m in re.finditer(r'\b([a-z_]+) :(@+[A-Za-z]*) ?(.*)$',l):
            v,t,e=m.groups()
            if t in('@StaticValue','@KernelArena','@char','@InterpreterFrame','@size_t','@int','@WalkState','@KernelTypeFields','@ThreadFields'): continue
            if MADE.search(e): decl.setdefault(v,(n,t,e))
        m=re.match(r'^\s+([a-z_]+) := (.*)$',l)
        if m and MADE.search(m.group(2)) and re.search(r'KernelLmx|byte|\(@\)',m.group(2)): decl.setdefault(m.group(1),(n,'?',m.group(2)))
    for v,(dn,t,e) in decl.items():
        for c in calls:
            if c<=dn: continue
            use=[n for n,l in B if n>c and re.search(r'(?<![\\a-z_])%s\b(?!\\?\()'%v,l) and not re.match(r'^\s+%s :?[@:]'%v,l) and not l.strip().startswith('#')]
            if not use: continue
            near=[l for n,l in B if c-6<=n<=c]
            keep=any(('save(state %s)'%v) in l for l in near)
            if not keep: out.append((name,start,v,dn,e.strip()[:80],c,[l for n,l in B if n==c][0].strip()[:80],use[0]))
            break
for o in out: print('\t'.join(map(str,o)))
print(len(out),'pairs in',len(M),'methods',file=sys.stderr)
