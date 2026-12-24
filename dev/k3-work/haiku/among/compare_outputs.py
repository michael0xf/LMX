# compare_outputs.py (haiku, 24 December 2026): compares, case by case, two output folders of the same acceptance driver (one per tool): the result line, the
# files of product/ (their names and bytes: the translation of the case), and the tool's stdout and stderr. Writes a TSV. Read only.
#   python3 -I -B compare_outputs.py <base out folder> <variant out folder> <report.tsv>
import hashlib
import os
import sys

A, B, REPORT = sys.argv[1], sys.argv[2], sys.argv[3]


def digest(path):
    with open(path, 'rb') as h:
        return hashlib.sha256(h.read()).hexdigest()


def files_of(root):
    out = {}
    if not os.path.isdir(root):
        return out
    for dp, dn, fn in os.walk(root):
        for f in fn:
            p = os.path.join(dp, f)
            out[os.path.relpath(p, root).replace('\\', '/')] = digest(p)
    return out


def result_of(case_dir):
    p = os.path.join(case_dir, 'result.tsv')
    if not os.path.isfile(p):
        return 'no result.tsv'
    with open(p, encoding='utf-8', errors='replace') as f:
        return f.read().strip()


def same_file(a, b, name):
    pa, pb = os.path.join(a, name), os.path.join(b, name)
    if not (os.path.isfile(pa) and os.path.isfile(pb)):
        return 'absent' if not (os.path.isfile(pa) or os.path.isfile(pb)) else 'one side only'
    return 'same' if digest(pa) == digest(pb) else 'different'


cases = sorted(d for d in os.listdir(A) if os.path.isdir(os.path.join(A, d)) and os.path.isdir(os.path.join(B, d)))
rows = []
counts = {'same': 0, 'different': 0}
for c in cases:
    ca, cb = os.path.join(A, c), os.path.join(B, c)
    ra, rb = result_of(ca), result_of(cb)
    pa, pb = files_of(os.path.join(ca, 'product')), files_of(os.path.join(cb, 'product'))
    names = sorted(set(pa) | set(pb))
    diff = [n for n in names if pa.get(n) != pb.get(n)]
    result_same = ra == rb
    status = 'same' if (result_same and not diff) else 'different'
    counts[status] += 1
    rows.append((c, status, ra.split('\t')[-1][:60], rb.split('\t')[-1][:60], str(len(names)), ';'.join(diff) or '-',
                 same_file(ca, cb, 'tool.out'), same_file(ca, cb, 'tool.err')))
with open(REPORT, 'w', encoding='utf-8', newline='\n') as f:
    f.write('case\tstatus\tresult base\tresult variant\tproduct files\tproduct files that differ\ttool.out\ttool.err\n')
    for r in rows:
        f.write('\t'.join(r) + '\n')
print('cases compared: %d; same: %d; different: %d' % (len(cases), counts['same'], counts['different']))
for r in rows:
    if r[1] != 'same':
        print('  ' + ' | '.join(r[:6]))
