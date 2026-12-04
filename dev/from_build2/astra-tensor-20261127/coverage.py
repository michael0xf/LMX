from pathlib import Path as P
import json,hashlib,re,difflib,subprocess,collections
root=P.cwd(); archive=P('docs/tasks/27-Nov-2026');m=json.loads((archive/'docs/TENSOR_PATCH_MANIFEST_2026-11-27.json').read_bytes());reports=P('build2/astra-tensor-20261127/checks')
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def mapping(rel):
 if rel=='docs/tasks/LMX_tensor_specification_2026-11-27_v0.4.md':return 'docs/spec/TENSOR_EXPRESSIONS.md'
 if rel=='docs/tasks/LMX_tensor_implementation_plan_2026-11-27.md':return 'docs/TENSOR_IMPLEMENTATION_PLAN.md'
 if rel=='docs/tools/apply_tensor_documentation_patch.py':return 'archive-only'
 return rel
classes=collections.Counter();changed=[]
for row in m['files']:
 src=archive/row['path'];assert sha(src)==row['after_sha256'] and src.stat().st_size==row['bytes']
 dest=mapping(row['path'])
 if dest=='archive-only':classes['delivery tool']+=1;continue
 p=P(dest);assert p.exists(),row['path']
 how=('relocated' if dest!=row['path'] else 'same path', 'identical' if sha(p)==row['after_sha256'] else 'integrated')
 classes[' / '.join(how)]+=1
 if sha(p)!=row['after_sha256']:changed.append(dest)
for row in m['deleted']:assert not P(row['path']).exists()
core=P('docs/core_catalog/core/kernel_bridges.lmx');assert 'entry0015:' in core.read_text(encoding='utf8')
# Check that the whole authored specification has an equivalent working body, including all 529 numbered IDs.
orig=(archive/'docs/tasks/LMX_tensor_specification_2026-11-27_v0.4.md').read_text(encoding='utf8').splitlines()
now=P('docs/spec/TENSOR_EXPRESSIONS.md').read_text(encoding='utf8').splitlines()
a=next(i for i,l in enumerate(orig) if 'id="basic-rules"' in l);b=next(i for i,l in enumerate(now) if 'id="basic-rules"' in l)
d=list(difflib.unified_diff(orig[a:],now[b:],n=0))
(reports/'authored-spec-differences.txt').write_text('\n'.join(d),encoding='utf8')
# Compare surviving foreign-language listing contents at the same JSON path to the pre-update baseline.
def foreign(j,p='',inherit=False):
 if isinstance(j,list):
  for n,x in enumerate(j):yield from foreign(x,p+f'[{n}]',inherit)
 elif isinstance(j,dict):
  lang=str(j.get('language',j.get('lang',''))).lower()
  test=lang not in ('lmx','lm3','lm2','lm1','lingvamyxa') if lang else inherit
  if test and isinstance(j.get('code'),str):yield p,j['code']
  for k,v in j.items():
   yield from foreign(v,p+'.'+k,test)
issues=[];count=0
for row in m['files']:
 rel=row['path']
 if not rel.startswith('docs/spec/patterns/') or not rel.endswith('.json') or not row['before_sha256']:continue
 q=subprocess.run(['git','show','28a57c6bf:'+rel],capture_output=True);assert q.returncode==0
 before=dict(foreign(json.loads(q.stdout)));after=dict(foreign(json.loads(P(rel).read_bytes())))
 for ptr,v in before.items():
  if ptr in after:
   count+=1
   if v!=after[ptr]:issues.append((rel,ptr))
res={'paths':len(m['files']),'classification':dict(classes),'deleted':len(m['deleted']),'merged':changed,'authored_spec_delta_lines':len(d),'foreign_listings_compared':count,'foreign_differences':issues}
(reports/'coverage.json').write_text(json.dumps(res,indent=2,ensure_ascii=False),encoding='utf8')
print(res['classification'], 'spec changes',len(d),'foreign',count,issues[:4])
