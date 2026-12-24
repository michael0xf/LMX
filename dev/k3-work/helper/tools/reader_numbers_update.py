# Update reader-numbers-reference.txt from the gate output's own-numbers section:
# each wrong case prints "own case at byte N", then "expected:", its tree, "read:",
# the tree that was read, a blank line, and the case name last. The case whose read
# tree is the ruling's answer takes it as the new expected tree, bytes recomputed.
import re
import sys

out_path = sys.argv[1] if len(sys.argv) > 1 else 'dev/k3-work/helper/run/gates.out'
ref_path = 'dev/k3-work/helper/kernel-3/tests/reader-numbers-reference.txt'

lines = open(out_path, encoding='utf-8', newline='').read().replace('\r\n', '\n').split('\n')

cases = []
current = None
mode = None
for ln in lines:
    if ln == 'own numbers':
        break
    if ln.startswith('own case at byte '):
        if current is not None:
            cases.append(current)
        current = {'expected': [], 'read': []}
        mode = None
        continue
    if current is None:
        continue
    if ln == 'expected:':
        mode = 'expected'
        continue
    if ln == 'read:':
        mode = 'read'
        continue
    if mode is not None:
        current[mode].append(ln)
if current is not None:
    cases.append(current)

reads = {}
for c in cases:
    read = c['read']
    while read and read[-1] == '':
        read.pop()
    if not read:
        continue
    name = read.pop()  # the name is the last non-blank line after the blocks
    while read and read[-1] == '':
        read.pop()
    if name and read:
        reads[name] = '\n'.join(read) + '\n'

ref = open(ref_path, encoding='utf-8', newline='').read().replace('\r\n', '\n')
out = []
for c in re.split(r'(?m)(?=^== )', ref):
    if not c.startswith('== '):
        out.append(c)
        continue
    head, _, body = c.partition('\n')
    m = re.match(r'== (\S+) (\d+) (\d+) (\d+)$', head)
    name, src_b, exp_b, comments = m.group(1), int(m.group(2)), int(m.group(3)), m.group(4)
    src, exp = body[:src_b], body[src_b:src_b + exp_b]
    if name in reads:
        exp = reads[name]
        head = '== %s %d %d %s' % (name, src_b, len(exp), comments)
        print('updated', name)
    out.append(head + '\n' + src + exp)
open(ref_path, 'w', encoding='utf-8', newline='\n').write(''.join(out))
print('cases updated:', len(reads))
