from pathlib import Path as P
import subprocess,sys,os,json,re,shutil,concurrent.futures
root=P.cwd();scratch=(root/'build2/astra-tensor-20261127');tests=scratch/'checks';tests.mkdir(exist_ok=True);models=tests/'model-tree';models.mkdir(exist_ok=True)
for f in ['docs/spec/validation','docs/spec/tools','docs/spec/reference/operation_forms','docs/tools']:
 shutil.copytree(f,models/f,dirs_exist_ok=True,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
# Fresh host models write their receipts inside the private copied tree.
sets=json.loads(P('docs/spec/validation/tensor_models_20261127.json').read_bytes())['test_suites']
common=[sys.executable,'-B','-X','utf8']
commands=[(row['name'],common+[str(models/row['command'].split()[-1])],{}) for row in sets]
for name in ['array_expression','array_storage','assignment','expression_slices','operator_depth']:
 paths=list(P('docs/spec/tools').glob('register_'+name+'*_examples.py'))
 assert len(paths)==1,(name,paths)
 commands.append(('registry-'+name,common+[str(paths[0]),'--check'],{}))
commands+=[
 ('repo-docs',common+['tools/check_docs.py'],{}),
 ('spec-links-and-code',common+['docs/spec/tools/verify_documentation.py','--report',str(tests/'source-report.json')],{}),
 ('metadata',common+['docs/tools/sync_lmx_documentation_metadata.py','--core','--listings','--markdown-mirrors','--baseline-docs',str(scratch/'example-audit/base'),'--check','--report',str(tests/'meta.json')],{}),
 ('source-packet',common+['docs/spec/patterns/tools/validate_current_packet.py','--baseline',str(scratch/'example-audit/base/spec'),'--output',str(tests/'packet.json')],{}),
 ('publication',['C:/Python311/python.exe','-B','-X','utf8','docs/spec/patterns/tools/verify_publication.py','--output',str(tests/'publication.json')],{'PYTHONPATH':str(root/'build2/astra-doc-review-20261126/final/pdf-deps')}),
 ('service',[str(root/'build2/lmx_dev/venv/Scripts/python.exe'),'-B','-X','utf8','-m','unittest','discover','-s','tools/lmx_dev/tests','-p','test_*.py'],{})
]
def run(t):
 name,argv,env=t
 with (tests/(name+'.log')).open('wb') as out:rv=subprocess.run(argv,stdout=out,stderr=subprocess.STDOUT,env={**os.environ,**env})
 text=(tests/(name+'.log')).read_text(encoding='utf8',errors='replace')
 return {'name':name,'exit':rv.returncode,'counts':re.findall(r'Ran \d+ tests?[^\n]*',text),'tail':text[-280:] if rv.returncode else ''}
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex: results=list(ex.map(run,commands))
(tests/'summary.json').write_bytes((json.dumps(results,ensure_ascii=False,indent=2)+'\n').encode())
for r in results:print(r['name'],r['exit'],r['counts'],r['tail'][:135])
