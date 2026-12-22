# changed.py MAIN MINE [list]: for each record read differently: source, reference, main's reading, mine; with `list`, the numbers only
import io, sys
def dumps(p):
    out = {}
    for b in io.open(p, encoding='utf-8', errors='replace').read().replace('\r\n', '\n').split('\n\n'):
        l = b.strip('\n').split('\n')
        if l and l[0]: out[l[0]] = '\n'.join(l[1:]).rstrip('\n')
    return out
a, b = dumps(sys.argv[1]), dumps(sys.argv[2])
data = open('dev/k3-work/fifth/kernel-3/tests/parser-set-reference.txt', 'rb').read(); at = 0; numbers = []
while at < len(data):
    e = data.index(b'\n', at); h = data[at:e].split(); pl, t = int(h[2]), int(h[3]); s = e + 1
    path = data[s:s + pl].decode(); tree = data[s + pl:s + pl + t].decode('utf-8', 'replace'); at = s + pl + t
    if a.get(path) != b.get(path):
        numbers.append(int(h[1]))
        if len(sys.argv) == 3:
            src = io.open(path, encoding='utf-8', errors='replace').read().strip()
            one = lambda x: ' | '.join(l.strip() for l in (x or '').split('\n'))[:120]
            print(int(h[1]), repr(src[:40]), '\n    now :', one(b.get(path)))
if len(sys.argv) > 3:
    print(*numbers)
