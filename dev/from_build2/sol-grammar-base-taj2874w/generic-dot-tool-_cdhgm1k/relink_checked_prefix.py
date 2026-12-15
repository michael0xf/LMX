import hashlib
import json
import os
import shutil
import subprocess
from pathlib import Path
from threading import Event

from tools.lmx_dev.process import execute
from tools.lmx_dev.runner import machine_lock

repo = Path.cwd()
stage = repo / 'build2/sol-grammar-base-taj2874w/generic-dot-tool-_cdhgm1k'
tree = stage / 'tree'
tool = tree / 'tool-slice-p0/lmxtool-tool.exe'
accepted_fe = tree / 'graph-ternary-p005-feh-supported'
bootstrap = repo / 'build2/codex_fix250generationchain01/sol-k4-build-17/sol-k4-feh01'
runtime = repo / 'build2/codex_fix250generationchain01/sol-k4-build-17/sol-k4-rt02'
label = os.environ['LMX_P0_CANDIDATE']
phase = os.environ['LMX_P0_PHASE']
graph = tree / label
output = tree / (label + '-feh')
cfg = json.loads((repo / 'build2/lmx_dev/config.json').read_text(encoding='utf-8'))
manifest = stage / (label + '.sha256')
files = manifest.read_text(encoding='utf-8').splitlines()
for record in files:
    digest, name = record.split(maxsplit=1)
    assert hashlib.sha256((tree / name).read_bytes()).hexdigest() == digest, name

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

with machine_lock(Path(cfg['lock']), list(map(Path, cfg['busy_markers']))):
    output.mkdir()
    for name in ['l1trans.exe', 'l2_libc.o']:
        path = accepted_fe / name
        shutil.copyfile(path, output / name)
        assert sha(path) == sha(output / name)
    records = [accepted_fe / 'record.txt', accepted_fe / 'link-record.txt', graph / 'record.txt',
               manifest, output / 'l1trans.exe', output / 'l2_libc.o']
    ledger = ['Reused unchanged hosted frontend support objects from the accepted ternary bundle. Node and parser flag masks add no layout fields.',
              'P0 and Graph builder objects were freshly translated for this parser acceptance.']
    ledger += [f'{sha(path)}  {path.as_posix()}' for path in records]
    (output / 'record.txt').write_text('\n'.join(ledger) + '\n', encoding='utf-8', newline='\n')
    args = ['build-frontend-link', repo, tree, bootstrap, bootstrap / 'l2trans.exe', runtime, output.name]
    argv = [tool.as_posix(), '0', 'entry', '0', '--', *(x.as_posix() if isinstance(x, Path) else x for x in args)]
    log = stage / (output.name + '.log')
    result = execute(argv, stage, dict(os.environ), log, 360, Event(), cfg['memory_floor_mb'])
    print('frontend relink', result, log.as_posix(), flush=True)
    if result != ('completed', 0):
        print(log.read_bytes()[-3000:].decode('utf-8', 'replace'), flush=True)
        raise SystemExit(1)
    frontend = output / 'l2trans.exe'
    print('FRONTEND SHA256', sha(frontend), flush=True)
    accept = stage / (label + '-fe-controls')
    accept.mkdir()
    cases = {
        'plain-int': 'int: result 1 + 2\n',
        'pointer': 'int: value 7\n@int: p @value\n',
        'pointer-chain': 'int: value 7\n@int: p @value\n@@int: pp @p\n',
        'pointer-grouped': 'int: value 7\n@(int): p @value\n',
        'legacy': 'int: value 7\n@: p int @value\n',
        'pointer-no-initializer': '@int: p\n',
        'cast-pointer-type': 'int: value 7\n@int: p (cast: (@int) @value)\n@@int: pp (cast: (@@int) @p)\n',
    }
    failed = []
    for name, source in cases.items():
        path = accept / (name + '.lm2')
        path.write_text(source, encoding='utf-8', newline='\n')
        parts = [tree / 'src/l2src/convert.lm2', tree / 'src/l2src/primitive.lm2']
        result = subprocess.run([frontend, '0', 'entry', '0', '--', '--check-only', path, *parts],
                                cwd=accept, capture_output=True, timeout=40)
        data = result.stdout + result.stderr
        (accept / (name + '.log')).write_bytes(data)
        print(name, result.returncode, data.decode('utf-8', 'replace')[-500:], flush=True)
        if result.returncode:
            failed.append(name)
    print('FAILED CASES', failed, flush=True)
    raise SystemExit(bool(failed))
