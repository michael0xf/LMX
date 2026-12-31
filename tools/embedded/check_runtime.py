#!/usr/bin/env python3
"""Check the final Commander payload, including indirect ELF dependencies.

Never use the build host's loader or its search path to satisfy an import.
This checks declared imports. The separate launch tests exercise late loading
(SDL backends, the clipboard and the window adapter).
"""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys


GLIBC = {'libc.so.6', 'libm.so.6', 'libpthread.so.0', 'libdl.so.2',
         'librt.so.1', 'ld-linux-x86-64.so.2'}
RV_LOADER = 'ld-musl-riscv64.so.1'


def require(condition, message):
    if not condition:
        raise ValueError(message)


def files(root):
    for path in sorted(root.rglob('*')):
        if path.is_symlink():
            target = path.resolve(strict=True)
            require(target.is_relative_to(root) and target.is_file(),
                    f'{path}: link outside payload or linked directory')
        if path.is_file():
            yield path


def check_elf(profile, root):
    rv = profile == 'rv64'
    machine = 'RISC-V' if rv else 'Advanced Micro Devices X86-64'
    system = set() if rv else GLIBC
    if rv:
        required_elf = ['lmx', 'lmx-gui', RV_LOADER]
    else:
        required_elf = ['c2m', 'liblmxlibraries.so']
    data = [] if rv else ['commander.bmir', 'lmx_commander']
    for name in required_elf + data:
        require((root / name).is_file(), f'missing {root/name}')

    imports = {}
    interpreters = set()
    for path in files(root):
        with path.open('rb') as stream:
            if stream.read(4) != b'\x7fELF':
                continue
        require(path.parent == root, f'unexpected ELF directory: {path}')
        info = subprocess.check_output(['readelf', '-WhldV', path], text=True,
                                       env={**os.environ, 'LC_ALL': 'C'})
        require(re.search(r'Class:\s+ELF64\b', info) and
                re.search(r'Machine:\s+' + re.escape(machine) + r'\s*$', info, re.M)
                and re.search(r'^\s*LOAD\s', info, re.M), f'wrong ELF target: {path}')
        interp = re.findall(r'Requesting program interpreter: ([^\]]+)', info)
        if rv:
            require(not interp and not re.search(r'^\s*INTERP\s', info, re.M)
                    and 'GLIBC_' not in info and 'double-float ABI' in info,
                    f'expected RV64 LP64D without host interpreter or glibc: {path}')
        else:
            require(all(i == '/lib64/ld-linux-x86-64.so.2' for i in interp),
                    f'unexpected interpreter {interp} in {path}')
        interpreters.update(interp)
        imports[path.name] = set(re.findall(r'\(NEEDED\).*?\[([^\]]+)\]', info))

    require(set(required_elf) <= imports.keys(), f'missing ELF in {root}')
    provided = imports.keys()
    if rv:
        require(not imports['lmx'] and not imports[RV_LOADER], 'launcher or loader not static')
        # musl's loader doubles as libc for both compiler spellings.
        provided = provided | {'libc.so', 'libc.musl-riscv64.so.1'}
    unresolved = {name: sorted(libs - provided - system) for name, libs in imports.items()
                  if libs - provided - system}
    require(not unresolved, f'{root.name}: external shared libraries: {unresolved}')
    host = set.union(*imports.values()) & system
    print(f'{root.name}: checked {len(imports)} ELF names, host imports '
          f'{sorted(host | interpreters) or "none"}')


def check_wasi(root):
    # Ask Node to inspect the imports, without instantiating the guest.
    script = """const fs = require('node:fs');
        const mod = new WebAssembly.Module(fs.readFileSync(process.argv[1]));
        console.log(JSON.stringify(WebAssembly.Module.imports(mod)));"""
    modules = [p for p in files(root) if p.suffix == '.wasm']
    require(root / 'lmx.wasm' in modules, 'missing lmx.wasm')
    for path in modules:
        rows = json.loads(subprocess.check_output(['node', '-e', script, path]))
        names = {item['module'] for item in rows}
        require(names <= {'panels', 'wasi_snapshot_preview1'},
                f'{path}: unexpected imports {sorted(names)}')
        print(f'{path.name}: checked {len(rows)} WASM imports from {sorted(names)}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('profile', choices=('mir', 'rv64', 'wasi'))
    parser.add_argument('root', type=Path)
    args = parser.parse_args()
    root = args.root.resolve(strict=True)
    if args.profile == 'wasi':
        check_wasi(root)
    elif args.profile == 'mir':
        # Each flavour must work without the other.
        bins = [root / d for d in ('terminal', 'window') if (root / d).is_dir()]
        require(bins, f'no MIR programs in {root}')
        for directory in bins:
            check_elf(args.profile, directory)
    else:
        check_elf(args.profile, root)


if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        sys.exit(str(exc))
