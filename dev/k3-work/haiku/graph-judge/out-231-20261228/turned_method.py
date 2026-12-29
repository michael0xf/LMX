# turned_method.py BASE_C NEW_C (haiku, 28 December 2026; read only): for one turned row. The start call of the program (`turns = l_Stub_again_turn_HASH(OPERAND, thread);`)
# in both products, the names in its operand (text order), and the methods tagged `graph` reached from the operand by calls (depth first, first visit order).
import re
import sys

MARK = re.compile(r'^/\*@ definition (l_[A-Za-z0-9_]+)(?: (\w+))?\*/')
CALL = re.compile(r'\b(l_[A-Za-z0-9_]+)\s*\(')
START = re.compile(r'turns = (l_Stub_again_turn_[0-9a-f]+)\(')


def parse(path):
    with open(path, 'rb') as f:
        lines = f.read().decode('utf-8', 'surrogateescape').split('\n')
    defs = {}
    cur = None
    start = None
    for ln in lines:
        m = MARK.match(ln)
        if m:
            cur = m.group(1)
            defs[cur] = {'tag': m.group(2) or '', 'body': []}
            continue
        if ln.startswith('/*@ '):
            cur = None
            continue
        s = START.search(ln)
        if s and start is None:
            start = (s.group(1), ln)
        if cur is not None:
            defs[cur]['body'].append(ln)
    for k in defs:
        defs[k]['body'] = '\n'.join(defs[k]['body'])
    return defs, start


def reach(defs, names, seen, order):
    for n in names:
        if n in seen:
            continue
        seen.add(n)
        if n in defs:
            if defs[n]['tag'] == 'graph':
                order.append(n)
            reach(defs, CALL.findall(defs[n]['body']), seen, order)


for label, path in (('base', sys.argv[1]), ('new', sys.argv[2])):
    defs, start = parse(path)
    if start is None:
        print('%s: no start call found' % label)
        continue
    stub, line = start
    operand_names = [n for n in CALL.findall(line) if n != stub]
    uniq = []
    for n in operand_names:
        if n not in uniq:
            uniq.append(n)
    print('%s: start call %s; operand calls (text order): %s' % (label, stub.replace('l_Stub_again_turn_', 'Stub_again_turn_'), ' '.join(x for x in uniq)[:300] or 'none'))
    order = []
    reach(defs, [n for n in CALL.findall(line) if n != stub], set(), order)
    print('%s: graph-tagged methods reached from the start call (first visit order): %d' % (label, len(order)))
    for n in order[:8]:
        print('    %s' % n)
