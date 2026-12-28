# apply.py KERNELTREE: slice 4 of the name table, in the three tests that name the layouts it took away (texts, 28 December 2026).
# KERNELTREE is the root of the kernel tree, the folder that holds kernel/ and tests/. Run it after slice4/apply.py on the same tree.
# tests/sljit_places.lm2: the checks of KernelAssociationFields, KernelReserveFields and KernelNameIndex (of_6, of_10, of_28) with their calls;
#   the fields native_index and root_marks of the KernelRootFields check and the five removed fields of the KernelArena check; three names of the spelled probe.
# tests/sljit_call_index.lm2: its own copy of KernelArena loses the five removed fields.
# tests/interpreter_sizes.lm2: the sizeof of the live KernelIndexedAssociationFields instead of KernelAssociationFields. The expected size is the C sizeof of the same layout, so no number is recomputed.
# By the exact text; a second run refuses. Every text is found once before anything is written, so a refusal changes no file. Other checks of the tests stay.
import sys,glob,os,re
K=sys.argv[1].rstrip('/')+'/'
def rd(f): return open(K+f,encoding='utf-8',newline='').read()
def wr(f,s): open(K+f,'w',encoding='utf-8',newline='').write(s)
def one(f,s,a):
    if s.count(a)!=1: sys.exit('%s: %d places of %r'%(f,s.count(a),a[:90]))
    return s.index(a)
def cut(f,s,a,b=''):
    i=one(f,s,a); return s[:i]+b+s[i+len(a):]
def check(f,s,name,must):
    """the check `        name:` at indent 8 with its body; the body ends with `            return: wrong`; `must` names the layout it checks"""
    L=s.split('\n'); h=' '*8+name+':'
    at=[i for i,x in enumerate(L) if x==h]
    if len(at)!=1: sys.exit('%s: %d checks %s'%(f,len(at),name))
    i=at[0]; j=i+1
    while j<len(L) and (L[j]=='' or len(L[j])-len(L[j].lstrip(' '))>8): j+=1
    if L[j-1]!='            return: wrong' or not any(must in x for x in L[i+1:j]): sys.exit('%s: %s is not the check of %s'%(f,name,must))
    return '\n'.join(L[:i]+L[j:])
out={}
# tests/sljit_places.lm2
f='tests/sljit_places.lm2'; s=rd(f)
for name,must in (('of_6','"KernelAssociationFields"'),('of_10','"KernelReserveFields"'),('of_28','"KernelNameIndex"')):
    s=check(f,s,name,must)
for line in (
    r'            wrong += asked\differs(lowered "KernelRootFields" "native_index" (cast: (size_t) ((cast: (@byte) @(one\native_index)) - base)))',
    r'            wrong += asked\differs(lowered "KernelRootFields" "root_marks" (cast: (size_t) ((cast: (@byte) @(one\root_marks)) - base)))',
    r'            wrong += asked\differs(lowered "KernelArena" "rows_sealed" (cast: (size_t) ((cast: (@byte) @(one\rows_sealed)) - base)))',
    r'            wrong += asked\differs(lowered "KernelArena" "rows_older" (cast: (size_t) ((cast: (@byte) @(one\rows_older)) - base)))',
    r'            wrong += asked\differs(lowered "KernelArena" "natives_older" (cast: (size_t) ((cast: (@byte) @(one\natives_older)) - base)))',
    r'            wrong += asked\differs(lowered "KernelArena" "kernel_names" (cast: (size_t) ((cast: (@byte) @(one\kernel_names)) - base)))',
    r'            wrong += asked\differs(lowered "KernelArena" "kernel_spellings" (cast: (size_t) ((cast: (@byte) @(one\kernel_spellings)) - base)))',
    ):
    s=cut(f,s,line+'\n')
for n in ('6','10','28'):
    s=cut(f,s,r'        wrong += records\of_'+n+'(lowered)'+'\n')
for entry in (r'            r6 :@KernelAssociationFields 0\n', r'            r10 :@KernelReserveFields 0\n', r'            r28 :@KernelNameIndex 0\n'):
    s=cut(f,s,entry)
out[f]=s
# tests/sljit_call_index.lm2: its own copy of KernelArena, in the source string
f='tests/sljit_call_index.lm2'; s=rd(f)
for field in ('rows_sealed :@ 0','rows_older :@ 0','natives_older :@ 0','kernel_names :@ 0','kernel_spellings :@ 0'):
    s=cut(f,s,'    '+field+r'\n')
out[f]=s
# tests/interpreter_sizes.lm2: the live layout in the text and in the sizeof of the same check
f='tests/interpreter_sizes.lm2'; s=rd(f)
OLD=r'        if: InterpreterSizes\text_expected\gives("main:\n    import: @layout\n    return: size_t\n    run:\n        return: sizeof(KernelAssociationFields)\n" (cast: (ulonglong) sizeof(KernelAssociationFields))) = 0'
s=cut(f,s,OLD,OLD.replace('KernelAssociationFields','KernelIndexedAssociationFields'))
out[f]=s
for f,s in out.items(): wr(f,s)
for p in sorted(glob.glob(K+'kernel/*.lm2')+glob.glob(K+'tests/*.lm2')):
    for n,x in enumerate(open(p,encoding='utf-8'),1):
        for w in ('KernelAssociationFields','KernelReserveFields','KernelNameIndex','native_index','root_marks','rows_sealed','rows_older','natives_older','kernel_names','kernel_spellings'):
            if re.search(r'\b'+w+r'\b',x): print('LEFT %s:%d %s'%(os.path.relpath(p,K),n,w))
print('slice 4 tests: sljit_places, sljit_call_index, interpreter_sizes')
