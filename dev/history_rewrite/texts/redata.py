# redata.py REPORT.json REPO [--write]: the commits named in the two data files of the site get their new names: html/source-files.json and docs/core_catalog/bindings/help/implementations.json.gz. Run in the
# working tree of the new main; REPO holds the new history (a folder with git objects). Only 40-digit names that the map holds are changed, as text, so every other byte stays; the compressed file is packed as its writer
# packs it, which is proven first on the file as it is. Then every name is asked of git: the commit is there, and each file has the blob that the data say
import sys,json,gzip,re,hashlib,subprocess,collections
rep=json.load(open(sys.argv[1])); m=rep['commits']; repo=sys.argv[2]; w='--write' in sys.argv; new=set(m.values())
g=lambda *a: subprocess.run(['git','-C',repo,*a],check=True,stdout=subprocess.PIPE).stdout
SF='html/source-files.json'; IM='docs/core_catalog/bindings/help/implementations.json.gz'
def pack(b,like):
    # the stream by zlib of level 9; the ten bytes of the header are those of the file as it is (the byte of the system differs from one Python to another)
    yield 9,like[:10]+gzip.compress(b,compresslevel=9,mtime=0)[10:]
def turn(b):
    n=collections.Counter()
    def f(x):
        o=x.group().decode()
        if o in m: n[o]+=1; return m[o].encode()
        return x.group()
    return re.sub(rb'(?<![0-9a-f])[0-9a-f]{40}(?![0-9a-f])',f,b),n
trees={}
def tree(c):
    if c not in trees: trees[c]={e.split(b'\t',1)[1].decode():e.split()[2].decode() for e in g('ls-tree','-r','-z',c).split(b'\0') if e}
    return trees[c]
a=open(SF,'rb').read(); b,n=turn(a); assert len(a)==len(b); print(SF,sum(n.values()),'names of',len(n),'commits')
import os
bad=[]; stale=[]; d=json.loads(b)
for p,v in d['files'].items():
    # a file that main has changed or dropped since the list was made: the list is older than main, --refresh-source-files mends it; its commit is asked all the same
    c=open(p,'rb').read() if os.path.isfile(p) else b''
    if hashlib.sha256(c).hexdigest()!=v['sha256']:
        stale.append(p)
        if any(r not in new or p not in tree(r) for r in [v['revision'],*v.get('revisions',[])]): bad.append((p,'stale'))
        continue
    blob=hashlib.sha1(b'blob '+str(len(c)).encode()+b'\0'+c).hexdigest()
    for r in [v['revision'],*v.get('revisions',[])]:
        if r not in new or tree(r).get(p)!=blob: bad.append((p,r))
z=open(IM,'rb').read(); raw=gzip.decompress(z); lv=next((l for l,x in pack(raw,z) if x==z),None); t,n2=turn(raw); print(IM,sum(n2.values()),'names of',len(n2),'commits; packed by level',lv)
left=set()
for loc in json.loads(t)['entries'].values():
    for l in loc:
        for q in [l,*l.get('evidence',[])]:
            r=q.get('revision')
            if r and re.fullmatch('[0-9a-f]{40}',r) and r not in new: left.add((q.get('repository') or q.get('provenance'),r))
print('files of the list that main has since changed or dropped:',len(stale),stale[:2])
print('files whose blob is not the one said:',len(bad),bad[:3]); print('names in the compressed file that are no commit of the new history:',len(left),sorted(left,key=str)[:4])
if w:
    assert not bad and lv is not None; open(SF,'wb').write(b); open(IM,'wb').write(dict(pack(t,z))[lv]); print('written')
