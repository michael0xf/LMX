# trial.py COPY.git OUTFOLDER CANDIDATES.json MAIN REFS.json [CUT]: the rewriting of ../rewrite.py, its own checks and report, with the list that inventory_lean.py made. CUT is the committer's time of the first kept
# commit, `2026-12-15` (midnight of Montevideo, as the plan has it) or empty: then the whole text history stays (binary-only). Nothing is sent anywhere.
import sys,json,datetime
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
import rewrite as R
src,out,cand,main,refs=Path(sys.argv[1]).resolve(),Path(sys.argv[2]).resolve(),Path(sys.argv[3]),sys.argv[4],json.load(open(sys.argv[5]))
cut=sys.argv[6] if len(sys.argv)>6 else ''
rows=json.load(open(cand)); mode='binary-only'; kept=None
if cut:
    R.CUTOFF=int(datetime.datetime.fromisoformat(cut+'T03:00:00+00:00').timestamp()); mode='date-binary'
    kept=set(R.plan_graph(src,[main],R.CUTOFF)[0]); print(len(kept),'commits kept',flush=True)
approved={}; blocked=0
for oid,v in rows.items():
    if v['blocked_uses']: blocked+=1; continue      # a use that is no plain binary file: the whole blob stays, as the tool wants
    uses=[]
    for u in v['uses']:
        c=u['commits'] if kept is None else [x for x in u['commits'] if x in kept]
        if c: uses.append(dict(u,commits=c))
    if uses: approved[oid]={'paths':sorted({u['path'] for u in uses}),'evidence':v['evidence'],'bytes':v['bytes'],'uses':uses}
print(len(approved),'old binaries go,',blocked,'stay for their uses',flush=True)
R.run(src,out,mode,approved,main,refs)
r=json.load(open(out/'report.json')); print('S',r['S'],'N',r['N'],'commits',r['checks']['commits'],'pack',r['pack_bytes']//1048576,'MiB, git',r['git_bytes']//1048576,'MiB')
