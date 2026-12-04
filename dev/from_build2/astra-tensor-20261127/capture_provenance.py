from pathlib import Path as P
import json,re,subprocess,sys
sys.path.insert(0,'tools')
import build_docs,build_semantics
old=lambda path:subprocess.check_output(['git','show','28a57c6bf:'+str(path).replace('\\','/')]).decode('utf8').replace('\r\n','\n')
scratch=P('build2/astra-tensor-20261127'); b=P('provenance/semantics-book.md'); original=b.read_text(encoding='utf8')
parts=re.split(r'^@@ (.+)$',original,flags=re.M); chapters=[]
for n in range(1,len(parts),2):
 id,ru,en,_=[x.strip() for x in parts[n].split('|')];chapters.append((id,ru,en,n))
data=json.loads(P('provenance/grammar.json').read_bytes()); sources={k:(P('provenance/semantics-sources')/(k+'.txt')).read_text(encoding='utf-8-sig').splitlines() for k in ('l1','older')}
def transform(s,raw,id):
 if id=='admission-recipes':s=re.sub(r'^<a id="admission-case-\d+"></a>\n(?=### )','',s,flags=re.M)
 for match in re.finditer(r'\{\{(l1|older):(\d+)-(\d+)\}\}',raw):
  key,a,b=match.groups();expanded='```text\n'+'\n'.join(sources[key][int(a)-1:int(b)])+'\n```'
  assert s.count(expanded)==1,(id,match.group(),s.count(expanded));s=s.replace(expanded,match.group(),1)
 return s
def bodies(text,lang):
 heads=[]
 for i,(id,ru,en,n) in enumerate(chapters,1):
  title={'ru':ru,'en':en}[lang];alias=build_semantics.ALIASES.get(id)
  marker=(f'<a id="{alias}"></a>\n' if alias else '')+f'<a id="{id}"></a>\n## {i}. {title}\n\n'
  pos=text.index(marker); heads.append((pos,pos+len(marker)))
 return [text[end:(heads[i+1][0] if i+1<len(heads) else len(text))].strip() for i,(_,end) in enumerate(heads)]
for lang in ('ru','en'):
 p=P('docs/spec')/f'LMX_grammar.{lang}.md'; prev=old(p); curr=p.read_text(encoding='utf8')
 assert build_docs.render(json.loads(P("provenance/grammar.json").read_bytes()),lang)==prev
 heads=list(re.finditer(r'^<a id="([^"]+)"></a>\n\n## (\d+)\. ([^\n]+)\n\n',curr,re.M))
 assert len(heads)==len(data['sections'])
 for i,h in enumerate(heads):
  sec=data['sections'][i];assert h[1]==sec['id']
  body=curr[h.end():heads[i+1].start() if i+1<len(heads) else len(curr)];sep='\n\n' if i+1<len(heads) else '\n';assert body.endswith(sep);body=body[:-len(sep)]
  prevtext=sec[lang]['text']
  marker=f'## {sec["number"]}. {sec[lang]["title"]}\n\n'+prevtext
  start=prev.index(marker)+len(marker); nextpos=prev.index(f'<a id="{data["sections"][i+1]["id"]}"></a>\n\n## ',start) if i+1<len(heads) else len(prev)
  suffix=prev[start:nextpos].rstrip('\n')
  if sec['id']=='ebnf':
   lead=suffix[:suffix.index('````text')+len('````text\n')]; j=body.index(lead); newex=body[j+len(lead):-len('\n````')];assert body.endswith('\n````')
   if lang=='en':assert newex==sec['examples'][0]['text']
   sec['examples'][0]['text']=newex;body=body[:j];suffix=''
  if suffix:assert body.endswith(suffix),('example suffix',lang,sec['id']);body=body[:-len(suffix)]
  sec[lang].update(title=h[3],text=body)
 assert build_docs.render(data,lang)==curr,(lang,'grammar exact')
 p=P('docs/spec')/f'LMX_semantics.{lang}.md';a=bodies(old(p),lang);c=bodies(p.read_text(encoding='utf8'),lang)
 for i,(id,ru,en,n) in enumerate(chapters):
  ru0,en0=parts[n+1][6:].split('\n[EN]\n',1);raw=(ru0 if lang=='ru' else en0).strip()
  assert transform(a[i],raw,id)==raw,(id,lang,'old')
  updated=transform(c[i],raw,id)
  if updated!=raw:
   if lang=='ru':ru0=ru0.replace(raw,updated,1)
   else:en0=en0.replace(raw,updated,1)
   parts[n+1]='\n[RU]\n'+ru0+'\n[EN]\n'+en0
out=parts[0]+''.join('@@ '+parts[n]+parts[n+1] for n in range(1,len(parts),2))
b.write_bytes(out.encode())
P('provenance/grammar.json').write_bytes((json.dumps(data,ensure_ascii=False,indent=2)+'\n').encode())
print('Restored canonical sources for all four documents; grammar exact.')
build_semantics.build(check=True);print('semantics also exact')
