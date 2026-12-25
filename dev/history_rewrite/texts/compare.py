import subprocess,json,sys
H='/private/tmp/claude-501/s/481412391856/scratchpad/hist/'; r=json.load(open(H+'full/report.json')); m=r['commits']; gone=set(r['gone'])
g=lambda repo,*a: subprocess.run(['git','-C',H+repo,*a],check=True,stdout=subprocess.PIPE,text=True).stdout
print('all commits of the map are there:',set(m.values())==set(g('back.git','rev-list','--branches').split()))
def leaves(repo,c): return {l.split('\t',1)[1]:l.split('\t',1)[0] for l in g(repo,'ls-tree','-r',c).splitlines()}
for d in ('2026-09-30','2026-10-15','2026-11-15','2026-12-05','2026-12-10','2026-12-20'):
    c=g('copy2.git','rev-list','-1','--before='+d+' 12:00','--branches').strip()
    if not c: print(d,'no commit'); continue
    a,b=leaves('copy2.git',c),leaves('back.git',m[c]); lost={p for p in a if p not in b}
    ok=all(b[p]==a[p] for p in b) and set(b)<=set(a) and all(a[p].split()[2] in gone for p in lost)
    same=g('copy2.git','show','-s','--format=%an|%ae|%at|%ct|%B',c)==g('back.git','show','-s','--format=%an|%ae|%at|%ct|%B',m[c])
    print(d,c[:9],'->',m[c][:9],len(a),'files, old binaries gone',len(lost),'the rest equal:',ok,'author, times and message equal:',same)
