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
tool = tree / os.environ.get('LMX_TYPE_TOOL', 'tool-slice-p0') / 'lmxtool-tool.exe'
frontend = accepted / 'sol-k4-feh01/l2trans.exe'
runtime = accepted / 'sol-k4-rt02'
source = repo / 'selfbuild'
config = json.loads((repo / 'build2/lmx_dev/config.json').read_text(encoding='utf-8'))
label = os.environ['LMX_P0_CANDIDATE']
manifest = stage / (label + '.sha256')
edited = os.environ['LMX_TYPE_EDITED'].split(',')
assert len(edited) == len(set(edited))
assert all(path.startswith('src/l2src/') and path.endswith('.lm2') and '..' not in path for path in edited)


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
    inputs = dict(line.split('  ', 1)[::-1] for line in (source/'inputs.sha256').read_text().splitlines())
    recipe = 'tools/build.lm2'
    recipe_digest = hashlib.sha256((source / recipe).read_bytes()).hexdigest()
    assert recipe_digest == hashlib.sha256((tree / recipe).read_bytes()).hexdigest()
    if recipe_digest != inputs[recipe]:
        tool_manifest = (stage / (tool.parent.name + '.sha256')).read_text().splitlines()
        assert f'{recipe_digest}  {recipe}' in tool_manifest
        inputs[recipe] = recipe_digest
    for name in edited:
        assert name in inputs
        content = (source/name).read_bytes()
        digest = hashlib.sha256(content).hexdigest()
        assert inputs[name] != digest, name
        (tree/name).write_bytes(content)
        inputs[name] = digest
    manifest.write_text(''.join(f'{digest}  {name}\n' for name, digest in inputs.items()), newline='\n')
    run('verify', 'verify', manifest, tree, timeout=75)
    reuse_graph = os.environ.get('LMX_TYPE_REUSE_GRAPH')
    if reuse_graph:
        graph_manifest = dict(line.split('  ', 1)[::-1] for line in (stage / (reuse_graph + '.sha256')).read_text().splitlines())
        for name, digest in inputs.items():
            if name in ['src/l2src/l2_frontend_helpers.lm2', 'src/l2src/l2_frontend_resolve.lm2', 'src/l2src/l2_frontend_types.lm2', 'tools/build.lm2']:
                continue
            assert graph_manifest[name] == digest, name
        graph = tree/(reuse_graph + '-graph')/'graph_trans-prod.exe'
        print('REUSE GRAPH', hashlib.sha256(graph.read_bytes()).hexdigest(), graph.as_posix(), flush=True)
    run('hosted', 'build-frontend-host', repo, tree, frontend.parent, frontend, runtime, label+'-feh', timeout=1200)
    if not reuse_graph and any(name.endswith(('/p0_parser.lm2','/p0_scan.lm2')) for name in edited):
        run('graph', 'build-graph', repo, tree, frontend.parent, frontend, runtime, label+'-graph', timeout=660)
    result = tree/(label+'-feh')/'l2trans.exe'
    print('FRONTEND SHA256', hashlib.sha256(result.read_bytes()).hexdigest(), flush=True)
