# cmp.py MAIN MINE [N...]: the parser-set records whose reading differs between the two dumps (and whether the reference holds main's); with N, their diffs
import sys, io, difflib
def dumps(p):
    out = {}
    for block in io.open(p, encoding='utf-8', errors='replace').read().replace('\r\n', '\n').split('\n\n'):
        lines = block.strip('\n').split('\n')
        if lines and lines[0]:
            out[lines[0]] = '\n'.join(lines[1:]).rstrip('\n')
    return out
a, b = dumps(sys.argv[1]), dumps(sys.argv[2])
data = open('dev/k3-work/fifth/kernel-3/tests/parser-set-reference.txt', 'rb').read(); at = 0; recs = []
while at < len(data):
    e = data.index(b'\n', at); h = data[at:e].split(); p, t = int(h[2]), int(h[3]); s = e + 1
    recs.append((int(h[1]), data[s:s + p].decode(), data[s + p:s + p + t].decode('utf-8', 'replace').rstrip('\n'))); at = s + p + t
print('dumps', len(a), len(b), 'records', len(recs), 'undumped', sum(1 for r in recs if r[1] not in b))
for n, path, tree in recs:
    if a.get(path) != b.get(path) and len(sys.argv) == 3:
        print(n, path, 'ref=mine' if tree == b.get(path) else ('ref=main' if tree == a.get(path) else 'ref=neither'))
    if str(n) in sys.argv[3:]:
        print('=====', n, path)
        print(io.open(path, encoding='utf-8', errors='replace').read()[:400])
        print('\n'.join(difflib.unified_diff(tree.split('\n'), b.get(path, '').split('\n'), 'reference', 'mine', lineterm='', n=2)))
