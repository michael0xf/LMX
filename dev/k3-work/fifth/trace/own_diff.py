# own_diff.py RUN.OUT [apply]: the reader-own records whose tree a reader_check run read differently: shown, and with apply taken from the run
import sys, difflib, re
out = open(sys.argv[1], 'rb').read().replace(b'\r\n', b'\n').decode('utf-8', 'replace')
pairs = []
for chunk in out.split('expected:\n')[1:]:
    exp, rest = chunk.split('\nread:\n', 1)
    lines = rest.split('\n')
    got = [lines[0]]
    for l in lines[1:]:
        if re.match(r'^ +(structure|atom|frame|Square|MIX|comment|PositionalSkip)', l):
            got.append(l)
        else:
            break
    pairs.append((exp.rstrip('\n'), '\n'.join(got).rstrip('\n')))
ref = 'dev/k3-work/fifth/kernel-3/tests/reader-own-reference.txt'
data = open(ref, 'rb').read()
at = 0
result = b''
changed = []
while at < len(data):
    end = data.index(b'\n', at)
    h = data[at:end].split()
    s, t = int(h[2]), int(h[3])
    src = data[end + 1:end + 1 + s]
    tree = data[end + 1 + s:end + 1 + s + t]
    for exp, got in pairs:
        if tree.decode().rstrip('\n') == exp:
            changed.append(h[1].decode())
            print('=====', h[1].decode(), repr(src.decode()))
            print('\n'.join(difflib.unified_diff(exp.split('\n'), got.split('\n'), lineterm='', n=1)))
            if 'apply' in sys.argv[2:]:
                tree = got.encode() + (b'\n' if tree.endswith(b'\n') else b'')
                h[3] = str(len(tree)).encode()
            break
    result += b' '.join(h) + b'\n' + src + tree
    at = end + 1 + s + t
if 'apply' in sys.argv[2:]:
    open(ref, 'wb').write(result)
print(len(pairs), 'pairs;', changed)
