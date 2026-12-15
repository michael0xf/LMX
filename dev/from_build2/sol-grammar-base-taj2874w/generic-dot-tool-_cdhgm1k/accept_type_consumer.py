import hashlib
import json
import os
import re
import subprocess
from pathlib import Path

from tools.lmx_dev.runner import machine_lock

repo = Path.cwd()
work = repo / 'build2/sol-grammar-base-taj2874w'
stage = work / 'generic-dot-tool-_cdhgm1k'
tree = stage / 'tree'
label = os.environ['LMX_P0_CANDIDATE']
config = json.loads((repo / 'build2/lmx_dev/config.json').read_text(encoding='utf-8'))
frontend = tree / (label + '-feh') / 'l2trans.exe'
inputs = work / 'type-consumer-probes'
parts = [tree / 'src/l2src/convert.lm2', tree / 'src/l2src/primitive.lm2']
out = stage / (label + '-type-checks')
out.mkdir(exist_ok=True)

def run(name, source, translate=False):
    path = inputs / (name + '.lm2')
    if source is not None:
        path = out / (name + '.lm2')
        path.write_text(source, encoding='utf-8', newline='\n')
    emit = out / (name + '.lm1')
    emit.unlink(missing_ok=True)
    args = [path, *parts, emit] if translate else ['--check-only', path, *parts]
    argv = [frontend, '0', 'entry', '0', '--', *args]
    proc = subprocess.run(argv, cwd=out, capture_output=True, timeout=45)
    data = proc.stdout + proc.stderr
    (out / (name + '.log')).write_bytes(data)
    errors = [line for line in data.splitlines() if line.startswith(b'l2trans error:')]
    print(name, proc.returncode, len(errors), errors[0].decode('utf-8', 'replace') if errors else '', flush=True)
    return proc.returncode, data, emit

checks = {
    'equivalent-literal': (None, None),
    'initialized': (None, None),
    'repeated-prefix': ('@@(2)int: third\n', None),
    'control-wrong-depth': (None, b'assignment value has incompatible type'),
    'wrong-depth': (None, b'assignment value has incompatible type'),
    'zero': (None, b'pointer count must be a positive integer'),
    'negative': (None, b'pointer count must be a positive integer'),
    'fractional': (None, b'pointer count must be an integer'),
    'count-unknown': (None, b'pointer count must be a literal integer in this backend'),
    'computed-constant': (None, b'computed pointer count is not provable by this backend yet'),
    'overflow-depth': ('@@(2147483647)int: p\n', b'pointer count is out of range'),
    'plain-int': ('int: result 1 + 2\n', None),
    'pointer': ('int: value 7\n@int: p @value\n', None),
    'pointer-chain': ('int: value 7\n@int: p @value\n@@int: pp @p\n', None),
    'pointer-grouped': ('int: value 7\n@(int): p @value\n', None),
    'legacy': ('int: value 7\n@: p int @value\n', None),
    'pointer-no-initializer': ('@int: p\n', None),
    'cast-pointer-type': ('int: value 7\n@int: p (cast: (@int) @value)\n@@int: pp (cast: (@@int) @p)\n', None),
    'named-typed-absence': (None, b'unsupported body'),
    'two-array-axes': (None, b'unsupported body'),
}
failures = []
with machine_lock(Path(config['lock']), list(map(Path, config['busy_markers']))):
    print('frontend', hashlib.sha256(frontend.read_bytes()).hexdigest(), flush=True)
    for name, (source, expected) in checks.items():
        code, data, _ = run(name, source)
        if expected is None and code != 0 or expected is not None and (code != 1 or expected not in data):
            failures.append(name)
        if expected and b'pointer count' in expected:
            errors = [line for line in data.splitlines() if line.startswith(b'l2trans error:')]
            if len(errors) != 1 or expected not in errors[0]:
                failures.append((name, 'expected a single specific diagnostic', len(errors)))
    written = 'int: value 7\n@int: p @value\n@(2)int: pp @p\n'
    code, _, output = run('emitted-depth', written, translate=True)
    control_code, _, control_output = run('control-emitted-depth', None, translate=True)
    if code or control_code or not output.exists() or not control_output.exists():
        failures.append('emit')
    else:
        pattern = rb'^[ \t]*@@: int l2_[^\r\n ]+_pp(?: [^\r\n]+)?\r?$'
        result = re.findall(pattern, output.read_bytes(), flags=re.MULTILINE)
        control = re.findall(pattern, control_output.read_bytes(), flags=re.MULTILINE)
        if len(result) != 1 or result != control:
            failures.append(('emit compare', result, control))
        else:
            print('identical L1 declaration', result[0].decode(), flush=True)
    print('failed', failures, flush=True)
    raise SystemExit(bool(failures))
