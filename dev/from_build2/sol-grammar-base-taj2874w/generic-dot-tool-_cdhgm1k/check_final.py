import hashlib
import json
import subprocess
from pathlib import Path

from tools.lmx_dev.runner import machine_lock

repo = Path.cwd()
stage = repo / 'build2/sol-grammar-base-taj2874w/generic-dot-tool-_cdhgm1k'
tree = stage / 'tree'
graph = tree / 'graph-generic-dot-p004/graph_trans-prod.exe'
tool = tree / 'tool-generic-dot-02/lmxtool-tool.exe'
frontend = tree / 'feh-generic-dot-p004/l2trans.exe'
config = json.loads((repo / 'build2/lmx_dev/config.json').read_text(encoding='utf-8'))
manifest = repo / 'tests/parser/current/expectations.json'
parsed = json.loads(manifest.read_text(encoding='utf-8'))
focused = stage / 'graph-generic-dot-p004-final-tests.json'
focused.write_text(json.dumps([row for row in parsed if 'operand_depth_' in row['path']]), encoding='utf-8')
case = stage / 'generic-dot-legacy-projection.lm2'
case.write_text('int: result 1 .(3)+ 2\n', encoding='utf-8', newline='\n')
control = stage / 'generic-dot-fe-control.lm2'
control.write_text('int: result 1 + 2\n', encoding='utf-8', newline='\n')

def run(label, exe, *args, timeout):
    result = subprocess.run([exe, '0', 'entry', '0', '--', *args], cwd=stage, capture_output=True, timeout=timeout)
    data = result.stdout + result.stderr
    (stage / (label + '.log')).write_bytes(data)
    print(label, result.returncode, *data.decode('utf-8','replace').splitlines()[-6:], sep='\n', flush=True)
    return result

with machine_lock(Path(config['lock']), list(map(Path, config['busy_markers']))):
    assert frontend.is_file()
    print('Frontend SHA-256', hashlib.sha256(frontend.read_bytes()).hexdigest(), flush=True)
    for source in [repo / 'selfbuild', tree]:
        run('generic-dot-verify-' + source.name, tool, 'verify', repo / 'selfbuild/inputs.sha256', source, timeout=40).check_returncode()
    result = run('generic-dot-final-parser', tool, 'parser-suite', repo, graph, focused, stage / 'graph-generic-dot-p004-final-tests', timeout=30)
    result.check_returncode()
    parts = [tree / 'src/l2src/convert.lm2', tree / 'src/l2src/primitive.lm2']
    result = run('generic-dot-fe-control', frontend, '--check-only', control, *parts, timeout=150)
    result.check_returncode()
    result = run('generic-dot-fe-boundary', frontend, '--check-only', case, *parts, timeout=150)
    assert result.returncode != 0 and b'operand depth requires its expression projection' in (result.stdout + result.stderr)