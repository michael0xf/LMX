# per turn: who calls the named functions, how often and at what inclusive cost (arcs of two callgrind outputs, subtracted)
import sys, re, collections
def load(path):
    names = {}; arcs = collections.Counter(); cost = collections.Counter(); fn = None; callee = None; pending = None
    def resolve(s):
        m = re.match(r'\((\d+)\)\s*(.*)', s)
        if m:
            if m.group(2): names[m.group(1)] = m.group(2)
            return names[m.group(1)]
        return s
    for line in open(path, errors='replace'):
        line = line.rstrip('\n')
        if line.startswith('fn='): fn = resolve(line[3:]); continue
        if line.startswith('cfn='): callee = resolve(line[4:]); continue
        if line.startswith('calls='): pending = (callee, int(line[6:].split()[0])); continue
        if line and (line[0].isdigit() or line[0] in '+-*') and pending:
            name, n = pending; pending = None
            key = (fn.split("'")[0], name.split("'")[0])
            arcs[key] += n; cost[key] += int(line.split()[1])
    return arcs, cost
a = load(sys.argv[1]); b = load(sys.argv[2]); turns = float(sys.argv[3])
def short(n):
    n = re.sub(r'_[0-9a-f]{12,}$', '', n)
    return n[2:] if n.startswith('l_') else n
for want in sys.argv[4:]:
    rows = []
    for k in set(b[0]):
        if short(k[1]) == want:
            c = (b[0][k] - a[0][k]) / turns
            if c >= 0.5:
                rows.append((c, (b[1][k] - a[1][k]) / turns, short(k[0])))
    rows.sort(reverse=True)
    print('== %s' % want)
    for c, i, caller in rows[:10]:
        print('   %7.1f calls %8.0f  from %s' % (c, i, caller))
