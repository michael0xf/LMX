from pathlib import Path as P
import subprocess,hashlib,json,collections
root=P.cwd();d=P('build2/astra-tensor-20261127/checks');errors=[]
index={}
for line in subprocess.check_output(['git','ls-files','--stage','-z','--','docs/spec']).split(b'\0'):
 if not line:continue
 meta,p=line.split(b'\t',1);index[p.decode()]=meta.split()[1].decode()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def verify(file,rows):
 base=file.parent
 for row in rows:
  p=base/row['path']
  if not p.is_file() or sha(p)!=row['sha256'] or ('bytes' in row and p.stat().st_size!=row['bytes']):errors.append(('working checksum',str(p)))
 return len(rows)
spec=P('docs/spec');mf=spec/'ARCHIVE_MANIFEST.json';m=json.loads(mf.read_bytes());n=verify(mf,m['files'])
expect={f'docs/spec/{r["path"]}':r['sha256'] for r in m['files']};expect[mf.as_posix()]=sha(mf)
excluded_names=set(m['excluded_metadata']);skipped=[p for p in index if P(p).name in excluded_names or ('*.pyc' in excluded_names and p.endswith('.pyc')) or any(part in excluded_names for part in P(p).parts)]
for p in skipped:index.pop(p)
print('explicitly excluded',skipped)
missing=set(expect)-set(index);extra=set(index)-set(expect)
for name in missing:errors.append(('missing index',name))
for name in extra:errors.append(('unlisted',name))
proc=subprocess.Popen(['git','cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
for path in sorted(set(expect)&set(index)):
  proc.stdin.write((index[path]+'\n').encode());proc.stdin.flush();hdr=proc.stdout.readline().split();data=proc.stdout.read(int(hdr[-1]));assert proc.stdout.read(1)==b'\n'
  if hashlib.sha256(data).hexdigest()!=expect[path]:errors.append(('index checksum',path))
proc.stdin.close();assert proc.wait()==0
other={}
for p in [spec/'patterns/MANIFEST.sha256',spec/'patterns/examples/SBCL_comparison/MANIFEST.sha256']:
 rows=[]
 for l in p.read_text(encoding='utf8').splitlines():
  h,name=l.split('  ',1);rows.append(dict(sha256=h,path=name))
 other[p.as_posix()]=verify(p,rows)
p=spec/'patterns/LMX_Fn_Receivers/MANIFEST.json';other[p.as_posix()]=verify(p,json.loads(p.read_bytes())['files'])
print('working+git index',len(index),'other',other,'errors',len(errors),errors[:9]);(d/'manifests.json').write_text(json.dumps(dict(indexed=len(index),submanifests=other,errors=errors),indent=2),encoding='utf8')
raise SystemExit(bool(errors))
