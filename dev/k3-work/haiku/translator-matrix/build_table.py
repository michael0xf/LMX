# dev/k3-work/haiku/translator-matrix/build_table.py (haiku, 22 December 2026): the table of the translator matrix from the
# results of run_cells.sh. Usage: python -I -B build_table.py <results.psv> <cells.psv> <out.md>
# Verdicts: OK (translated, the value printed is the expected one), WRONG (translated, another value), REFUSED-15 (the tool
# refuses with its exit 15: a form this kernel does not translate), REFUSED-<n> (another refusal), TCC, NOVALUE, PREP, NA
# (not allowed by the books in this column). The messages of the refusals are numbered and listed once.
import collections
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import gen_cells as G  # the rows, the columns and the expected values of the matrix


def read_psv(path):
    out = []
    for line in io.open(path, encoding='utf-8').read().split('\n'):
        if line:
            out.append(line.split('|', 3))
    return out


def main():
    res_path, cells_path, out_path = sys.argv[1], sys.argv[2], sys.argv[3]
    res = {}
    for parts in read_psv(res_path):
        row, col, verdict = parts[0], parts[1], parts[2]
        detail = parts[3] if len(parts) > 3 else ''
        res[(row, col)] = (verdict, detail)
    labels = {r[0]: r[1] for r in G.ROWS}
    expected = {r[0]: r[2] for r in G.ROWS}
    msg_no = {}
    msgs = collections.Counter()
    where = collections.defaultdict(list)
    counts = collections.Counter()
    wrong, refused = [], []
    lines = []
    lines.append('| form (row) | ' + ' | '.join('%s: %s' % (c, w) for c, w in G.COLS) + ' |')
    lines.append('|---|' + '---|' * len(G.COLS))
    for row, what, exp, _na, _ops in G.ROWS:
        cells = []
        for col, _cw in G.COLS:
            verdict, detail = res.get((row, col), ('NA', ''))
            counts[verdict] += 1
            if verdict == 'OK':
                cell = 'ok'
            elif verdict == 'WRONG':
                cell = 'WRONG (%s)' % detail
                wrong.append((row, col, detail))
            elif verdict == 'NA':
                cell = '—'
            else:
                key = detail
                if key not in msg_no:
                    msg_no[key] = len(msg_no) + 1
                msgs[key] += 1
                where[key].append((row, col))
                cell = '%s [%d]' % (verdict.replace('REFUSED-', 'refused '), msg_no[key])
                if verdict == 'REFUSED-15':
                    refused.append((row, col, key))
            cells.append(cell)
        lines.append('| %s (%s) | %s |' % (row, labels[row], ' | '.join(cells)))
    out = []
    out.append('### Table: int, form by operand kind')
    out.append('')
    out.extend(lines)
    out.append('')
    out.append('Cells by verdict: ' + ', '.join('%s %d' % (k, v) for k, v in sorted(counts.items())))
    out.append('')
    out.append('### Wrong values (first, to Opus)')
    out.append('')
    if not wrong:
        out.append('None: every cell that translates prints the expected value.')
    for row, col, detail in wrong:
        out.append('- %s x %s: %s (expected %s)' % (row, col, detail, expected[row]))
    out.append('')
    out.append('### Refusals of the tool, by its first line (the number in the table)')
    out.append('')
    for key, n in sorted(msgs.items(), key=lambda kv: msg_no[kv[0]]):
        cells = ', '.join('%s x %s' % rc for rc in where[key])
        out.append('[%d] %s — %d cells: %s' % (msg_no[key], key, n, cells))
    out.append('')
    out.append('### The refusals with exit 15, ordered by how basic the form is (rows in the order of the matrix, columns L V I F P A C)')
    out.append('')
    order_row = {r[0]: i for i, r in enumerate(G.ROWS)}
    order_col = {c[0]: i for i, c in enumerate(G.COLS)}
    for row, col, key in sorted(refused, key=lambda x: (order_row[x[0]], order_col[x[1]])):
        out.append('- %s x %s: %s' % (row, col, key))
    io.open(out_path, 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
    print('table written:', out_path, dict(counts))


if __name__ == '__main__':
    main()
