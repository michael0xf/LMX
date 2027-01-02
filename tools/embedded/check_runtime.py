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
    arch = 'riscv64' if rv else 'x86_64'
    loader = f'ld-musl-{arch}.so.1'
    launcher = 'lmx' if rv else 'lmx_commander'
    required_elf = [loader, launcher]
    if rv:
        required_elf.append('lmx-gui')
    else:
        require(not (root / 'c2m').exists(), 'C compiler in runtime')
        required_elf += ['mir-run', 'liblmxlibraries.so', 'libxcb.so.1']
    data = [] if rv else ['commander.bmir']
    for name in required_elf + data:
        require((root / name).is_file(), f'missing {root/name}')

    imports = {}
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
        require(not re.search(r'^\s*INTERP\s', info, re.M) and 'GLIBC_' not in info,
                f'expected {arch} without host interpreter or glibc: {path}')
        if rv:
            require('double-float ABI' in info, f'expected RV64 LP64D: {path}')
        imports[path.name] = set(re.findall(r'\(NEEDED\).*?\[([^\]]+)\]', info))

    require(set(required_elf) <= imports.keys(), f'missing ELF in {root}')
    require(not imports[launcher] and not imports[loader], 'launcher or loader not static')
    # The bundled musl loader doubles as libc for both compiler spellings.
    provided = imports.keys() | {'libc.so', f'libc.musl-{arch}.so.1'}
    unresolved = {name: sorted(libs - provided) for name, libs in imports.items()
                  if libs - provided}
    require(not unresolved, f'{root.name}: external shared libraries: {unresolved}')
    print(f'{root.name}: checked {len(imports)} ELF names, no host imports')


def check_portable_file(name, magic):
    # Pure JS host adapters (including the Commander X11 client) are allowed.
    # Reject loadable native files and ELF images even without an extension.
    path = name.lower().replace('\\', '/')
    require(magic != b'\x7fELF' and not re.search(r'\.(?:so(?:\.[^/]*)?|exe|dll|dylib|node)$', path)
            and not re.search(r'(?:^|/)(?:koffi|mpirun|libmpi)(?:[./_-]|$)', path),
            f'{name}: native dependency in WASI payload')


def check_wasi(root):
    # Ask Node to inspect the imports, without instantiating the guest.
    script = """const fs = require('node:fs');
        const mod = new WebAssembly.Module(fs.readFileSync(process.argv[1]));
        console.log(JSON.stringify(WebAssembly.Module.imports(mod)));"""
    modules = []
    for path in files(root):
        with path.open('rb') as stream:
            check_portable_file(path.relative_to(root).as_posix(), stream.read(4))
        if path.suffix == '.wasm':
            modules.append(path)
    require(root / 'lmx.wasm' in modules, 'missing lmx.wasm')
    for path in modules:
        rows = json.loads(subprocess.check_output(['node', '-e', script, path]))
        relative = path.relative_to(root).as_posix()
        if relative in {'abi/full/workers/batch.wasm', 'abi/full/threads/pool.wasm', 'abi/full/event/event.wasm'}:
            memory = dict(module='env', name='memory', kind='memory')
            require(rows.count(memory) == 1, f'{relative}: worker memory')
            rows.remove(memory)
            require((not rows or relative != 'abi/full/workers/batch.wasm') and
                    all(item['module'] == 'wasi_snapshot_preview1' and item['kind'] == 'function'
                        for item in rows), f'{relative}: worker imports')
            print(f'{relative}: shared memory, {len(rows)} WASI functions')
            continue
        if relative == 'abi/full/mpi/pnetcdf.wasm':
            for name in ('exchange', 'unsupported'):
                bridge = dict(module='lmx_mpi', name=name, kind='function')
                require(rows.count(bridge) == 1, f'{relative}: MPI import {name}')
                rows.remove(bridge)
            require(rows and all(item['module'] == 'wasi_snapshot_preview1' and item['kind'] == 'function'
                                 for item in rows), f'{relative}: unexpected MPI dependencies')
            print(f'{relative}: WASI and local MPI only')
            continue
        if relative in {'abi/full/check/l2/dynamic.wasm', 'abi/full/transfer/transfer.wasm'}:
            expected = ({'lmx_transfer': ['io']} if relative.endswith('transfer.wasm') else
                        {'lmx_full': ['LZ4_versionNumber', 'ZSTD_versionNumber',
                                      'mz_zip_validate_file_archive', 'sqlite3_libversion_number']})
            for module, functions in expected.items():
                for name in functions:
                    bridge = dict(module=module, name=name, kind='function')
                    require(rows.count(bridge) == 1, f'{relative}: expected {module}.{name}')
                    rows.remove(bridge)
            require(all(item['module'] == 'wasi_snapshot_preview1' for item in rows), relative)
        if relative == 'programs/services/lmx.wasm':
            bridge = dict(module='lmx', name='call', kind='function')
            require(rows.count(bridge) == 1, 'LMX service import')
            rows.remove(bridge)
            require(all(item['module'] == 'wasi_snapshot_preview1' for item in rows), relative)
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
