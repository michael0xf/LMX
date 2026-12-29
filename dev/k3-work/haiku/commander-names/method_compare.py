# method_compare.py BEFORE_C AFTER_C (haiku, 28 December 2026): the C of two translations, block by block. A block starts at a line `/*@ KIND NAME...`
# and lasts to the next such line. Reports per kind: blocks, blocks that differ, and the first names that differ. Definitions are the methods.
import re
import sys

MARK = re.compile(r'^/\*@ (\w+)(?: (\S+))?')


def blocks(path):
    with open(path, 'rb') as f:
        lines = f.read().decode('utf-8', 'surrogateescape').split('\n')
    out = {}
    key = None
    count = 0
    for ln in lines:
        m = MARK.match(ln)
        if m:
            count += 1
            key = (m.group(1), m.group(2) or '')
            if key in out:
                key = (key[0], key[1] + '#%d' % count)
            out[key] = []
        elif key is not None:
            out[key].append(ln)
    return {k: '\n'.join(v) for k, v in out.items()}


a = blocks(sys.argv[1])
b = blocks(sys.argv[2])
kinds = {}
for k in sorted(set(a) | set(b)):
    row = kinds.setdefault(k[0], [0, 0, []])
    row[0] += 1
    if a.get(k) != b.get(k):
        row[1] += 1
        if len(row[2]) < 12:
            row[2].append(k[1] if k in a and k in b else k[1] + (' (only in one)'))
for kind in sorted(kinds):
    n, d, ex = kinds[kind]
    print('%-12s blocks %5d differing %4d  %s' % (kind, n, d, ' '.join(ex)))
defs = kinds.get('definition', [0, 0, []])
print('methods (definition blocks) equal: %s' % ('yes' if defs[0] and defs[1] == 0 else 'NO'))
