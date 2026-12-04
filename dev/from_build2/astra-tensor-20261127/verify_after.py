from pathlib import Path as P
import subprocess,sys,os,json,re,concurrent.futures,hashlib
root=P.cwd();d=root/'build2/astra-tensor-20261127/checks';base=d.parent/'example-audit/base'
commands={
'repo-docs-final':['tools/check_docs.py'],
'source-final':['docs/spec/tools/verify_documentation.py','--report',d/'source-final.json'],
'packet-final':['docs/spec/patterns/tools/validate_current_packet.py','--baseline',base/'spec','--source-review','docs/spec/patterns/validation/tensor_source_revision_20261127.json','--output',d/'packet-final.json'],
'metadata-final':['docs/tools/sync_lmx_documentation_metadata.py','--core','--listings','--markdown-mirrors','--baseline-docs',base,'--check','--report',d/'meta-final.json'],
'core-catalog':['docs/core_catalog/tools/check_lmx_sources.py',*[sorted(P('docs/core_catalog/core').glob('*.lmx'))][0],'--report',d/'core-source-final.json'],
}
def one(item):
 key,argv=item
 with (d/(key+'.log')).open('wb') as out:proc=subprocess.run([sys.executable,'-B','-X','utf8',*map(str,argv)],stdout=out,stderr=subprocess.STDOUT)
 print(key,proc.returncode,(d/(key+'.log')).read_text(encoding='utf8',errors='replace')[-530:] if proc.returncode else '',flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:list(ex.map(one,commands.items()))
