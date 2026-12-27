# stranger.py TOOLFOLDER OUTFOLDER: a copy of a tool that does not know its own kernel: one digit of the writer in the line of the C beside it that tells who wrote it is changed
import sys,os,re,shutil
a,b=sys.argv[1:3]; os.makedirs(b,exist_ok=True)
for n in ('lmx','lmx.lmx','lmx.build'): shutil.copy2(a+'/'+n,b+'/'+n)
t=open(a+'/lmx.c','rb').read(); m=re.search(rb'/\* text \d+ [0-9a-f]{16} \d+ ([0-9a-f]{16}) \*/',t)
assert m,'the line of the writer is not found: '+repr(t[:120])
i=m.end(1)-1; t=t[:i]+(b'0' if t[i:i+1]!=b'0' else b'1')+t[i+1:]; open(b+'/lmx.c','wb').write(t); print('stranger',m.group(0)[:100])
