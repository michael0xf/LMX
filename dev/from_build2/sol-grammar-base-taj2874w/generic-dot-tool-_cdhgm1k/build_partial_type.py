import hashlib
import json
import os
import re
from pathlib import Path
from threading import Event

from tools.lmx_dev.process import available_memory_mb, execute
from tools.lmx_dev.runner import machine_lock

repo = Path.cwd()
stage = repo / 'build2/sol-grammar-base-taj2874w/generic-dot-tool-_cdhgm1k'
tree = stage / 'tree'
label = os.environ.get('LMX_P0_CANDIDATE','type-pointer-p006')
base = 'type-pointer-p005'
prior = tree / (base + '-feh')
tool = tree / 'tool-type-pointer-p002/lmxtool-tool.exe'
frontend = repo / 'build2/codex_fix250generationchain01/sol-k4-build-17/sol-k4-feh01/l2trans.exe'
runtime = frontend.parent.parent / 'sol-k4-rt02'
modules = ('l2_frontend_helpers', 'l2_frontend_resolve', 'l2_frontend_emit')
changes = [f'src/l2src/{mod}.lm2' for mod in modules]
config = json.loads((repo/'build2/lmx_dev/config.json').read_text(encoding='utf-8'))
manifest = stage / (label + '.sha256')
reuse = stage / (label+'-reuse.sha256')
abi = stage / (label+'-abi.sha256')

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write_manifest(path, mapping):
    path.write_text(''.join(f'{digest}  {name}\n' for name,digest in mapping.items()), encoding='utf-8', newline='\n')

def run(name,*args,timeout):
    argv = [tool.as_posix(), '0', 'entry', '0', '--', *(a.as_posix() if isinstance(a,Path) else a for a in args)]
    log = stage/(label+'-'+name+'.log')
    (stage/(label+'-'+name+'.argv.json')).write_text(json.dumps(argv),encoding='utf-8')
    result = execute(argv,stage,dict(os.environ),log,timeout,Event(),config['memory_floor_mb'])
    print(name,result,log.as_posix(),flush=True)
    if result != ('completed',0):
        print(log.read_bytes()[-2000:].decode('utf-8','replace'),flush=True)
        raise SystemExit(result[1] or 1)

with machine_lock(Path(config['lock']),list(map(Path,config['busy_markers']))):
    available = available_memory_mb()
    if available is not None and available < config['memory_start_mb']:
        raise SystemExit(f'Not enough free memory: {available} MiB')
    rows = dict(line.split('  ', 1)[::-1] for line in (stage/(base+'.sha256')).read_text().splitlines())
    for name in changes:
        path = repo/'selfbuild'/name
        content = path.read_bytes()
        assert sha(tree/name) in (rows[name], hashlib.sha256(content).hexdigest()), name
        (tree/name).write_bytes(content)
        rows[name] = hashlib.sha256(content).hexdigest()
    write_manifest(manifest,rows)
    run('verify','verify',manifest,tree,timeout=75)

    by_path = {}
    for record in (prior/'record.txt', prior/'link-record.txt'):
        for line in record.read_text(encoding='utf-8',errors='strict').splitlines():
            match = re.fullmatch(r'\s*(?:in |out )?([0-9a-f]{64})  ?(.+)',line)
            if match:
                digest, name = match.groups()
                name = name.lstrip()
                if name.startswith(tree.as_posix() + '/'):
                    by_path[name[len(tree.as_posix())+1:]] = digest
    keep = {}
    for name,digest in by_path.items():
        if name.endswith('.lm1') and name.startswith('src/') and all(
            name not in (f'src/l2src/{m}.h.lm1',f'src/l2src/{m}.lm1') for m in modules):
            assert sha(tree/name) == digest, name
            keep[name] = digest
    assert all(f'src/l2src/{mod}.lm1' in keep for mod in ('p0_parser','l2_frontend_types','l2_frontend_core','l2_frontend_lower'))
    for file in ('l1trans.exe','l2_libc.o'):
        key = f'{prior.name}/{file}'
        assert sha(tree/key) == by_path[key], key
        keep[key] = by_path[key]
    write_manifest(reuse,keep)
    abi_names = ['src/l1src/p0.h.lm1','src/l2src/l2_application.h.lm1',
                 'src/l2src/l2_machine_types_abi.h.lm1','src/l2src/lmx_graph.h.lm1',
                 'src/l2src/l2_frontend_helpers.h.lm1','src/l2src/l2_frontend_resolve.h.lm1',
                 'src/l2src/l2_frontend_emit.h.lm1']
    write_manifest(abi,{name: sha(tree/name) for name in abi_names})
    run('part','build-frontend-part',repo,tree,frontend.parent,frontend,label+'-feh',','.join(modules),reuse,abi,prior,timeout=660)
    run('link','build-frontend-link',repo,tree,frontend.parent,frontend,runtime,label+'-feh',timeout=500)
    result=tree/(label+'-feh')/'l2trans.exe'
    print('HOSTED SHA256',sha(result),flush=True)
