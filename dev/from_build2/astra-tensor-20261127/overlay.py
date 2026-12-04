from pathlib import Path
import hashlib, json, shutil, os
root=Path.cwd(); archive=Path('docs/tasks/27-Nov-2026'); records=json.loads((archive/'docs/TENSOR_PATCH_MANIFEST_2026-11-27.json').read_bytes())
chosen=[];hist=[]
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else None
for rec in records['files']:
 rel=rec['path'];src=archive/rel; dst=Path(rel)
 assert sha(src)==rec['after_sha256'],rel
 if rel=='docs/tasks/LMX_tensor_specification_2026-11-27_v0.4.md' or rel=='docs/tools/apply_tensor_documentation_patch.py':
  hist.append(rel);continue
 if rel=='docs/tasks/LMX_tensor_implementation_plan_2026-11-27.md': dst=Path('docs/TENSOR_IMPLEMENTATION_PLAN.md')
 assert sha(dst)==rec['before_sha256'],(dst,sha(dst),rec['before_sha256'])
 chosen.append((src,dst))
for rec in records['deleted']:assert sha(Path(rec['path']))==rec['before_sha256']
for src,dst in chosen:dst.parent.mkdir(exist_ok=True,parents=True);shutil.copyfile(src,dst)
for rec in records['deleted']:Path(rec['path']).unlink()
print('applied',len(chosen),'removed',len(records['deleted']),'archival sources',hist)
