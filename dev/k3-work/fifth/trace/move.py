# move.py DUMPS N...: each parser-set record N takes the tree the probe read
import sys
dump = open(sys.argv[1], 'rb').read().replace(b'\r\n', b'\n')
blocks = {b.strip(b'\n').split(b'\n')[0]: b.strip(b'\n').split(b'\n')[1:] for b in dump.split(b'\n\n') if b.strip()}
want = {int(a) for a in sys.argv[2:]}
ref = 'dev/k3-work/fifth/kernel-3/tests/parser-set-reference.txt'
data = open(ref, 'rb').read()
out = b''
at = 0
moved = []
while at < len(data):
    end = data.index(b'\n', at)
    head = data[at:end].split()
    n, p, t = int(head[1]), int(head[2]), int(head[3])
    s = end + 1
    path = data[s:s + p]
    tree = data[s + p:s + p + t]
    if n in want:
        new = b'\n'.join(blocks[path]) + (b'\n' if tree.endswith(b'\n') else b'')
        if new != tree:
            moved.append(n)
            tree = new
            head[3] = str(len(tree)).encode()
    out += b' '.join(head) + b'\n' + path + tree
    at = s + p + t
open(ref, 'wb').write(out)
print('moved', moved)
