"""Build the common Full clients plus an offline verifier for NT 4.0."""
import json
from pathlib import Path
import shutil
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[5]
sys.path.insert(0, str(ROOT/'tools/full'))
from identifiers import exact

CC = 'i686-w64-mingw32-gcc-posix'
FLAGS = ['-march=i686', '-static-libgcc', '-s',
         '-Wl,--major-os-version,4,--minor-os-version,0,--major-subsystem-version,4,'
         '--minor-subsystem-version,0,--no-insert-timestamp']


def literal(text):
    return '"' + ''.join('\\%03o' % byte for byte in text.encode('utf-8')) + '"'


def build(fixture, work):
    subprocess.run([sys.executable, '-B', ROOT/'tools/full/calls/check.py', fixture/'full',
                    work, '--target', 'windows-nt4-x86', '--build-only',
                    '--cc', ' '.join([CC, *FLAGS])], check=True)
    tests = json.loads((work/'build.json').read_bytes())['tests']
    exact([name for name, _ in tests], 'NT4 guest calls')
    rows = []
    for name, expected in tests:
        if '\0' in expected or len(expected.encode('utf-8')) >= 2048:
            raise ValueError(f'Unsupported output for {name}')
        rows.append('    {' + literal(name) + ',' + literal(expected) + '},\n')
    (work/'expected.h').write_text(
        'static const struct { const char *name, *output; } tests[] = {\n' +
        ''.join(rows) + '};\n', encoding='ascii')
    subprocess.run([CC, *FLAGS, '-Os', '-std=gnu99', '-I', work, HERE/'verify.c',
                    '-o', fixture/'verify.exe'], check=True)
    shutil.copyfile(work/'calls.exe', fixture/'calls.exe')
    shutil.copyfile(work/'build.json', fixture/'calls.json')


if __name__ == '__main__':
    build(*[Path(arg).resolve() for arg in sys.argv[1:]])
