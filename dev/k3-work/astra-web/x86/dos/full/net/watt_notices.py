"""Retain the copyright blocks in the sources selected by the Watt-32 build."""
from pathlib import Path
import re
import sys


def main():
    root = Path.cwd().parent
    blocks = {}
    files = {Path('copyrigh.h'), Path('zlib.h')}
    deps = Path(sys.argv[1]).read_text(encoding='ascii').replace('\\\n', ' ')
    for line in deps.splitlines():
        if ':' in line:
            files.update(Path(name) for name in line.split(':', 1)[1].split())
    match = re.compile(r'copyright|redistribution|permission to|public domain|all rights reserved', re.I)
    for file in sorted(files):
        name = file.resolve().relative_to(root).as_posix()
        if name in ('src/tftp.c', 'src/tftp.h', 'inc/netinet/ipv6.h'):
            raise SystemExit('Review new Watt-32 dependency ' + name)
        text = file.read_bytes()
        try:
            text = text.decode('utf-8')
        except UnicodeDecodeError:
            text = text.decode('latin-1')
        for comment in re.findall(r'/\*.*?\*/', text, re.S):
            if match.search(comment):
                blocks.setdefault(comment, []).append(name)
    if not any('Gisle Vanem' in block for block in blocks):
        raise SystemExit('Missing Watt-32 notices')
    print('This product includes software developed by Gisle Vanem, Bergen, Norway.')
    print(Path('../inc/copying.bsd').read_text())
    for block, names in blocks.items():
        print(', '.join(names))
        print(block)
        print()


if __name__ == '__main__':
    main()
