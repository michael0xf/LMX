from pathlib import Path
import hashlib, json, os, shutil
from threading import Event
from tools.lmx_dev.process import execute
from tools.lmx_dev.runner import machine_lock
repo=Path.cwd()
receipt=repo/'build2/sol-address-array-type-20261127'
stage=receipt/'stage'
base_stage=repo/'build2/sol-voidarray-spelling-20261127/stage'
producer=repo/'build2/sol-semicolon-20261127/stage01/tool01/lmxtool-tool.exe'
previous_runtime=repo/'build2/sol-typeref-native-01/stage/runtime05'
bootstrap=repo/'build2/codex_fix250generationchain01/sol-k4-build-17/sol-k4-feh01/l2trans.exe'
config=json.loads((repo/'build2/lmx_dev/config.json').read_text(encoding='utf8'))
def run(tool,name,*args,timeout):
    argv=[tool.as_posix(),'0','entry','0','--',*(a.as_posix() if isinstance(a,Path) else a for a in args)]
    (receipt/(name+'.argv.json')).write_text(json.dumps(argv),encoding='utf8')
    log=receipt/(name+'.log')
    result=execute(argv,receipt,dict(os.environ),log,timeout,Event(),config['memory_floor_mb'])
    print(name,result,flush=True)
    if result!=('completed',0):
        print(log.read_bytes()[-6500:].decode('utf8','replace'),flush=True)
        raise SystemExit(1)
def snapshot(label):
    if not stage.exists():
        stage.mkdir()
        for folder in ('src','headers','tools'):
            shutil.copytree(base_stage/folder,stage/folder)
    names=(repo/'selfbuild/inputs.list').read_text(encoding='utf8').splitlines()
    rows=[]
    for name in names:
        data=(repo/'selfbuild'/name).read_bytes()
        dest=stage/name
        dest.parent.mkdir(parents=True,exist_ok=True)
        dest.write_bytes(data)
        rows.append(hashlib.sha256(data).hexdigest()+'  '+name)
    mf=receipt/(label+'-sources.sha256')
    mf.write_text(chr(10).join(rows)+chr(10),encoding='utf8',newline=chr(10))
    run(producer,label+'-verify','verify',mf,stage,timeout=100)
if __name__=='__main__':
    label=os.environ.get('LMX_ADDRESS_BUILD','tool01')
    with machine_lock(Path(config['lock']),list(map(Path,config['busy_markers']))):
        snapshot(label)
        run(producer,label,'build-self',repo,stage,bootstrap.parent,bootstrap,previous_runtime/'driver.o',label,timeout=550)
