# fast.py COPY.git OUTFOLDER CANDIDATES.json MAIN REFS.json [CUT]: what trial.py does by ../rewrite.py, the same commits to the byte, in minutes: one process reads the objects, a tree is rewritten once, and the changed
# objects are written straight into the new store. The rules are those of rewrite.py (tree_filter, mapped_commit, plan_graph itself). The candidate is checked by git: fsck, reachability, the tree of main, and the
# difference of every pair of trees. Nothing is sent anywhere.
import sys,json,datetime,hashlib,zlib,os,re,subprocess,shutil,time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent)); sys.setrecursionlimit(10000)
import rewrite as R
src,out,cand,main=Path(sys.argv[1]).resolve(),Path(sys.argv[2]).resolve(),Path(sys.argv[3]),sys.argv[4]; want=json.load(open(sys.argv[5])); cut=sys.argv[6] if len(sys.argv)>6 else ''
t0=time.time(); say=lambda *a: print(f'{time.time()-t0:6.0f} s',*a,flush=True)
R.full_mirror(src); refs=R.refs(src); assert refs==want and refs['refs/heads/main']==main,'the refs are not those frozen'
assert all(r.startswith('refs/heads/') for r in refs) and all(R.git(src,'cat-file','-t',o).strip()==b'commit' for o in refs.values()),'only branches here'
cutoff=int(datetime.datetime.fromisoformat(cut+'T03:00:00+00:00').timestamp()) if cut else None
kept,dropped=R.plan_graph(src,list(refs.values()),cutoff)
assert not out.exists(); out.mkdir(); st=out/'staging.git'; R.git(out,'init','-q','--bare','--initial-branch=main',str(st)); (st/'objects/info/alternates').write_text(str(src/'objects')+'\n')
cat=subprocess.Popen(['git','-C',str(src),'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,env=R.ENV)
def read(oid,kind):
    cat.stdin.write(oid.encode()+b'\n'); cat.stdin.flush(); h=cat.stdout.readline().split(); assert h[1]==kind,(oid,h); d=cat.stdout.read(int(h[2])); cat.stdout.read(1); return d
written=0
def write(kind,d):
    global written
    raw=kind+b' '+str(len(d)).encode()+b'\0'+d; o=hashlib.sha1(raw).hexdigest(); p=st/'objects'/o[:2]/o[2:]
    if not p.exists(): p.parent.mkdir(exist_ok=True); p.write_bytes(zlib.compress(raw,1)); written+=1
    return o
def entries(d):
    i=0
    while i<len(d): z=d.index(b'\0',i); yield d[i:z+1],d[z+1:z+21].hex(); i=z+21
# the old binaries: a blob with a use that is no plain binary file stays whole, as the tool of December wants; main's own are never among them
rows=json.load(open(cand)); go={o for o,v in rows.items() if not v['blocked_uses']}
prot={e.split()[2].decode() for e in R.git(src,'ls-tree','-r','-z',main).split(b'\0') if e}; assert not go&prot
memo={}; seen=set()
def tree(oid):
    if oid in memo: return memo[oid]
    d=read(oid,b'tree'); f=bytearray()
    for e,c in entries(d):
        mode=e.split(b' ',1)[0]
        if mode==b'40000':
            c,empty=tree(c)
            if empty: continue
        elif mode!=b'160000' and c in go: seen.add(c); continue
        f+=e+bytes.fromhex(c)
    memo[oid]=(oid,False) if f==d else (write(b'tree',bytes(f)),not f)
    return memo[oid]
mapping={}; pairs={}
for old,parents in kept.items():
    o=read(old,b'commit'); h,m=R.object_parts(o); ot=h[0].split()[1].decode(); nt=tree(ot)[0]; pairs[ot]=nt
    nh=[b'tree '+nt.encode()]+[b'parent '+mapping[p].encode() for p in parents]+[x for x in h[1:] if not x.startswith(b'parent ')]
    mapping[old]=old if nh==h else write(b'commit',b'\n'.join(x for x in nh if not x.startswith(R.SIGNATURE_HEADERS))+b'\n\n'+m)
assert len(set(mapping.values()))==len(mapping),'two commits became one'
say(len(kept),'commits,',len(pairs),'trees of commits,',written,'objects written,',len(seen),'old binaries gone')
# every pair of trees: what differs is one of the old binaries, gone, or a folder that held nothing else
okp=set()
def new_read(o):
    p=st/'objects'/o[:2]/o[2:]
    return zlib.decompress(p.read_bytes()).split(b'\0',1)[1] if p.exists() else read(o,b'tree')
def only_gone(oid):
    return all(only_gone(c) if e.split(b' ',1)[0]==b'40000' else c in go for e,c in entries(read(oid,b'tree')))
def same(a,b):
    if a==b or (a,b) in okp: return
    A=dict(entries(read(a,b'tree'))); B=dict(entries(new_read(b))); assert set(B)<=set(A),(a,b)
    for e,c in A.items():
        if e not in B: assert (only_gone(c) if e.split(b' ',1)[0]==b'40000' else c in go),(e,c)
        elif B[e]!=c: assert e.split(b' ',1)[0]==b'40000',e; same(c,B[e])
    okp.add((a,b))
for a,b in pairs.items(): same(a,b)
say('every pair of trees compared')
pub={r:{'old':o,'new':R.remap_tag(st,o,mapping,dropped)} for r,o in refs.items()}
for r,v in pub.items():
    if v['new']: R.git(st,'update-ref',r,v['new'])
N=pub['refs/heads/main']['new']; T=R.git(src,'rev-parse',main+'^{tree}').strip(); assert R.git(st,'rev-parse',N+'^{tree}').strip()==T,'the tree of main'
full=out/'candidate.git'; R.git(out,'clone','-q','--no-local','--mirror',str(st),str(full)); say('cloned')
R.git(full,'fsck','--full'); R.full_mirror(full); assert R.refs(full)=={r:v['new'] for r,v in pub.items() if v['new']}
reach=set(R.git(full,'rev-list','--objects','--all','--no-object-names').decode().split()); assert set(mapping.values())<=reach and not go&reach and prot-{None}<=reach|{o for o in prot if o not in reach and R.git(src,'cat-file','-t',o).strip()!=b'blob'}
assert R.refs(src)==want; size=sum(p.stat().st_size for p in full.glob('objects/pack/*.pack'))
json.dump({'S':main,'N':N,'main_tree':T.decode(),'mode':'date-binary' if cut else 'binary-only','cutoff':cutoff,'refs':pub,'commits':mapping,'dropped_frontiers':dropped,'gone':sorted(seen),'pack_bytes':size,
 'checks':{'commits':len(mapping),'tree_pairs':len(pairs),'fsck':0}},open(out/'report.json','w'),indent=1,sort_keys=True)
shutil.rmtree(st); say('S',main[:9],'N',N,'pack',size,'bytes,',size//1048576,'MiB')
