import hashlib
import json
import os
import subprocess
from pathlib import Path
from threading import Event

from tools.lmx_dev.process import available_memory_mb, execute
from tools.lmx_dev.runner import machine_lock

repo = Path.cwd()
stage = repo / 'build2/sol-grammar-base-taj2874w/generic-dot-tool-_cdhgm1k'
tree = stage / 'tree'
label = 'tool-type-pointer-p002'
args = json.loads((stage / 'tool-slice-p0-build.argv.json').read_text())
tool = tree / 'tool-slice-p0/lmxtool-tool.exe'
args[0] = tool.as_posix()
args[-1] = label
config = json.loads((repo / 'build2/lmx_dev/config.json').read_text(encoding='utf-8'))
manifest = stage / (label + '.sha256')
edited = ['src/l2src/p0_parser.lm2', 'src/l2src/l2_frontend_helpers.lm2', 'src/l2src/l2_frontend_types.lm2', 'src/l2src/l2_frontend_resolve.lm2']
recipe = 'tools/build.lm2'

def run(name, argv, timeout):
    log = stage / (label + '-' + name + '.log')
    (stage / (label + '-' + name + '.argv.json')).write_text(json.dumps(argv), encoding='utf-8')
    status = execute(argv, stage, dict(os.environ), log, timeout, Event(), config['memory_floor_mb'])
    print(name, status, log.as_posix(), flush=True)
    if status != ('completed', 0):
        print(log.read_bytes()[-3200:].decode('utf-8', 'replace'), flush=True)
        raise SystemExit(status[1] or 1)

with machine_lock(Path(config['lock']), list(map(Path, config['busy_markers']))):
    available = available_memory_mb()
    if available is not None and available < config['memory_start_mb']:
        raise SystemExit(f'Not enough free memory: {available} MiB')
    inputs = dict(line.split('  ', 1)[::-1] for line in (repo/'selfbuild/inputs.sha256').read_text().splitlines())
    for name in edited:
        file = (tree / name)
        if hashlib.sha256(file.read_bytes()).hexdigest() != inputs[name]:
            accepted = subprocess.check_output(['git', 'show', 'HEAD:selfbuild/' + name], cwd=repo)
            assert hashlib.sha256(accepted).hexdigest() == inputs[name], name
            file.write_bytes(accepted)
    content = (repo / 'selfbuild' / recipe).read_bytes()
    assert b'frontend_names[263] := "lm_compiler_counted_reason"' in content
    (tree / recipe).write_bytes(content)
    inputs[recipe] = hashlib.sha256(content).hexdigest()
    manifest.write_text(''.join(f'{digest}  {name}\n' for name, digest in inputs.items()), newline='\n')
    run('verify', [tool.as_posix(), '0', 'entry', '0', '--', 'verify', manifest.as_posix(), tree.as_posix()], 75)
    backend = Path(args[8]) / 'l1trans.exe'
    assert backend.is_file(), backend
    for folder in ('l1src', 'l2src'):
        for source_header in (tree / 'src' / folder).glob('*.h.lm1'):
            name = source_header.name.removesuffix('.h.lm1') + '.lm1.h'
            dest = tree / 'headers' / folder / name
            if not dest.exists():
                log = stage / (label + '-header-' + name + '.log')
                result = execute([backend.as_posix(), source_header.as_posix(), dest.as_posix()],
                                 tree / 'src', dict(os.environ), log, 45, Event(), config['memory_floor_mb'])
                assert result == ('completed', 0) and dest.is_file(), (name, result, log)
                print('regenerated', dest.as_posix(), flush=True)
    run('build', args, 480)
    result = tree / label / 'lmxtool-tool.exe'
    print('TOOL SHA256', hashlib.sha256(result.read_bytes()).hexdigest(), flush=True)
