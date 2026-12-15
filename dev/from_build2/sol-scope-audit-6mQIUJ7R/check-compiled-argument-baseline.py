from pathlib import Path
import re
import subprocess
import sys

repo = Path.cwd()
label = sys.argv[1]
stage = repo / 'build2/opus-lw' / f'stage-{label}'
graph = stage / f'opus-{label}-graph02/graph_trans-prod.exe'
fixtures = repo / 'dev/pointer_forms/codex/p2911'
receipt = repo / 'build2/sol-scope-audit-6mQIUJ7R/compiled-argument-baseline-v2'
receipt.mkdir(exist_ok=False)
for name, entries in [('fn', ('Named', 'Nested', 'Default')),
                      ('structural', ('Named', 'Explicit', 'Default', 'Translate'))]:
    for entry in entries:
        src = fixtures / f'compiled-{name}-argument-contract.lm3'
        result = subprocess.run([graph, '0', 'entry', '0', '--', 'run', src, '1', entry],
                                capture_output=True, encoding='utf-8', errors='replace', timeout=35)
        output = result.stdout + result.stderr
        (receipt / f'{name}-{entry}.log').write_text(output, encoding='utf-8')
        snapshot = re.search(r'GRAPH-AFTER-BEGIN\n(.*?)\nGRAPH-AFTER-END', output, re.S)
        facts = re.findall(r'^\s*(?:size_t|int): (?:before|after|entries|edited) \d+$', snapshot[1], re.M) if snapshot else []
        diagnosis = re.findall(r'^graph: (?!dump).*', output, re.M)
        print(name, entry, result.returncode, ' | '.join(t.strip() for t in facts), diagnosis, flush=True)

