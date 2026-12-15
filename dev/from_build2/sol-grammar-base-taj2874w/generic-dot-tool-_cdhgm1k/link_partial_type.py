import difflib
import hashlib
import json
import os
import re
import shutil
from pathlib import Path
from threading import Event

from tools.lmx_dev.process import execute
from tools.lmx_dev.runner import machine_lock

repo = Path.cwd()
stage = repo / 'build2/sol-grammar-base-taj2874w/generic-dot-tool-_cdhgm1k'
tree = stage / 'tree'
label = 'type-pointer-p006'
old = tree / 'type-pointer-p005-feh'
out = tree / (label + '-feh')
tool = tree / 'tool-type-pointer-p002/lmxtool-tool.exe'
frontend = repo / 'build2/codex_fix250generationchain01/sol-k4-build-17/sol-k4-feh01/l2trans.exe'
runtime = frontend.parent.parent / 'sol-k4-rt02'
config = json.loads((repo/'build2/lmx_dev/config.json').read_text(encoding='utf-8'))
abi = stage/(label+'-abi.sha256')
reuse = stage/(label+'-reuse.sha256')

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def run(name, argv, timeout):
    log = stage / (label + '-' + name + '.log')
    (stage / (label + '-' + name + '.argv.json')).write_text(json.dumps(list(map(str, argv)), ensure_ascii=False),encoding='utf-8')
    result = execute(list(map(str,argv)),tree/'src',dict(os.environ),log,timeout,Event(),config['memory_floor_mb'])
    print(name,result,log.as_posix(),flush=True)
    if result != ('completed',0):
        print(log.read_bytes()[-1800:].decode('utf-8','replace'),flush=True)
        raise SystemExit(result[1] or 1)

def normalize_declarations(text):
    return re.sub(r'\bl2_p[0-9]+_', 'l2_p_', text)

with machine_lock(Path(config['lock']),list(map(Path,config['busy_markers']))):
    old_header = tree/'headers/l2src/l2_frontend_resolve.lm1.h'
    scratch = stage/(label+'-abi-c')
    scratch.mkdir(exist_ok=True)
    new_header = scratch/old_header.name
    previous = old_header.read_text(encoding='utf-8')
    (scratch/'previous-resolve.h').write_bytes(old_header.read_bytes())
    run('verify-resolve-header',[old/'l1trans.exe',tree/'src/l2src/l2_frontend_resolve.h.lm1',new_header],60)
    current = new_header.read_text(encoding='utf-8')
    before = normalize_declarations(previous)
    after = normalize_declarations(current)
    if before != after:
        delta = '\n'.join(difflib.unified_diff(before.splitlines(),after.splitlines(),n=1))
        print(delta[:3100],flush=True)
        raise SystemExit('Resolve C declaration comparison failed')
    for line in abi.read_text().splitlines():
        digest,name=line.split('  ',1)
        if name!='src/l2src/l2_frontend_resolve.h.lm1':
            assert sha(tree/name)==digest,name
    fixed = ['C declarations for resolve are byte-equal after normalizing generated parameter indices.',
             f'{sha(old_header)}  {(scratch/"previous-resolve.h").as_posix()}',
             f'{sha(new_header)}  {new_header.as_posix()}']
    (scratch/'record.txt').write_text('\n'.join(fixed)+'\n',encoding='utf-8',newline='\n')
    print(fixed[0],flush=True)
    pin = dict(line.split('  ',1)[::-1] for line in reuse.read_text().splitlines())
    for file in ('l1trans.exe','l2_libc.o'):
        assert sha(old/file) == pin[f'{old.name}/{file}']
        shutil.copyfile(old/file,out/file)
        assert sha(out/file) == sha(old/file)
    run('link',[tool,'0','entry','0','--','build-frontend-link',repo,tree,frontend.parent,frontend,runtime,out.name],500)
    print('HOSTED SHA256',sha(out/'l2trans.exe'),flush=True)
