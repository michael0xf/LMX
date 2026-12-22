"""Replace the tree of one record of a parser-set-reference.txt (usage: record.py REFERENCE NUMBER TREEFILE)."""
import sys
ref, number, tree_file = sys.argv[1], int(sys.argv[2]), sys.argv[3]
new = open(tree_file, 'rb').read().replace(b'\r\n', b'\n')
data = open(ref, 'rb').read()
out = b''
at = 0
while at < len(data):
    end = data.index(b'\n', at)
    head = data[at:end].split()
    n, p, t = int(head[1]), int(head[2]), int(head[3])
    s = end + 1
    path, tree = data[s:s + p], data[s + p:s + p + t]
    if n == number:
        tree = new
        head[3] = str(len(tree)).encode()
    out += b' '.join(head) + b'\n' + path + tree
    at = s + p + t
open(ref, 'wb').write(out)
