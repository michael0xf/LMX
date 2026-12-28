# program_methods.py BEFORE/lmx.c AFTER/lmx.c [WORD ...]: two products of one program by two tools. A product holds the kernel too, which differs between the tools; compared are the
# C methods of the program: those whose name holds lm_program or one of the WORDs (a module of the program). Exit 0 where none differs
import re,sys
def defs(f):
    t=open(f,encoding='utf-8',errors='replace').read()
    return {m[1]:re.sub(r'lm_shape_\d+','lm_shape',m[2]) for m in re.finditer(r'/\*@ definition (\S+)[^\n]*\*/\n(.*?\n}\n)',t,re.S)}
a,b=defs(sys.argv[1]),defs(sys.argv[2]); words=['lm_program']+sys.argv[3:]
own=lambda k: any(w in k for w in words)
gone=[k for k in a if own(k) and k not in b]; new=[k for k in b if own(k) and k not in a]; other=[k for k in a if own(k) and k in b and a[k]!=b[k]]
print('methods of the program',sum(map(own,a)),'gone',len(gone),'new',len(new),'different',len(other))
for n,l in (('gone',gone),('new',new),('different',other)):
    for k in l[:20]: print(' ',n,k)
sys.exit(1 if gone or new or other or not any(map(own,a)) else 0)
