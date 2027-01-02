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
import sqlite3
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


# These imports belong to the two trusted Commander graphs only. Do not
# expose their process, file or network services to arbitrary WASI modules.
COMMANDER_IMPORTS = {
    'wasi_snapshot_preview1': """
        args_get args_sizes_get environ_get environ_sizes_get clock_time_get
        fd_close fd_fdstat_get fd_fdstat_set_flags fd_filestat_get fd_filestat_set_size
        fd_filestat_set_times fd_pread fd_prestat_get fd_prestat_dir_name fd_read
        fd_readdir fd_seek fd_sync fd_tell fd_write path_create_directory
        path_filestat_get path_filestat_set_times path_link path_open path_readlink
        path_remove_directory path_rename path_symlink path_unlink_file poll_oneoff
        proc_exit sched_yield random_get sock_recv sock_send""",
    'lmx_db': 'request receive interrupted',
    'lmx_net': 'socket address listen name accept close error peercred send recv lookup wait',
    'lmx_transfer': 'io',
    'lmx_posix': 'workdir sys start metadata account utc_offset snapshot',
}
COMMANDER_VIEWS = ('terminal', 'window')


def check_commander_imports(view, rows):
    require(view in COMMANDER_VIEWS, f"Unknown Commander view {view}")
    expected = dict(COMMANDER_IMPORTS)
    expected['lmx_tty'] = 'size poll'
    if view == 'terminal':
        expected['lmx_tty'] += ' raw'
    else:
        expected['commander_gui'] = ('screen close open resize present copy paste cursor capture poll '
                                     'pcm_open pcm_pending pcm_push pcm_close')
    wanted = {(module, name, 'function') for module, names in expected.items() for name in names.split()}
    found = {(item['module'], item['name'], item['kind']) for item in rows}
    require(len(found) == len(rows), f'{view}: duplicate Commander imports')
    require(found == wanted, f'{view}: unexpected imports {sorted(found - wanted)}, '
            f'missing {sorted(wanted - found)}')
    print(f'{view}/lmx.wasm: {len(rows)} Commander imports')


def check_commander_layout(root):
    """Distinguish old panel releases from the two shared Commander programs."""
    if not any((root / name).exists() for name in (*COMMANDER_VIEWS, 'commander', 'programs/commander')):
        require((root / 'lmx.wasm').is_file(), 'missing lmx.wasm')
        return False
    for name in ('lmx.wasm', 'lmx.lmx', 'programs/panels', 'device.mjs', 'files.mjs',
                 'screen.mjs', 'window.py', 'x11.mjs'):
        require(not (root / name).exists(), f'legacy panels in Commander: {name}')
    required = """
        commander.mjs wasi.mjs commander/launch.mjs commander/tty/tty.mjs
        commander/gui/index.mjs commander/gui/display.mjs commander/gui/x11.mjs commander/gui/audio.mjs
        commander/gui/tk.mjs commander/gui/window.py commander/network/network.mjs
        commander/network/tcp.mjs commander/db/index.mjs commander/db/worker.mjs
        commander/posix/index.mjs commander/posix/focus.mjs commander/posix/portable.mjs commander/posix/portable-worker.mjs
        host/x11/lib/xcore.js host/x11/LICENSE host/x11/node_modules/os-homedir/index.js
        licenses/DejaVu.txt LMX-Tool/lmx.mjs LMX-Tool/lmx.lmx LMX-Tool/lmx.wasm
        LMX-Tool/compile.mjs LMX-Tool/rebuild.mjs
    """.split()
    for name in required:
        path = root / name
        require(path.is_file() and path.stat().st_size, f'missing {name}')
    entry = rb'NcDbCommand.app\run()'
    for view in COMMANDER_VIEWS:
        app = root / 'programs/commander' / view
        for path in (root / view / 'lmx.wasm', root / view / 'lmx.lmx', app / 'program.lm2',
                     app / 'recipe.lm2', app / 'modules/db_command.lm2'):
            require(path.is_file() and path.stat().st_size, f'missing {path}')
        require((app / 'program.lm2').read_bytes().strip() == entry, f'{view}: wrong source entry')
        with (root / view / 'lmx.lmx').open('rb') as graph:
            graph.seek(max(0, os.fstat(graph.fileno()).st_size - 256))
            require(graph.read().rstrip().splitlines()[-1:] == [entry], f'{view}: wrong graph entry')
        database = root / view / 'lmx.sqlite'
        require(database.is_file(), f'missing {database}')
        db = sqlite3.connect(database.resolve().as_uri() + '?mode=ro&immutable=1', uri=True)
        try:
            db.execute('PRAGMA trusted_schema=OFF')
            tables = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
            require({'file', 'node', 'method', 'call'} <= tables and
                    db.execute('PRAGMA quick_check(1)').fetchone() == ('ok',), f'{view}: invalid graph database')
        finally:
            db.close()
        recipe = (app / 'recipe.lm2').read_text('utf-8')
        packages = re.search(r'^\s*packages:[ \t]+(.+)$', recipe, re.M)
        require(re.search(r'^\s*start:\s+full\s*$', recipe, re.M) and packages and
                'modules' in packages[1].split(), f'{view}: wrong Commander recipe')
        for package in packages[1].split():
            require(re.fullmatch(r'[\w-]+', package) and any((app / package).glob('*.lm2')),
                    f'{view}: missing package {package}')
    return True


def check_wasi(root):
    # Ask Node to inspect the imports, without instantiating the guest.
    script = """const fs = require('node:fs');
        const mod = new WebAssembly.Module(fs.readFileSync(process.argv[1]));
        console.log(JSON.stringify([WebAssembly.Module.imports(mod), WebAssembly.Module.exports(mod)]));"""
    modules = []
    for path in files(root):
        with path.open('rb') as stream:
            check_portable_file(path.relative_to(root).as_posix(), stream.read(4))
        if path.suffix == '.wasm':
            modules.append(path)
    commander = check_commander_layout(root)
    for path in modules:
        rows, exports = json.loads(subprocess.check_output(['node', '-e', script, path]))
        relative = path.relative_to(root).as_posix()
        if relative in {'terminal/lmx.wasm', 'window/lmx.wasm'}:
            required = {'_start': 'function', 'memory': 'memory', '__stack_pointer': 'global',
                        '__indirect_function_table': 'table'}
            require({item['name']: item['kind'] for item in exports} == required,
                    f'{relative}: unexpected Commander exports')
            check_commander_imports(relative.split('/')[0], rows)
            continue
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
        allowed = {'wasi_snapshot_preview1'} if commander else {'panels', 'wasi_snapshot_preview1'}
        require(names <= allowed,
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
    except (ValueError, OSError, sqlite3.Error, subprocess.CalledProcessError) as exc:
        sys.exit(str(exc))
