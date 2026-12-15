from pathlib import Path as P
import subprocess,sys,re,json,urllib.parse,unicodedata
if P(sys.executable).resolve()!=(P('build2/lmx_dev/venv/Scripts/python.exe').resolve()):
 q=subprocess.run(['build2/lmx_dev/venv/Scripts/python.exe','-B','-X','utf8',__file__]);sys.exit(q.returncode)
from markdown_it import MarkdownIt
parser=MarkdownIt('commonmark').enable('table')
repo=P.cwd().resolve(); scratch=repo/'build2/astra-tensor-20261127/checks';head='28a57c6bf'
files=subprocess.check_output(['git','diff','--cached','--diff-filter=ACMR','--name-only','-z']).decode().strip('\0').split('\0')
files=[name for name in files if (name.endswith('.md') or name=='READ.ME') and name!='provenance/semantics-book.md' and not name.startswith('docs/tasks/')]
def textof(path,previous=False):
 if not previous:return path.read_text(encoding='utf-8-sig')
 q=subprocess.run(['git','show',head+':'+path.relative_to(repo).as_posix()],capture_output=True)
 return q.stdout.decode('utf-8-sig',errors='replace') if q.returncode==0 else ''
def anchors(p):
 if p not in cache:
  s=textof(p);A=set(re.findall(r'<a\s+(?:id|name)=["\x27]([^"\x27]+)',s,re.I));ts=parser.parse(s)
  for i,v in enumerate(ts):
   if v.type=='heading_open':
    label=''.join(k.content for k in ts[i+1].children if k.type in ('text','code_inline','image'))
    a=''.join(c for c in label.lower() if c in '-_ ' or c.isalnum()).strip().replace(' ','-')
    n=1;b=a
    while b in A:
     b=f'{a}-{n}';n+=1
    A.add(a);A.add(b)
  cache[p]=A
 return cache[p]
def hrefs(s):
 for t in parser.parse(s):
  if t.children:
   for v in t.children:
    if v.type in ('image','link_open'):
     name=v.attrGet('href') or v.attrGet('src');yield name,(t.map or [0])[0]+1
cache={};count=0;issues=[];archive=[]
for rel in files:
 p=repo/rel;s=textof(p);prior=None
 for h,line in hrefs(s):
  if re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:',h) or h.startswith('//'):continue
  u=urllib.parse.urlsplit(h);name=urllib.parse.unquote(u.path);anchor=urllib.parse.unquote(u.fragment);dest=p if not name else (p.parent/name).resolve();count+=1
  if dest.is_relative_to(repo/'docs/tasks'):archive.append([rel,line,h])
  if not dest.exists() or (anchor and dest.is_file() and (dest.suffix.lower()=='.md' or dest.name=='READ.ME') and anchor not in anchors(dest)):
   if prior is None:prior={h for h,_ in hrefs(textof(p,True))}
   issues.append([rel,line,h,h in prior])
report={'documents':len(files),'links':count,'issues':issues,'tasks_links':archive};(scratch/'working-links.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf8')
print('docs',len(files),'links',count,'issues',len(issues),'new links',sum(not v[-1] for v in issues),'tasks',len(archive))
for row in [v for v in issues if not v[-1]][:18]:print(str(row)[:220])
for row in archive[:4]:print('tasks',str(row)[:225])
