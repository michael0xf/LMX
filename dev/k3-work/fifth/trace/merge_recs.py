"""merge_recs.py BASE MINE THEIRS OUT: three-way merge of a file of records `== name source-bytes tree-bytes ...`; my changes and additions go on top of theirs."""
import sys


def recs(path):
    d = open(path, 'rb').read()
    at, out, order = 0, {}, []
    while at < len(d):
        e = d.index(b'\n', at)
        if d[at:at + 3] != b'== ':
            at = e + 1
            continue
        h = d[at:e].split()
        end = e + 1 + int(h[2]) + int(h[3])
        out[h[1]] = d[at:end]
        order.append(h[1])
        at = end
    return out, order, d


base, _, _ = recs(sys.argv[1])
mine, morder, _ = recs(sys.argv[2])
theirs, torder, raw = recs(sys.argv[3])
head = raw[:raw.index(theirs[torder[0]])]
for k in morder:
    if base.get(k) == mine[k]:
        continue
    if k in theirs and theirs[k] != base.get(k) and theirs[k] != mine[k]:
        print('BOTH CHANGED', k.decode())
    if k not in theirs:
        torder.append(k)
    theirs[k] = mine[k]
    print('mine', k.decode())
open(sys.argv[4], 'wb').write(head + b''.join(theirs[k] if theirs[k].endswith(b'\n') else theirs[k] + b'\n' for k in torder))
