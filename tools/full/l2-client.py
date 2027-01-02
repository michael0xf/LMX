"""Build one client with the same five real L2 methods for both Full targets."""
import json
from pathlib import Path
import resource
import runpy
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]


def client(abi, work):
    adapters = runpy.run_path(str(ROOT/'tools/full/adapters/check.py'))
    wanted = adapters['SMOKE']
    rows = {r['native_symbol']: r for section, r in adapters['rows']()
            if section == 'entries' and r['native_symbol'] in wanted}
    if set(rows) != wanted:
        raise ValueError('Missing L2 adapters: ' + str(wanted - set(rows)))
    sample = abi/'check/l2'
    adapters['write_sample'](rows, sample)
    (sample/'invalid.zip').write_bytes(b'invalid')
    # The native POSIX shell example refers to a Unix image and headers.
    (sample/'check.sh').unlink()
    (sample/'README.md').unlink()
    work.mkdir(parents=True, exist_ok=True)
    out = work/'l2'
    out.mkdir()
    seed = ROOT/'seed/linux'
    tool = work/'lmx'
    soft, hard = resource.getrlimit(resource.RLIMIT_STACK)
    if soft != resource.RLIM_INFINITY and soft < 67108864:
        resource.setrlimit(resource.RLIMIT_STACK, (67108864, hard))
    subprocess.run(['cc', '-std=c99', '-D_GNU_SOURCE', '-pthread', seed/'lmx.c', '-o', tool,
                    '-latomic', '-lm'], check=True)
    for name in ('lmx.c', 'lmx.lmx', 'lmx.build'):
        shutil.copyfile(seed/name, work/name)
    src = sample/'src'
    subprocess.run([tool,src/'recipe.lm2',src,src/'program.lm2',out],cwd=work,check=True)
    code = (out/'lmx.c').read_text()
    entries = [line for line in code.splitlines() if 'lm_program_rows[' in line and '] =' in line]
    methods = (sample/'methods.txt').read_text().splitlines()
    if len(methods) != len(wanted) or any(not any(m in row for row in entries) for m in methods):
        raise ValueError('Missing methods in generated client')
    shutil.copyfile(out/'lmx.lmx',sample/'lmx.lmx')
    print('Translated Full L2 client:', ', '.join(sorted(wanted)), flush=True)


if __name__ == '__main__':
    client(*[Path(arg).resolve() for arg in sys.argv[1:]])
