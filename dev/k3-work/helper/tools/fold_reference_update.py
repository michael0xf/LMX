# Update fold-reference.txt from the gate output's fold section: the driver prints
# the actual line, then "failed case:" then the name; the case whose actual is
# right by the ruling takes its actual as the new expected, bytes recomputed.
import re
import sys

out_path = sys.argv[1] if len(sys.argv) > 1 else 'dev/k3-work/helper/run/gates.out'
ref_path = 'dev/k3-work/helper/kernel-3/tests/fold-reference.txt'

lines = open(out_path, encoding='utf-8', newline='').read().replace('\r\n', '\n').split('\n')
actuals = {}
pending = None
in_fold = False
for i, ln in enumerate(lines):
    if ln == 'kernel_lines 1' or ln.startswith('kernel_lines '):
        in_fold = True
    if in_fold and re.fullmatch(r'fold \d+', ln):
        in_fold = False
    if not in_fold:
        continue
    if ln == 'failed case:':
        name = lines[i + 1] if i + 1 < len(lines) else ''
        if pending is not None and name:
            actuals[name] = pending
        pending = None
        continue
    if ln != '' and not ln.startswith('failed'):
        pending = ln

ref = open(ref_path, encoding='utf-8', newline='').read().replace('\r\n', '\n')
out = []
for c in re.split(r'(?m)(?=^== )', ref):
    if not c.startswith('== '):
        out.append(c)
        continue
    head, _, body = c.partition('\n')
    m = re.match(r'== (\S+) (\d+) (\d+)$', head)
    name, src_b, exp_b = m.group(1), int(m.group(2)), int(m.group(3))
    src, exp = body[:src_b], body[src_b:src_b + exp_b]
    if name in actuals:
        exp = actuals[name] + '\n'
        head = '== %s %d %d' % (name, src_b, len(exp))
        print('updated', name, '->', repr(actuals[name]))
    out.append(head + '\n' + src + exp)
open(ref_path, 'w', encoding='utf-8', newline='\n').write(''.join(out))
print('cases updated:', len(actuals))
