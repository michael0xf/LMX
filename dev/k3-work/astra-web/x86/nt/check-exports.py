"""Compare named PE imports against the DLLs from the guest installation."""
import os
from pathlib import Path
import re
import subprocess
import sys


def dump(file):
    return subprocess.check_output([os.getenv('OBJDUMP', 'objdump'), '-p', file],
                                   text=True, errors='replace', env=dict(os.environ, LC_ALL='C'))


def main(folder, programs):
    dlls = {p.name.lower(): p for p in Path(folder).iterdir() if p.is_file()}
    for program in programs:
        image = Path(program)
        if image.suffix.lower() == '.dll':
            key = image.name.lower()
            if key in dlls:
                sys.exit('Ambiguous local DLL: ' + key)
            dlls[key] = image
    symbols = {}
    errors = []
    for program in programs:
        count = 0
        dll = None
        for line in dump(program).splitlines():
            if 'DLL Name:' in line:
                dll = line.split()[-1].lower()
                if dll not in dlls:
                    sys.exit('Missing guest library: ' + dll)
                if dll not in symbols:
                    symbols[dll] = set(re.findall(r'^\s*\[\s*\d+\]\s+(\S+)$',
                                                  dump(dlls[dll]), re.M))
            elif not line.strip():
                dll = None
            elif dll and re.match(r'^\s*[0-9a-f]+\s+', line):
                count += 1
                name = line.split()[-1]
                if name not in symbols[dll]:
                    errors.append(f'{program}: {dll} {name}')
        if not count:
            sys.exit(f'No imports parsed for {program}')
        print(f'{program}: {count} imports checked')
    if errors:
        sys.exit('\n'.join(errors))


if __name__ == '__main__':
    if len(sys.argv) < 3:
        sys.exit('usage: check-exports.py GUEST_DLL_DIRECTORY EXE ...')
    main(sys.argv[1], sys.argv[2:])
