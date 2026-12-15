import json
import os
import re
import subprocess
from pathlib import Path

from tools.lmx_dev.runner import machine_lock

root = Path.cwd()
scratch = root / 'build2/sol-grammar-base-taj2874w'
stage = scratch / 'dynamic-head-stage02'
accepted = root / 'build2/codex_fix250generationchain01/sol-k4-build-17'
old_graph = accepted / 'sol-k4-graph02/graph_trans-prod.exe'
new_graph = stage / 'graph-dynamic-head-03/graph_trans-prod.exe'
tool = accepted / 'sol-k4-tool01/lmxtool-tool.exe'
config = json.loads((root / 'build2/lmx_dev/config.json').read_text(encoding='utf-8'))

changed = {
    'array': ('[](N)int: p', '[](N)int'),
    'pointer': ('@(N)int: p', '@(N)int'),
    'nested': (r'[](R)@(P)Lib\T: p', r'[](R)@(P)Lib\T'),
    'nested-value': ('[](rank(2 + j[0]))int: p', '[](rank(2 + j[0]))int'),
    'exact': ('[](N)`Exact Name`: p', '[](N)`Exact Name`'),
    'spaced-empty': ('[ ](N)int: p', '[ ](N)int'),
}
stable = {
    'compact': '@(name)\n[](name)',
    'indexed-call': 'T[5]: args',
    'indexed-write': 'T[5] := value',
    'occurrence': r'S\[5]name',
    'ordinary-value': 'a@(N)b',
    'old-head': 'Lib\\T@: p',
    'old-head-spaced': '@: p @x',
}
out = scratch / 'dynamic-check-03'
out.mkdir()

def probe(graph, file, log_id):
    answer = subprocess.run([graph, '0', 'entry', '0', '--', 'p0', file, 'flags'], cwd=out, capture_output=True, timeout=15)
    (out / (file.stem + '.' + log_id + '.out')).write_bytes(answer.stdout)
    (out / (file.stem + '.' + log_id + '.err')).write_bytes(answer.stderr)
    return answer.returncode, answer.stdout.decode('utf-8', 'replace'), answer.stderr.decode('utf-8', 'replace')

failures = []
with machine_lock(Path(config['lock']), list(map(Path, config['busy_markers']))):
    for name, snippet in stable.items():
        file = out / (name + '.lmx')
        file.write_text(snippet + '\n', encoding='utf-8', newline='\n')
        old = probe(old_graph, file, 'old')
        new = probe(new_graph, file, 'new')
        print(name, 'same' if old == new else 'changed', old[0], new[0])
        if old != new:
            failures.append(name)
    for name, (snippet, head) in changed.items():
        file = out / (name + '.lmx')
        file.write_text(snippet + '\n', encoding='utf-8', newline='\n')
        old = probe(old_graph, file, 'old')
        new = probe(new_graph, file, 'new')
        print(name, old[0], new[0], new[1].splitlines()[:4], new[2].splitlines()[:1])
        if new[0] or len(re.findall(r'(?m)^  frame ', new[1])) != 1 or head.replace('\\', '\\\\') not in new[1]:
            failures.append(name)
    blank_manifest = scratch / 'blank-cases-final.json'
    answer = subprocess.run([tool, '0', 'entry', '0', '--', 'parser-suite', root, new_graph, blank_manifest, out / 'blank-suite'], cwd=out, capture_output=True, timeout=180)
    (out / 'blank-suite.log').write_bytes(answer.stdout + answer.stderr)
    print('\n'.join(answer.stdout.decode('utf-8', 'replace').splitlines()[-2:]))
    if answer.returncode:
        failures.append('blank-suite')
print('FAILED', failures, flush=True)
raise SystemExit(bool(failures))