"""Complete a staged Full ABI from the pinned platform producer, then audit it."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from identifiers import canonical, validate_files

HERE = Path(__file__).resolve().parent
TARGETS = ['windows-nt4-x86','wasm-wasi-node']


def run(tool, *args):
    subprocess.run([sys.executable, '-B', HERE/tool, *args], check=True)


def build(target, abi, source):
    if target == 'windows-nt4-x86':
        with tempfile.TemporaryDirectory() as tmp:
            run('l2-client.py', abi, tmp)
            run('nt/build.py', abi, '--work', tmp)
            run('ntshared/build.py', abi, '--work', tmp, '--require-l2')
    else:
        if source is None:
            raise ValueError('WASI requires --source with the Tool archive')
        run('../embedded/wasi/package.py', abi, source)
    names = set(canonical())
    inventory = json.loads((abi/'contents.json').read_text())
    validate_files(abi, target, inventory)
    report = json.loads((abi/'report.json').read_text())
    dynamic = (report['libraries'] if target == 'windows-nt4-x86'
               else json.loads((abi/'link.json').read_text()))
    files = {p.relative_to(abi).as_posix() for p in abi.rglob('*') if p.is_file()}
    if (len(names) != 198 or set(inventory['present']) != names or inventory['missing'] or
            set(dynamic) != names or set(inventory['files']) != files - {'contents.json'} or
            any(not (abi/name).is_file() or not dynamic[name] for name in names)):
        raise ValueError('Full static/dynamic inventory mismatch: '+target)
    print(f'{target}: 198 static archives and 198 dynamic entries verified', flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('target', choices=TARGETS)
    parser.add_argument('abi', type=Path)
    parser.add_argument('--source', type=Path)
    args = parser.parse_args()
    build(args.target, args.abi.resolve(), args.source)
