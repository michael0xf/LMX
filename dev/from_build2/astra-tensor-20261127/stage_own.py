from pathlib import Path as P
import subprocess,json
archive=P('docs/tasks/27-Nov-2026/docs/TENSOR_PATCH_MANIFEST_2026-11-27.json')
j=json.loads(archive.read_bytes())
paths={v['path'] for v in j['files']+j['deleted'] if not v['path'].startswith('docs/tasks/') and v['path']!='docs/tools/apply_tensor_documentation_patch.py'}
paths.update('.gitattributes LMX_blog/2026-11-27-expression-notation.md README.md READ.ME to_fable2_fast_build.md docs/TENSOR_IMPLEMENTATION_PLAN.md docs/LMX_INTERPRETER_JIT.md next_core_tasks_v3.md next_core_tasks_v3_checklist.md steps/current.md steps/docs-edits-log.md provenance/grammar.json provenance/semantics-book.md tools/lmx_dev/catalogue.json tools/lmx_dev/USAGE.md docs/core_catalog/core/profile_roles.lmx docs/core_catalog/core/system_receivers.lmx docs/spec/patterns/examples/julia_comparison/examples.json docs/spec/patterns/examples/variants.json docs/spec/ARCHIVE_MANIFEST.json docs/spec/patterns/MANIFEST.sha256 docs/spec/patterns/examples/SBCL_comparison/MANIFEST.sha256 docs/spec/patterns/LMX_Fn_Receivers/MANIFEST.json'.split())
r=subprocess.check_output(['git','-c','core.quotepath=false','status','--porcelain=v1','--no-renames','-z','--untracked-files=all']).decode('utf8').split('\0')
ours=sorted(x[3:] for x in r if x and (x[3:] in paths or x[3:].startswith('tests/doc_examples/')))
others=[x for x in r if x and x[3:] not in ours]
print('ours',len(ours),'other',others)
extra=[x for x in others if x[0] not in ' ?'];assert not extra,('unexpected staged changes',extra)
pending=[x[3:] for x in r if x and x[3:] in ours and x[1]!=' ']
if not pending:print('Index matches active files');raise SystemExit(0)
proc=subprocess.run(['git','add','--pathspec-from-file=-','--pathspec-file-nul'],input=('\0'.join(pending)+'\0').encode(),capture_output=True)
print('git add',proc.returncode,proc.stderr.decode('utf8',errors='replace')[:420]);proc.check_returncode()
