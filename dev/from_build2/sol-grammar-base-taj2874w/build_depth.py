import hashlib
import json
import os
import shutil
from pathlib import Path
from threading import Event

from tools.lmx_dev.process import available_memory_mb, execute
from tools.lmx_dev.runner import machine_lock

root = Path.cwd()
scratch = root / 'build2/sol-grammar-base-taj2874w'
sets = root / 'build2/codex_fix250generationchain01'
accepted = sets / 'sol-k4-build-17'
previous = sets / 'sol-k4-build-17'
stage = scratch / 'depth-stage01'
tool = accepted / 'sol-k4-tool01/lmxtool-tool.exe'
frontend = previous / 'sol-k4-feh01/l2trans.exe'
runtime = previous / 'sol-k4-rt02'
config = json.loads((root / 'build2/lmx_dev/config.json').read_text(encoding='utf-8'))
edited = ['src/l2src/p0_parser.lm2', 'src/l2src/p0_scan.lm2']
manifest = scratch / 'depth-tokens.sha256'
source = root / 'selfbuild'

def run(label, exe, *args, timeout):
    argv = [exe.as_posix(), '0', 'entry', '0', '--', *(arg.as_posix() if isinstance(arg, Path) else str(arg) for arg in args)]
    with (scratch / 'commands.jsonl').open('a', encoding='utf-8') as commands:
        commands.write(json.dumps(argv) + '\n')
    log = scratch / (label + '.log')
    outcome, status = execute(argv, scratch, dict(os.environ), log, timeout, Event(), config['memory_floor_mb'])
    print(label, outcome, status, log, flush=True)
    if outcome != 'completed' or status != 0:
        print(log.read_bytes()[-1800:].decode('utf-8', 'replace'), flush=True)
        raise SystemExit(status or 1)

with machine_lock(Path(config['lock']), list(map(Path, config['busy_markers']))):
    available = available_memory_mb()
    if available is not None and available < config['memory_start_mb']:
        raise SystemExit(f'Not enough free memory: {available} MiB')
    pinned = {}
    for relative in edited:
        pinned[relative] = hashlib.sha256((source / relative).read_bytes()).hexdigest()
    old = (source / 'inputs.sha256').read_text(encoding='utf-8').splitlines()
    rows = []
    for line in old:
        name = line.split(maxsplit=1)[1]
        rows.append(f'{pinned[name]}  {name}' if name in pinned else line)
    manifest.write_text('\n'.join(rows) + '\n', encoding='utf-8', newline='\n')
    print('P0 SHA256', pinned, flush=True)
    assert all(hashlib.sha256((stage / name).read_bytes()).hexdigest() == sha for name, sha in pinned.items())
    run('depth-stage-verify', tool, 'verify', manifest, stage, timeout=75)
    accepted_manifest = dict(
        (name, sha) for sha, name in
        (line.split(maxsplit=1) for line in (accepted / 'inputs.sha256').read_text(encoding='utf-8').splitlines()))
    generated = []
    for path in sorted((accepted / 'src').rglob('*.lm1')):
        relative_artifact = path.relative_to(accepted)
        target = stage / relative_artifact
        if not target.is_file() and relative_artifact.as_posix() not in accepted_manifest:
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, target)
            generated.append(f'{hashlib.sha256(path.read_bytes()).hexdigest()}  {relative_artifact.as_posix()}')
    (scratch / 'depth-generated-lm1.sha256').write_text('\n'.join(generated) + '\n', encoding='utf-8')
    print('Reused unchanged generated LM1 artifacts:', len(generated), flush=True)
    label = 'graph-depth-tokens'
    run('depth-graph-build', tool, 'build-graph', root, stage, frontend.parent, frontend, runtime, label, timeout=600)
    graph = stage / label / 'graph_trans-prod.exe'
    print('Graph SHA256', hashlib.sha256(graph.read_bytes()).hexdigest(), flush=True)