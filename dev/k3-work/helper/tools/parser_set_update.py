# Update parser-set-reference.txt from the gate output's parser-set section: each
# wrong case prints its expected tree, "read:", the tree that was read, a blank
# line, and then the path and the record number last. The case whose read tree is
# the ruling's answer takes it as the new expected tree, bytes recomputed. Keyed by
# (path, record): the same file appears once per parse phase.
import re
import sys

out_path = sys.argv[1] if len(sys.argv) > 1 else 'dev/k3-work/helper/run/gates.out'
ref_path = 'dev/k3-work/helper/kernel-3/tests/parser-set-reference.txt'

lines = open(out_path, encoding='utf-8', newline='').read().replace('\r\n', '\n').split('\n')

reads = {}
pending = None
mode = None
for ln in lines:
    if ln == 'stream':
        break
    m = re.fullmatch(r'(\S+) (\d+)', ln)
    if m and (m.group(1).endswith('.lmx') or m.group(1).endswith('.lm2')):
        if pending:
            blk = list(pending)
            while blk and blk[-1] == '':
                blk.pop()
            if blk:
                reads[(m.group(1), m.group(2))] = '\n'.join(blk) + '\n'
        pending = None
        mode = None
        continue
    if ln == 'expected:':
        mode = 'expected'
        pending = []
        continue
    if ln == 'read:':
        mode = 'read'
        pending = []
        continue
    if mode == 'read' and pending is not None:
        pending.append(ln)

ref = open(ref_path, encoding='utf-8', newline='').read().replace('\r\n', '\n')
out = []
for c in re.split(r'(?m)(?=^== )', ref):
    if not c.startswith('== '):
        out.append(c)
        continue
    head, _, body = c.partition('\n')
    m = re.match(r'== (\d+) (\d+) (\d+) (.*)$', head)
    if not m:
        out.append(c)
        continue
    record, path_b, exp_b, rest = m.group(1), int(m.group(2)), int(m.group(3)), m.group(4)
    path = body[:path_b]
    exp = body[path_b:path_b + exp_b]
    key = (path, record)
    if key in reads:
        exp = reads[key]
        head = '== %s %d %d %s' % (record, path_b, len(exp), rest)
        print('updated', path, record)
    out.append(head + '\n' + path + exp)
open(ref_path, 'w', encoding='utf-8', newline='\n').write(''.join(out))
print('cases updated:', len(reads))
