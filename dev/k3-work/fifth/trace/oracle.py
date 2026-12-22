# oracle.py DUMPS: every record of the two oracles beside the probe's dump of its source; the ones that differ
import io, re, sys
def load(p):
    b = open(p, 'rb').read(); r = {}; i = 0
    while True:
        m = re.compile(rb"== (\d+) (\d+) (\d+)[^\n]*\n").search(b, i)
        if not m: break
        a = m.end(); nb, tb = int(m[2]), int(m[3]); r[int(m[1])] = (b[a:a+nb].decode(), b[a+nb:a+nb+tb].decode()); i = a+nb+tb
    return r
o = {}
for f in ("ORACLE-PATHS-20261222.txt", "ORACLE-OPERATIONS-20261222.txt"):
    o.update(load("dev/k3-actors/fable/" + f))
d = {}
for blk in io.open(sys.argv[1], encoding='utf-8', errors='replace').read().replace('\r\n', '\n').split('\n\n'):
    l = blk.strip('\n').split('\n')
    if l and l[0]: d[l[0]] = '\n'.join(l[1:]).strip()
def same(e, g):
    e, g = e.strip(), g.strip()
    if e == g: return True
    if e.startswith("REFUSED") and g.startswith("REFUSED"):
        ec, ep = e.split()[1:3]; gc, gp = (g.split() + ['?', '?'])[1:3]
        return ec in ("?", gc) and ep in ("?:?", gp)
    return False
bad = [n for n in o if not same(o[n][1], d.get(o[n][0], ''))]
print('oracle records', len(o), 'differ', len(bad))
for n in bad:
    src = io.open(o[n][0], encoding='utf-8', errors='replace').read().strip()
    one = lambda x: ' '.join(s.strip() for s in x.strip().split('\n'))[:150]
    print(n, repr(src[:46]), '\n    want', one(o[n][1]), '\n    got ', one(d.get(o[n][0], '-')))
