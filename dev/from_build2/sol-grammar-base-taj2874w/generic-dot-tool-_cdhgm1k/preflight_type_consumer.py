import hashlib
import json
import os
import shlex
from pathlib import Path
from threading import Event

from tools.lmx_dev.process import execute
from tools.lmx_dev.runner import machine_lock

repo = Path.cwd()
work = repo / 'build2/sol-grammar-base-taj2874w/generic-dot-tool-_cdhgm1k'
tree = work / 'tree'
label = os.environ['LMX_P0_CANDIDATE']
cfg = json.loads((repo / 'build2/lmx_dev/config.json').read_text())
build_record = tree / (os.environ.get('LMX_FE_RECORD', 'type-pointer-p003-feh')) / 'record.txt'
module = os.environ.get('LMX_FE_MODULE', 'l2_frontend_helpers')
out = work / (label + '-' + module + '-preflight')
out.mkdir()
relative = 'src/l2src/' + module + '.lm2'
commands = [line[2:] for line in build_record.read_text(encoding='utf-8').splitlines()
            if line.startswith('$ ') and ' --header ' in line and module + '.lm2' in line]
assert len(commands) == 1, len(commands)
argv = shlex.split(commands[0], posix=True)
header_pos = argv.index('--header') + 1
assert argv[header_pos+1] == (tree / relative).as_posix()
assert Path(argv[-1]).name == module + '.lm1'
argv[header_pos] = (out / (module + '.h.lm1')).as_posix()
argv[header_pos+1] = (out / (module + '.lm2')).as_posix()
argv[-1] = (out / (module + '.lm1')).as_posix()
(out / 'argv.json').write_text(json.dumps(argv), encoding='utf-8')
with machine_lock(Path(cfg['lock']), list(map(Path, cfg['busy_markers']))):
    snapshot = (repo / 'selfbuild' / relative).read_bytes()
    (out / (module + '.lm2')).write_bytes(snapshot)
    digest = hashlib.sha256(snapshot).hexdigest()
    print(module, 'source SHA256', digest, flush=True)
    result = execute(argv, tree / 'src', dict(os.environ), out / 'compile.log',
                     180, Event(), cfg['memory_floor_mb'])
    print(result, out.as_posix(), flush=True)
    if result != ('completed', 0):
        print((out / 'compile.log').read_bytes()[-1800:].decode('utf-8', 'replace'), flush=True)
        raise SystemExit(result[1] or 1)
