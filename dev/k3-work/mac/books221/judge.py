# CHECKS-221.tsv from the answers of run.sh: judge.py <out.tsv> <answers.tsv>... . The answers before are those of 219 (CHECKS-219.tsv) where the program was
# repeated there, else those of 218 (STATEMENTS.tsv, OPERATORS-218.tsv). The verdict of a program whose two answers did not change is the one before; a changed
# or a new one is read against `expected`; what a machine cannot decide (a refusal whose words changed) is marked `?` and read by hand.
import csv, io, re, sys
B = 'dev/k3-work/astra-web/books/'
def table(name):
    with open(B + name, encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
before = {}
for name in ('STATEMENTS.tsv', 'OPERATORS-218.tsv'):
    for r in table(name):
        if r['program'] != '-':
            before[r['program']] = dict(table=name, expected=r['expected'], verdict=r['verdict'], on='218', translator=r['translator'], interpreter=r['interpreter'])
for r in table('CHECKS-219.tsv'):
    before[r['program']].update(verdict=r['verdict_219'], on='219', translator=r['translator'], interpreter=r['interpreter'], expected=r['expected'])
# the author's word of 26 December «all cells»
before['g0596/01b.lm2']['expected'] = '3'
before['g0690/01a.lm2']['expected'] = '2'
def norm(t):
    for tail in (' L1Unit prints', ' every method is walked', ' · Tool L1Unit'):
        t = t.split(tail)[0]
    return re.sub(r'\s+', ' ', t).strip()
def same(a, b):
    a, b = norm(a), norm(b)
    n = min(len(a), len(b))
    # the tables cut an answer at 210 signs and may drop the common end of a refusal
    return a == b or (n >= 60 and a[:n] == b[:n]) or (n >= 20 and (a.startswith(b) or b.startswith(a)))
UNWRITTEN = re.compile(r'not written|not interpreted|is not yet|not yet|не написан')
def judge(expected, t, i):
    if re.fullmatch(r'-?\d+', expected):
        hit = [x == expected or x.startswith(expected + ' ') and not UNWRITTEN.search(x) for x in (norm(t), norm(i))]
        if all(hit):
            return 'так'
    if UNWRITTEN.search(t) or UNWRITTEN.search(i):
        return 'не написано'
    if expected.startswith('отказ'):
        return '?'
    return 'иначе' if re.fullmatch(r'-?\d+', expected) else '?'
now = {}
for name in sys.argv[2:]:
    with open(name, encoding='utf-8') as f:
        for line in f.read().split('\n'):
            p = line.split('\t')
            if len(p) >= 3:
                now[p[0]] = (p[1], p[2])
missing = sorted(set(before) - set(now))
out = io.StringIO()
out.write('program\ttable\texpected\tbefore_on\tverdict_before\tverdict_221\tchanged\ttranslator\tinterpreter\n')
count = {}
for name in sorted(now):
    b = before[name]
    t, i = now[name]
    unchanged = same(t, b['translator']) and same(i, b['interpreter'])
    v = b['verdict'] if unchanged else judge(b['expected'], t, i)
    count[v] = count.get(v, 0) + 1
    out.write('\t'.join([name, b['table'], b['expected'], b['on'], b['verdict'], v, '-' if unchanged else 'changed', t, i]) + '\n')
open(sys.argv[1], 'w', encoding='utf-8', newline='').write(out.getvalue())
print('programs', len(now), count, 'not answered', len(missing), missing[:5])
rows = [r.split('\t') for r in out.getvalue().split('\n')[1:] if r]
lost = [r for r in rows if r[4] == 'так' and r[5] != 'так']
print('right before and not now:', len(lost))
for r in lost:
    b = before[r[0]]
    print(r[0], '| expected', r[2][:40], '| on', r[3], '| was', norm(b['translator'])[:60], '/', norm(b['interpreter'])[:60], '| now', norm(r[7])[:90], '/', norm(r[8])[:90], '|', r[5])
