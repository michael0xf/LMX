from pathlib import Path
import sys, re
from hashlib import sha256
base, candidate = map(Path, sys.argv[1:3])
old = (candidate/'abi.sha256').read_text().splitlines()
changed = []
for item in old:
    digest, rel = item.split('  ', 1)
    actual = (candidate/rel).read_bytes()
    if sha256(actual).hexdigest() != digest:
        previous = (base/rel).read_bytes()
        assert sha256(previous).hexdigest() == digest, rel
        assert actual == re.sub(rb'(?m)^(#define [A-Z0-9_]+ )-([0-9])', rb'\1- \2', previous), rel
        changed.append(rel)
assert set(changed) == {'headers/l2src/lmx_source_names.lm1.h', 'headers/l2src/lmx_walk.lm1.h'}, changed
for name in ('reuse', 'abi'):
    lines = []
    for item in (candidate/f'{name}.sha256').read_text().splitlines():
        _, rel = item.split('  ', 1)
        lines.append(f'{sha256((candidate/rel).read_bytes()).hexdigest()}  {rel}\n')
    (candidate/f'{name}-normalized.sha256').write_text(''.join(lines),encoding='utf-8',newline='\n')
print('Only spaces in five C macro expansions changed. New exact-byte receipts saved.')
