"""Extend the inventory from current acceptance sources, retaining the original paths."""
from pathlib import Path
import re
import sys

cases, roots = map(Path, sys.argv[1:])
original = roots.read_text()
print(original, end='' if original.endswith('\n') else '\n')
seen = {line.split('\t')[1] for line in original.splitlines() if '\t' in line}
for row in cases.read_text().splitlines():
    if not row or row.startswith('#'):
        continue
    name, src, entry, expected, *_ = row.split('\t')
    path = (Path('lmx-dev/kernel-3/tests') / src).resolve().relative_to(Path.cwd())
    if not path.is_file():
        raise SystemExit(f'missing source {path} for {name}')
    if str(path) in seen or not path.is_relative_to('lmx-dev/kernel-3'):
        continue
    lines = [i for i, line in enumerate(path.read_text().splitlines(), 1)
             if re.match(r'^ +sys\.endturn\(\)', line)]
    if lines:
        print(path.parent, path, lines[0], len(lines), 'table', name, sep='\t')
        seen.add(str(path))
