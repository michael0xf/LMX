# per turn of the loop: inclusive and self instructions and calls of each function, from two callgrind outputs (turns differ by N)
import sys, re, collections

def load(path):
    names = {}
    incl = collections.Counter(); self_ = collections.Counter(); calls = collections.Counter()
    fn = None; callee = None; pending = None
    def resolve(s):
        m = re.match(r'\((\d+)\)\s*(.*)', s)
        if m:
            k, n = m.group(1), m.group(2)
            if n:
                names[k] = n
            return names[k]
        return s
    for line in open(path, errors='replace'):
        line = line.rstrip('\n')
        if line.startswith('fn='):
            fn = resolve(line[3:]); continue
        if line.startswith('cfn='):
            callee = resolve(line[4:]); continue
        if line.startswith('calls='):
            pending = (callee, int(line[6:].split()[0])); continue
        if line and (line[0].isdigit() or line[0] in '+-*'):
            parts = line.split()
            cost = int(parts[1]) if len(parts) > 1 else 0
            if pending:
                name, n = pending; pending = None
                base = name.split("'")[0]
                calls[base] += n
                if "'" not in name:
                    incl[base] += cost
            else:
                self_[fn.split("'")[0]] += cost
    return incl, self_, calls

a = load(sys.argv[1]); b = load(sys.argv[2]); turns = float(sys.argv[3])
def short(n):
    n = re.sub(r'_[0-9a-f]{12,}$', '', n)
    return n[2:] if n.startswith('l_') else n
total = sum(b[1].values()) - sum(a[1].values())
print('per turn: %.0f instructions' % (total / turns))
rows = []
for n in set(b[0]) | set(b[1]):
    i = (b[0][n] - a[0][n]) / turns; s = (b[1][n] - a[1][n]) / turns; c = (b[2][n] - a[2][n]) / turns
    rows.append((i, s, c, n))
rows.sort(reverse=True)
print('--- inclusive (a recursion counted once)')
for i, s, c, n in rows[:int(sys.argv[4])]:
    print('%9.0f incl %8.0f self %8.1f calls  %s' % (i, s, c, short(n)))
print('--- self')
for i, s, c, n in sorted(rows, key=lambda r: -r[1])[:int(sys.argv[4])]:
    print('%9.0f self %9.1f calls  %s' % (s, c, short(n)))
