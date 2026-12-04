import json
import os
import subprocess
from pathlib import Path

from tools.lmx_dev.runner import machine_lock

repo = Path.cwd()
stage = repo / 'build2/sol-grammar-base-taj2874w/generic-dot-tool-_cdhgm1k'
tree = stage / 'tree'
tool = tree / 'tool-slice-p0/lmxtool-tool.exe'
label = os.environ['LMX_P0_CANDIDATE']
phase = os.environ['LMX_P0_PHASE']
graph = tree / label / 'graph_trans-prod.exe'
config = json.loads((repo / 'build2/lmx_dev/config.json').read_text(encoding='utf-8'))
out = stage / (os.environ.get('LMX_P0_ACCEPT_OUTPUT', label) + '-accept')
out.mkdir()
examples = repo / 'docs/spec/examples/expression_slices'
assignment_example = repo / 'docs/spec/examples/assignment_forms/011_conditional_rhs.lm3'
if phase == 'ternary':
    paths = [examples / name for name in [
        '003_lazy_conditional.lm3', '004_conditional_receiver.lm3', '008_nested_conditional.lm3',
    ]] + [assignment_example]
    boundary_code = 'int: r 0\nr := 1 ? 42 : 17\n'
    message = b'conditional expression requires its Expression projection'
else:
    paths = [path
             for family in ['assignment_forms', 'operator_depth', 'array_expressions', 'expression_slices']
             for path in sorted((examples.parent / family).glob('*.lm3'))]
    assert len(paths) == 37
    boundary_code = '[]int: a [0 1 2]\nr := a[::2]\n'
    message = b'slice requires its expression projection'

def run(exe, name, *args, timeout):
    cmd = [exe.as_posix(), '0', 'entry', '0', '--', *(p.as_posix() if isinstance(p, Path) else p for p in args)]
    proc = subprocess.run(cmd, cwd=out, capture_output=True, timeout=timeout)
    data = proc.stdout + proc.stderr
    (out / (name + '.log')).write_bytes(data)
    return proc.returncode, data

with machine_lock(Path(config['lock']), list(map(Path, config['busy_markers']))):
    rejected = []
    for path in paths:
        status, data = run(graph, 'p0-' + path.stem, 'p0', path, 'flags', timeout=20)
        if status:
            rejected.append(path.name)
        print(path.name, status, flush=True)
    assert not rejected, rejected
    probe = out / 'boundary.lm3'
    probe.write_text(boundary_code, encoding='utf-8', newline='\n')
    for name, args in [
        ('interpreter', ['run', probe, '1']),
        ('native', ['emit-check', probe, out / 'native.lm1', 'native', '1']),
        ('forced', ['emit-check', probe, out / 'forced.lm1', 'forced', '1']),
    ]:
        status, data = run(graph, name, *args, timeout=20)
        assert status and message in data, (name, status, data)
    assert not list(out.glob('*.lm1'))
    print('Unsupported executable paths rejected before emission or execution', flush=True)

    manifest = repo / 'tests/parser/current/expectations.json'
    status, data = run(tool, 'parser-suite', 'parser-suite', repo, graph, manifest, out / 'suite', timeout=160)
    for line in data.decode('utf-8', 'replace').splitlines():
        if 'PARSER-SUITE' in line or 'FAIL ' in line:
            print(line, flush=True)
    raise SystemExit(status)