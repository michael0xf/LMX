from pathlib import Path
import re, subprocess, sys
root=Path.cwd()
label='s5-compiled-arguments-v4-20261204-041835'
stage=root/'build2/opus-lw'/f'stage-{label}'
graph=stage/f'opus-{label}-graph02/graph_trans-prod.exe'
source=root/'dev/pointer_forms/codex/p2911/compiled-nested-call-contract.lm3'
job=root/'build2/sol-scope-audit-6mQIUJ7R/nested-contract-v4-baseline'
job.mkdir()
for name in ('Trial','Both','During','Grouped','Removed'):
    args=[str(graph), '0','entry','0','--','run',str(source),'1',name]
    result=subprocess.run(args, capture_output=True, encoding='utf-8', errors='replace')
    text=result.stdout+result.stderr
    (job/f'{name}.log').write_text(text,encoding='utf-8')
    m=re.search(r'(?s)GRAPH-AFTER-BEGIN(.*?)GRAPH-AFTER-END',text)
    print(name,[r.strip() for r in m[1].splitlines() if re.match(r'\s*(int|size_t):\s+(before|after|bodies|producers|edited) ',r)] if m else [], re.findall(r'graph: run answered (\d+)',text))
