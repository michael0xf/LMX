"""Repeat selected 23 December observations with a prebuilt tool, on Linux.

Run from the repository root. All experiments use private temporary files.
The recorded exit codes describe the old build, not a test oracle.
"""
import argparse
import ctypes
import hashlib
import json
import os
from pathlib import Path
import select
import struct
import subprocess
import tempfile
import time


ROOT = Path.cwd()
PREPARE = ROOT / 'tools/lmx_dev/prepare_case.sh'
DATA = json.loads(Path(__file__).with_name('results.json').read_text(encoding='utf-8'))


def prepare(kernel, folder, name):
    src = folder / 'sources'
    if name in DATA['probes']:
        source = folder / (name + '.lm2')
        source.write_text(DATA['probes'][name]['source'], encoding='utf-8')
        entry = r'Probe\run'
    else:
        source = kernel / 'tests/places_graph.lm2'
        entry = r'PlacesGraphCheck\run'
    subprocess.run(['sh', PREPARE, kernel, src, source, entry], check=True)
    (folder / 'product').mkdir()
    return src


def run(args, folder):
    return subprocess.run(args, cwd=folder, timeout=150).returncode


def native(folder):
    out = folder / 'product'
    # Use the target row of the product, including the project's fallback.
    cc = run(['bash', '-ec', r'''
        . "$1/tools/lmx_dev/target_row.sh"
        lmx_target product/lmx.build ""
        gcc $CFLAGS -O0 -o product/lmx product/lmx.c $LIBS
    ''', 'compile', ROOT], folder)
    return cc, None if cc else run([out / 'lmx'], folder)


def runtime(folder):
    binary = folder / 'product/lmx'
    text = binary.with_suffix('.lmx')
    start = binary.read_bytes()
    raw = text.read_bytes()
    item = b'    x:\n        x :int 3\n'
    if raw.count(item) != 1:
        raise ValueError('places_graph source changed')
    exits = []
    for contents in (raw, raw.replace(item, item[:-2] + b'8\n'), raw, None, raw):
        if contents is None:
            text.unlink()
        else:
            text.write_bytes(contents)
        exits.append(run([binary], folder))
    if start != binary.read_bytes():
        raise ValueError('product binary changed')
    return exits


def reopen(command, folder, src, variant, how):
    """Observe the tool's own file events without changing the executable."""
    program = src / 'program.lm2'
    if variant == 'short':
        (src / 'recipe.lm2').write_text('recipe:\n    product: "lmx.c"\n    checks:\n')
        program.write_bytes((src / 'test/places_graph.lm2').read_bytes() + b'\n' + program.read_bytes())
    fresh = folder / 'fresh'
    fresh.write_bytes(b'ExtraForSecondRead:\n    z :int 9\n' + program.read_bytes())
    libc = ctypes.CDLL(None, use_errno=True)
    fd = libc.inotify_init1(os.O_NONBLOCK | os.O_CLOEXEC)
    if fd < 0:
        raise OSError(ctypes.get_errno(), 'inotify_init1')
    events = []
    try:
        # IN_OPEN and IN_CLOSE_NOWRITE on the folder survive the file replacement.
        if libc.inotify_add_watch(fd, bytes(src), 0x20 | 0x10) < 0:
            raise OSError(ctypes.get_errno(), 'inotify_add_watch')
        deadline = time.monotonic() + 150
        with subprocess.Popen(command, cwd=folder) as child:
            try:
                while child.poll() is None or select.select([fd], [], [], 0)[0]:
                    if time.monotonic() > deadline:
                        raise TimeoutError('translation')
                    if not select.select([fd], [], [], 0.1)[0]:
                        continue
                    buf = os.read(fd, 65536)
                    pos = 0
                    while pos < len(buf):
                        _, mask, _, size = struct.unpack_from('iIII', buf, pos)
                        pos += 16
                        file = buf[pos:pos+size].split(b'\0')[0]
                        pos += size
                        if file != b'program.lm2':
                            continue
                        events.append('open' if mask == 0x20 else 'closed')
                        if events == ['open', 'closed']:
                            if how == 'plus':
                                fresh.replace(program)
                            if how == 'absent':
                                program.unlink()
            finally:
                if child.poll() is None:
                    child.kill()
    finally:
        os.close(fd)
    product = folder / 'product'
    print(variant, how, 'events', events, 'tool', child.returncode)
    if child.returncode == 0:
        c = (product / 'lmx.c').read_bytes().splitlines(keepends=True)
        print('header', b''.join(c[:2]).decode().strip())
        print('graph', hashlib.sha256((product / 'lmx.lmx').read_bytes()).hexdigest())
        print('C after two lines', hashlib.sha256(b''.join(c[2:])).hexdigest())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--tool', required=True, type=Path)
    parser.add_argument('--kernel', type=Path, default=Path('lmx-dev/kernel-3'))
    parser.add_argument('cases', nargs='+', choices=sorted(DATA['probes']) + ['runtime', 'read', 'short'])
    args = parser.parse_args()
    for name in args.cases:
        watched = name in ('read', 'short')
        for how in (['same', 'plus', 'absent'] if watched else ['same']):
            with tempfile.TemporaryDirectory(prefix='astra23-') as tmp:
                folder = Path(tmp).resolve()
                src = prepare(args.kernel.resolve(), folder, name)
                command = [args.tool.resolve(), src / 'recipe.lm2', src, src / 'program.lm2', folder / 'product']
                if watched:
                    reopen(command, folder, src, name, how)
                    continue
                status = run(command, folder)
                cc, program = native(folder) if status == 0 else (None, None)
                print(name, 'tool', status, 'gcc', cc, 'program', program, flush=True)
                if name == 'runtime' and cc == 0:
                    print('unchanged binary', runtime(folder))


if __name__ == '__main__':
    main()
