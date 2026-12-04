import hashlib
import json
import os
import subprocess
from pathlib import Path
from threading import Event

from tools.lmx_dev.process import available_memory_mb, execute
from tools.lmx_dev.runner import machine_lock

repo = Path.cwd()
work = repo / 'build2/sol-grammar-base-taj2874w'
stage = work / 'generic-dot-tool-_cdhgm1k'
tree = stage / 'tree'
accepted = repo / 'build2/codex_fix250generationchain01/sol-k4-build-17'
tool = tree / 'tool-slice-p0/lmxtool-tool.exe'
frontend = accepted / 'sol-k4-feh01/l2trans.exe'
runtime = accepted / 'sol-k4-rt02'
source = repo / 'selfbuild'
config = json.loads((repo / 'build2/lmx_dev/config.json').read_text(encoding='utf-8'))
label = os.environ['LMX_P0_CANDIDATE']
manifest = stage / (label + '.sha256')
edited = {
    'src/l2src/p0_parser.lm2', 'src/l2src/p0_scan.lm2',
    'src/l2src/l2_graph_build.lm2', 'src/l2src/l2_graph_tool.lm2', 'tools/build.lm2',
}

def run(log_name, *args, timeout):
    argv = [tool.as_posix(), '0', 'entry', '0', '--', *(a.as_posix() if isinstance(a, Path) else a for a in args)]
    log = stage / (label + '-' + log_name + '.log')
    (stage / (label + '-' + log_name + '.argv.json')).write_text(json.dumps(argv), encoding='utf-8')
    outcome, status = execute(argv, stage, dict(os.environ), log, timeout, Event(), config['memory_floor_mb'])
    print(log_name, outcome, status, log.as_posix(), flush=True)
    if (outcome, status) != ('completed', 0):
        print(log.read_bytes()[-3200:].decode('utf-8', 'replace'), flush=True)
        raise SystemExit(status or 1)

with machine_lock(Path(config['lock']), list(map(Path, config['busy_markers']))):
    available = available_memory_mb()
    if available is not None and available < config['memory_start_mb']:
        raise SystemExit(f'Not enough free memory: {available} MiB')
    pinned = {}
    for name in edited:
        data = (source / name).read_bytes()
        if name == 'tools/build.lm2':
            assert (tree / name).read_bytes() == data, 'Need to rebuild generator'
        else:
            (tree / name).write_bytes(data)
        pinned[name] = hashlib.sha256(data).hexdigest()
    print(pinned, flush=True)
    rows = []
    for line in (source / 'inputs.sha256').read_text(encoding='utf-8').splitlines():
        name = line.split(maxsplit=1)[1]
        rows.append(f'{pinned[name]}  {name}' if name in pinned else line)
    manifest.write_text('\n'.join(rows) + '\n', encoding='utf-8', newline='\n')
    run('verify', 'verify', manifest, tree, timeout=75)
    run('graph', 'build-graph', repo, tree, frontend.parent, frontend, runtime, label, timeout=600)
    graph = tree / label / 'graph_trans-prod.exe'
    print('GRAPH SHA256', hashlib.sha256(graph.read_bytes()).hexdigest(), flush=True)
    header = (tree / 'src/l1src/p0.h.lm1').read_bytes()
    assert b'define: LM_P0_NODE_SLICE_SEPARATOR 256U' in header
    assert b'define: LM_P0_FIELD_PARSE_INDEX_SUFFIX 32U' in header

    out = stage / (label + '-probes')
    out.mkdir()
    for sample in sorted((work / os.environ['LMX_P0_CASES']).glob('*.lmx')):
        args = ['p0', sample.as_posix(), 'flags']
        log = out / (sample.stem + '.log')
        proc = subprocess.run([graph.as_posix(), '0', 'entry', '0', '--', *args], cwd=out, capture_output=True, timeout=15)
        output = proc.stdout + proc.stderr
        log.write_bytes(output)
        lines = [line.strip() for line in output.decode('utf-8', 'replace').splitlines()
                 if ('frame head' in line or 'P0 parse error' in line)]
        print(sample.stem, proc.returncode, ' | '.join(lines), flush=True)