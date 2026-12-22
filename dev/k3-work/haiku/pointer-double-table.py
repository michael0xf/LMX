# dev/k3-work/haiku/pointer-double-table.py (haiku, 22 December 2026): the table of the pointer matrix and the double matrix
# on the tree of main d01827c1a, from the results file of the run (copied into the scratch folder first).
#   python -I -B pointer-double-table.py <results.psv> <manifest cells.psv> <out.md>
import io
import sys

res_path, man_path, out_path = sys.argv[1], sys.argv[2], sys.argv[3]
res = {}
for line in io.open(res_path, encoding='utf-8', errors='replace').read().split('\n'):
    parts = line.split('|', 3)
    if len(parts) == 4:
        res[(parts[0], parts[1])] = (parts[2], parts[3])
man = [l.split('|') for l in io.open(man_path, encoding='utf-8').read().split('\n')[1:] if l.strip()]
rows_p, rows_d = [], []
cols_p = ['V', 'I', 'Q', 'A']
cols_d = ['L', 'V', 'I', 'F', 'C']
seen = []
for m in man:
    if len(m) < 5:
        continue
    row, col = m[0], m[1]
    if row not in seen:
        seen.append(row)
counts = {'OK': 0, 'NA': 0, 'REFUSED-11': 0, 'REFUSED-15': 0, 'NOVALUE': 0, 'other': 0}
out = ['# The pointer matrix and the double matrix on main d01827c1a (haiku, 22 December 2026)', '',
       'One run of the cells, one translation at a time, with the shared tool (tool COMMIT 4bd35dad2) on a tree from main d01827c1a. A cell is OK when its program prints the value 6 (every check inside it holds, or it prints the number of the row that fails). NA: not allowed by the books in that column.', '',
       '## The pointer matrix (rows of pointer forms, columns of the kind of the pointer\'s place)', '',
       '| form | V (local) | I (formal) | Q (graph field, holder with a method) | A (array element) |', '|---|---|---|---|---|']
def verdict(row, col):
    v = res.get((row, col))
    if v is None:
        return 'not run'
    key = v[0] if v[0] in counts else 'other'
    counts[key] += 1
    return v[0] if v[0] in ('OK', 'NA') else '%s: %s' % (v[0], v[1][:110])
prow = [r for r in seen if r.startswith('p.')]
drow = [r for r in seen if r.startswith('d.')]
for r in prow:
    out.append('| %s | %s |' % (r, ' | '.join(verdict(r, c) for c in cols_p)))
out += ['', '## The double matrix (rows of double forms, columns of the operand)', '',
        '| form | L (literal) | V (local) | I (formal) | F (graph field) | C (call) |', '|---|---|---|---|---|---|']
for r in drow:
    out.append('| %s | %s |' % (r, ' | '.join(verdict(r, c) for c in cols_d)))
out += ['', 'Counts of the cells: ' + ', '.join('%s %d' % (k, v) for k, v in counts.items()), '',
        'The refusals (exit 11 and exit 15) name the form the translator does not write yet; the timeout (exit 124) is recorded as NOVALUE until its rerun is in the results.']
io.open(out_path, 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
print('written', out_path, counts)
