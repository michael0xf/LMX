# resum.py [--write]: after the links and names are changed in the working tree, the sums (sha256) of the changed files that other files hold get their new values: bindings/index.json.gz, reading/generation.json and the
# rest. The holders change too, so it goes on till nothing moves. Against HEAD. Says where a size in bytes stands beside a sum that changed and is no longer right
import subprocess,hashlib,gzip,re,sys,os
sha=lambda b: hashlib.sha256(b).hexdigest().encode(); w='--write' in sys.argv
run=lambda *a: subprocess.run(['git',*a],check=True,stdout=subprocess.PIPE).stdout
changed=[p.decode() for p in run('diff','--name-only','-z','HEAD').split(b'\0') if p]; now={p:open(p,'rb').read() for p in changed if os.path.isfile(p)}
old={p:run('cat-file','blob','HEAD:'+p) for p in now}; pair={sha(old[p]):p for p in now}
hold=[f for f in run('ls-files','-z','docs','html','provenance','tests').decode().split('\0') if f.endswith(('.json','.jsonl','.tsv','.json.gz')) and not f.startswith('html/search-index') and os.path.isfile(f) and not os.path.islink(f)]
opened={}
def text(b,f): return gzip.decompress(b) if f.endswith('.gz') else b
def close(b,f,like): return like[:10]+gzip.compress(b,compresslevel=9,mtime=0)[10:] if f.endswith('.gz') else b
H=re.compile(rb'(?<![0-9a-f])[0-9a-f]{64}(?![0-9a-f])')
base={}
for f in hold:
    b=now.get(f) or open(f,'rb').read()
    try: t=text(b,f)
    except OSError: continue
    base[f]=(b,t,set(H.findall(t)))
for turn in range(12):
    moved=0
    for f,(b,t,s) in base.items():
        hit=s&set(pair)
        if not hit: continue
        n=H.sub(lambda x: sha(now[pair[x.group()]]) if x.group() in pair else x.group(),t); c=close(n,f,b)
        if now.get(f)!=c:
            if f not in old: old[f]=run('cat-file','blob','HEAD:'+f); pair[sha(old[f])]=f
            now[f]=c; moved+=1
    print('turn',turn,'holders moved',moved)
    if not moved: break
else: sys.exit('the sums do not come to rest')
same=lambda f,b,t: close(t,f,b)==b
bad=[f for f,(b,t,s) in base.items() if f in now and f.endswith('.gz') and not same(f,b,t)]; print('compressed holders that another zlib packed:',bad)
for f,(b,t,s) in base.items():
    for h in s&set(pair):
        p=pair[h]; 
        if len(old[p])!=len(now[p]) and re.search(rb'(?<![0-9])%d(?![0-9])'%len(old[p]),t[max(0,t.find(h)-160):t.find(h)+224]): print('SIZE beside the sum of',p,'in',f,len(old[p]),'->',len(now[p]))
new=[f for f in now if f not in changed]; print('holders changed:',new+[f for f in changed if f in base and now[f]!=base[f][0]])
if w:
    for f in now: open(f,'wb').write(now[f])
    print('written')
