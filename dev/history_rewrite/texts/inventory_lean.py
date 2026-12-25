# inventory_lean.py COPY.git OUT.json MAIN: every branch and tag of the copy, main's own files protected; the inventory of ../rewrite.py (binary-only), the same form, for a copy with many commits and a computer with little memory.
# rewrite.py holds every file of every commit; here the binary blobs are found first, by the same signatures, and only they are followed through the trees, each tree read once.
import sys,json,subprocess,os,collections
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
import rewrite as R
src,out,main=Path(sys.argv[1]),Path(sys.argv[2]),sys.argv[3]
def git(*a): return subprocess.run(['git','-C',str(src),*a],check=True,stdout=subprocess.PIPE).stdout
prot={e.split()[2].decode() for e in git('ls-tree','-r','-z',main).split(b'\0') if e}
objs=sorted({l.split(b' ',1)[0].decode() for l in git('rev-list','--objects','--branches','--tags').splitlines()})
kinds=subprocess.run(['git','-C',str(src),'cat-file','--batch-check=%(objectname) %(objecttype)'],input='\n'.join(objs)+'\n',text=True,stdout=subprocess.PIPE,check=True).stdout.split('\n')
blobs=[l.split()[0] for l in kinds if l.endswith(' blob')]
binary={}
for oid,size,prefix in R.blob_prefixes(src,[b for b in blobs if b not in prot]):
    e=R.identify_binary(prefix)
    if e: binary[oid]=(size,e)
print(len(blobs),'blobs,',len(binary),'binary and not of main',flush=True)
cat=subprocess.Popen(['git','-C',str(src),'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
def tree(oid):
    cat.stdin.write(oid.encode()+b'\n'); cat.stdin.flush(); h=cat.stdout.readline().split(); d=cat.stdout.read(int(h[2])); cat.stdout.read(1); return d
memo={}
def follow(oid):
    # the binary leaves under a tree: (path, mode, blob)
    if oid in memo: return memo[oid]
    d=tree(oid); r=[]; i=0
    while i<len(d):
        s=d.index(b' ',i); z=d.index(b'\0',s); mode=d[i:s].decode(); name=os.fsdecode(d[s+1:z]); o=d[z+1:z+21].hex(); i=z+21
        if mode=='40000': r+=[(name+'/'+p,m,b) for p,m,b in follow(o)]
        elif o in binary: r.append((name,mode.zfill(6),o))
    memo[oid]=tuple(r); return memo[oid]
uses=collections.defaultdict(lambda: collections.defaultdict(list))
for l in git('log','--format=%H %T','--branches','--tags').decode().splitlines():
    c,t=l.split()
    for p,m,b in follow(t): uses[b][p,m].append(c)
res={}
for b,(size,e) in binary.items():
    ok=[k for k in sorted(uses[b]) if Path(k[0]).suffix.lower() in R.BINARY_SUFFIXES and k[1] in ('100644','100755')]; bad=sorted(set(uses[b])-set(ok))
    f=lambda ks:[{'path':p,'mode':m,'commits':sorted(uses[b][p,m])} for p,m in ks]
    res[b]={'paths':sorted({p for p,_ in ok}),'evidence':e,'bytes':size,'uses':f(ok),'blocked_uses':f(bad)}
json.dump(res,open(out,'w'))
s=collections.Counter(); n=collections.Counter()
for v in res.values():
    k=('BLOCKED ' if v['blocked_uses'] else '')+v['evidence']+' '+'/'.join((v['paths'] or [v['blocked_uses'][0]['path']])[0].split('/')[:2]); s[k]+=v['bytes']; n[k]+=1
for k,x in s.most_common(40): print(f'{x/1048576:9.1f} MiB {n[k]:5d} {k}')
