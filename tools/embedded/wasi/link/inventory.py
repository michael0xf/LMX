"""Pair real symbols in the final wasm32 archives with the loadable modules."""
import hashlib
import json
from pathlib import Path
import runpy
import subprocess

HERE = Path(__file__).resolve().parent
symbols = runpy.run_path(str(HERE.parent/'build.py'))['symbols']


def pair(abi, providers):
    files = {p.name for p in abi.glob('*.a')}
    if files != set(providers['archives']):
        raise ValueError(f'Missing/extra archive names: {files ^ set(providers["archives"])}')
    info = {}
    script = """
        const fs=require('node:fs');
        const module=new WebAssembly.Module(fs.readFileSync(process.argv[1]));
        const functions=WebAssembly.Module.exports(module).filter(x=>x.kind==='function').map(x=>x.name);
        console.log(JSON.stringify(functions));
    """
    for name, entry in providers['modules'].items():
        funcs = set(json.loads(subprocess.check_output(['node','-e',script,abi/name])))
        for archive in entry['archives']:
            path = abi/archive
            symbols_in_a = symbols(path)
            exports = sorted(set(symbols_in_a).intersection(funcs))
            if not exports or archive in info:
                raise ValueError(f'{archive}: absent or duplicate exports in {name}')
            info[archive] = dict(module=name, exports=exports, indexed=len(symbols_in_a),
                                 sha256=hashlib.sha256(path.read_bytes()).hexdigest())
    if set(info) != files:
        raise ValueError('Incomplete dual coverage: ' + str(files ^ set(info)))
    (abi/'link.json').write_text(json.dumps(info,sort_keys=True,separators=(',',':'))+'\n')
    print('WASI:',len(info),'static archives and',sum(len(v['exports']) for v in info.values()),
          'matching exported functions across',len(providers['modules']),'loadable modules')
