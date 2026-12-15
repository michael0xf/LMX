import hashlib
import json
import os
import re
import shutil
import subprocess
from pathlib import Path
from threading import Event

from tools.lmx_dev.process import available_memory_mb, execute
from tools.lmx_dev.runner import machine_lock

repo = Path.cwd()
stage = repo / 'build2/sol-grammar-base-taj2874w/generic-dot-tool-_cdhgm1k'
tree = stage / 'tree'
label = os.environ['LMX_RETYPE_CANDIDATE']
fixtures = repo / 'build2/haiku-retype-20261127'
config = json.loads((repo / 'build2/lmx_dev/config.json').read_text(encoding='utf-8'))
root = tree / label
out = stage / (label + '-acceptance')
tool = tree / 'tool-type-pointer-p002/lmxtool-tool.exe'
frontend = repo / 'build2/codex_fix250generationchain01/sol-k4-build-17/sol-k4-feh01/l2trans.exe'
runtime = frontend.parent.parent / 'sol-k4-rt02'
manifest = stage / (label + '.sha256')
source = repo / 'selfbuild'
target = 'src/l2src/l2_graph_retype.lm2'

def build(name, *args, timeout):
    argv = [tool.as_posix(), '0', 'entry', '0', '--', *(a.as_posix() if isinstance(a, Path) else a for a in args)]
    log = stage / (label + '-' + name + '.log')
    (stage / (label + '-' + name + '.argv.json')).write_text(json.dumps(argv), encoding='utf-8')
    result = execute(argv, stage, dict(os.environ), log, timeout, Event(), config['memory_floor_mb'])
    print(name, result, flush=True)
    if result != ('completed', 0):
        print(log.read_bytes()[-2300:].decode('utf-8','replace'), flush=True)
        raise SystemExit(result[1] or 1)

def run(name, exe, *args, timeout=30):
    argv = [exe, '0', 'entry', '0', '--', *args]
    proc = subprocess.run(argv, cwd=out, capture_output=True, timeout=timeout)
    data = proc.stdout + proc.stderr
    (out / (name + '.log')).write_bytes(data)
    print(name, proc.returncode, flush=True)
    return proc.returncode, proc.stdout

with machine_lock(Path(config['lock']), list(map(Path, config['busy_markers']))):
    available = available_memory_mb()
    if available is not None and available < config['memory_start_mb']:
        raise SystemExit(f'Not enough free memory: {available} MiB')
    rows = dict(line.split('  ', 1)[::-1] for line in (source/'inputs.sha256').read_text().splitlines())
    content = (source/target).read_bytes()
    sha = hashlib.sha256(content).hexdigest()
    assert rows[target] != sha
    rows[target] = sha
    (tree/target).write_bytes(content)
    manifest.write_text(''.join(f'{value}  {name}\n' for name, value in rows.items()), newline='\n')
    build('verify', 'verify', manifest, tree, timeout=90)
    build('graph', 'build-graph', repo, tree, frontend.parent, frontend, runtime, label, timeout=660)
    graph = root / 'graph_trans-prod.exe'
    print('GRAPH SHA256', hashlib.sha256(graph.read_bytes()).hexdigest(), flush=True)
    out.mkdir()
    scratch = out / 'sources'
    shutil.copytree(fixtures / 'root', scratch)
    names = fixtures / 'list.txt'
    dry = out / 'dry-report.txt'
    code, _ = run('dry', graph, 'retype', '--dry', scratch, names, dry)
    assert code == 0
    for original in (fixtures/'root').iterdir():
        assert original.read_bytes() == (scratch/original.name).read_bytes(), original
    expected_report = (fixtures/'expected/dry-report.txt').read_bytes().splitlines()
    actual_dry = dry.read_bytes().splitlines()
    if actual_dry != expected_report:
        print('DRY REPORT DIFFERS', '\n'.join(s.decode('utf-8','replace') for s in actual_dry), flush=True)

    write = out / 'write-report.txt'
    code, _ = run('write', graph, 'retype', '--write', scratch, names, write)
    assert code == 0
    assert write.read_bytes().splitlines() == actual_dry
    for path in sorted((fixtures/'expected/write').glob('*.lm2')):
        actual = (scratch/path.name).read_bytes()
        assert actual == path.read_bytes(), path.name
        code, _ = run('reparse-'+path.stem, graph, 'p0', scratch/path.name, 'lower-types', 'flags')
        assert code == 0, path.name
    reread = out / 'reread-report.txt'
    code, _ = run('reread', graph, 'retype', '--dry', scratch, names, reread)
    assert code == 0 and re.search(rb'\bedits[ \t]+0(?:[ \t]|$)', reread.read_bytes())

    legacy = out / 'equivalent-original.lm2'
    prefix = out / 'equivalent-written.lm2'
    legacy.write_text('@: prime int\n@@: top int @prime\n', encoding='utf-8', newline='\n')
    prefix.write_text('@int: prime\n@@int: top @prime\n', encoding='utf-8', newline='\n')
    first, old = run('old-lowered', graph, 'p0', legacy, 'lower-types', 'flags')
    second, new = run('prefix-lowered', graph, 'p0', prefix, 'lower-types', 'flags')
    assert first == 0 and second == 0 and old == new, (old, new)

    code, log = run('parser-suite', tool, 'parser-suite', repo, graph, repo/'tests/parser/current/expectations.json', out/'suite', timeout=180)
    for line in log.decode('utf-8','replace').splitlines():
        if 'PARSER-SUITE' in line or 'FAIL ' in line:
            print(line, flush=True)
    assert code == 0
