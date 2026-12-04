from pathlib import Path as P
import subprocess,tarfile,shutil,sys,importlib.util,json
root=P.cwd();dest=P('build2/astra-tensor-20261127/example-audit').resolve();base=dest/'base';cur=dest/'current';base.mkdir(parents=True,exist_ok=True);cur.mkdir(parents=True,exist_ok=True)
proc=subprocess.Popen(['git','archive','--format=tar','28a57c6bf','docs/spec','tests/doc_examples'],stdout=subprocess.PIPE)
with tarfile.open(fileobj=proc.stdout,mode='r|') as ar:
 for m in ar:
  if not m.isfile():continue
  rel=m.name.removeprefix('docs/').removeprefix('tests/');p=base/rel
  assert p.resolve().is_relative_to(base);p.parent.mkdir(parents=True,exist_ok=True)
  with p.open('wb') as w:shutil.copyfileobj(ar.extractfile(m),w)
proc.stdout.close();assert proc.wait()==0
spec=importlib.util.spec_from_file_location('merge_doc_examples','tests/doc_examples/tools/author/merge_doc_examples.py');mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
shutil.copytree(base/'doc_examples',cur/'doc_examples',dirs_exist_ok=True)
for p in mod.input_paths(root/'docs'):
 out=cur/p.relative_to(root/'docs');out.parent.mkdir(exist_ok=True,parents=True);shutil.copyfile(p,out)
def cmd(name,args):
 log=dest/(name+'.log')
 with log.open('w',encoding='utf8') as out:r=subprocess.run([sys.executable,'-B','-X','utf8',*map(str,args)],stdout=out,stderr=subprocess.STDOUT)
 print(name,r.returncode,flush=True)
 if r.returncode:print(log.read_text(encoding='utf8')[-3800:]);raise RuntimeError(name)
cmd('merge',['tests/doc_examples/tools/author/merge_doc_examples.py',cur,'--baseline',base,'--revision','2026-11-27'])
cmd('verify',['tests/doc_examples/tools/author/merge_doc_examples.py',cur,'--baseline',base,'--check'])
cmd('audit',['tests/doc_examples/tools/author/audit_merged_catalogue.py',cur,'--output',dest/'audit.json'])
orig=base/'doc_examples';new=cur/'doc_examples';target=root/'tests/doc_examples'
for p in orig.rglob('*'):
 if p.is_file() and not (new/p.relative_to(orig)).is_file():
  q=target/p.relative_to(orig);assert q.read_bytes()==p.read_bytes();assert q.resolve().is_relative_to(target);q.unlink()
for p in new.rglob('*'):
 if p.is_file():
  q=target/p.relative_to(new)
  if not q.is_file() or p.read_bytes()!=q.read_bytes():
   prior=orig/p.relative_to(new);assert (not prior.exists() and not q.exists()) or q.read_bytes()==prior.read_bytes()
   q.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,q)
print((dest/'merge.log').read_text(encoding='utf8')[:1500])
