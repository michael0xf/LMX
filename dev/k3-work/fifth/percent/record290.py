"""Record 290 of a parser-set-reference.txt takes the reading of the probe's dump (usage: record290.py REFERENCE DUMPS)."""
import sys
ref, dumps = sys.argv[1], sys.argv[2]
dump = open(dumps, 'rb').read().replace(b'\r\n', b'\n')
blocks = {b.strip(b'\n').split(b'\n')[0]: b.strip(b'\n').split(b'\n')[1:] for b in dump.split(b'\n\n') if b.strip()}
data = open(ref, 'rb').read()
out = b''
at = 0
while at < len(data):
    end = data.index(b'\n', at)
    head = data[at:end].split()
    number, n, t = int(head[1]), int(head[2]), int(head[3])
    s = end + 1
    path, tree = data[s:s + n], data[s + n:s + n + t]
    if number == 290:
        tree = b'\n'.join(blocks[path]) + (b'\n' if tree.endswith(b'\n') else b'')
        head[3] = str(len(tree)).encode()
    out += b' '.join(head) + b'\n' + path + tree
    at = s + n + t
open(ref, 'wb').write(out)
