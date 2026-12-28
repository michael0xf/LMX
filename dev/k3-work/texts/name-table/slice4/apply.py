# apply.py KERNELFOLDER: slice 4 of the tables of the graph (texts, 28 December 2026): what the dense tables left without a caller or a reader goes.
# Over base231 + fifth's apply_table, apply_names + sonnet's apply_fillers + mac-sonnet's address-hash + slice3/apply.py. By the exact text; a second run refuses.
# The chain record of an association and of a reserve, the derived index of names, the cells and bounds of the old chains. No behaviour changes: no method that is called is touched.
import sys,re
K=sys.argv[1].rstrip('/')+'/'
def rd(f): return open(K+f,encoding='utf-8',newline='').read()
def wr(f,s): open(K+f,'w',encoding='utf-8',newline='').write(s)
def one(f,s,a):
    if s.count(a)!=1: sys.exit('%s: %d places of %r'%(f,s.count(a),a[:90]))
    return s.index(a)
def group(f,name,indent,comments=True):
    """the group `name:` at the indent goes with the comment lines right above it, up to the next line of that indent or less; a closing fence of its own goes too"""
    L=rd(f).split('\n'); h=' '*indent+name+':'
    at=[i for i,x in enumerate(L) if x==h]
    if len(at)!=1: sys.exit('%s: %d groups %s'%(f,len(at),name))
    i=at[0]; j=i+1
    while j<len(L) and (L[j]=='' or len(L[j])-len(L[j].lstrip(' '))>indent): j+=1
    if j<len(L) and re.fullmatch(' '*indent+'-{3,}',L[j]): j+=1
    if comments:
        while re.match(' '*indent+'#',L[i-1]): i-=1
    wr(f,'\n'.join(L[:i]+L[j:]))
def lines(f,*texts):
    s=rd(f)
    for t in texts:
        i=one(f,s,t); s=s[:i]+s[i+len(t):]
    wr(f,s)
def ed(f,a,b):
    s=rd(f); i=one(f,s,a); wr(f,s[:i]+b+s[i+len(a):])

group('records.lm2','arena_association',8)
group('tables.lm2','head_key',8)
for n in ('head_to_size_t','size_t_to_size_t','arena_slots_to_ref_name_index','name_index_row','name_index_address'): group('names.lm2',n,8)
# the comment above the hash told of the derived tables
s=rd('names.lm2'); i=one('names.lm2',s,'        # The derived tables of the relation. A table is a KernelNameIndex'); j=s.index('        address_to_size_t:\n',i); wr('names.lm2',s[:i]+s[j:])
for n in ('KernelAssociationFields','KernelReserveFields','KernelNameIndex'): group('layout.lm2',n,8,comments=False)
# the cells of the roots that nobody reads
lines('names.lm2','                (roots\\native_index)@ := 0\n','                (roots\\root_marks)@ := 0\n')
lines('ownership.lm2','                (into\\root_marks)@ := 0\n')
s=rd('types.lm2')
for owner,arg,back in (('roots','','0'),('into','','1')):
    for cell in ('native_index','root_marks'):
        p=re.compile(r'(?m)(^ *# the cell of the marks of the prepared roots, empty\n)?^ *'+owner+r'\\'+cell+r' := .*\n *if: '+owner+r'\\'+cell+r' = 0\n *return: '+back+r'\n')
        if len(p.findall(s))!=1: sys.exit('types.lm2: %s %s: %d'%(owner,cell,len(p.findall(s))))
        s=p.sub('',s)
wr('types.lm2',s)
def field(f,name,typed):
    """a field on a line of its own, with the comment lines right above it"""
    L=rd(f).split('\n'); at=[i for i,x in enumerate(L) if x.strip()=='%s %s'%(name,typed)]
    if len(at)!=1: sys.exit('%s: %d fields %s'%(f,len(at),name))
    i=at[0]; j=i+1
    while L[i-1].strip().startswith('#'): i-=1
    wr(f,'\n'.join(L[:i]+L[j:]))
field('layout.lm2','native_index',':@@'); field('layout.lm2','root_marks',':@@')
# rows_sealed carries the comment of the bounds; natives_sealed stays: it says that the kernel was read in the sealed run (stub.lm2)
field('layout.lm2','rows_sealed',':@')
lines('layout.lm2','            rows_older :@\n','            natives_older :@\n','            kernel_spellings :@\n')
field('layout.lm2','kernel_names',':@')
s=rd('layout.lm2'); i=one('layout.lm2',s,'            natives_sealed :@\n'); b=s.rindex('\n',0,i-1)+1
while s[b:].lstrip(' ').startswith('#'):
    p=s.rindex('\n',0,b-1)+1
    if not s[p:].lstrip(' ').startswith('#'): break
    b=p
if not s[b:i].lstrip(' ').startswith('#'): b=i
wr('layout.lm2',s[:b]+'            # the kernel\'s table of `native`, made in the sealed run: 0 where the kernel was not read (kernel/stub.lm2 program_to_ref_lmx read)\n'+s[i:])
lines('arena.lm2','                arena\\rows_sealed := 0\n','                arena\\rows_older := 0\n','                arena\\natives_older := 0\n','                arena\\kernel_names := 0\n','                arena\\kernel_spellings := 0\n')
for w in ('KernelAssociationFields','KernelReserveFields','KernelNameIndex','native_index','root_marks','rows_sealed','rows_older','natives_older','kernel_names','kernel_spellings','head_key','arena_association'):
    import glob,os
    for p in glob.glob(K+'*.lm2'):
        for n,x in enumerate(open(p,encoding='utf-8')):
            if re.search(r'\b'+w+r'\b',x): print('LEFT %s:%d %s'%(os.path.basename(p),n+1,x.strip()[:110]))
print('slice 4 lies')
