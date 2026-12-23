# dev/k3-work/haiku/translator-matrix/build_types_table.py (haiku, 22 December 2026): the page of the third matrix (the TYPES among
# themselves) from the results of run_cells.sh, the manifest and the explanations of gen_types.py.
# Usage: python -I -B build_types_table.py <results.psv> <manifest cells.psv> <explain.psv> <out.md>
# Verdicts: OK (translated, the value printed is the expected one), WRONG (another value), REFUSED-<n> (the translator
# refuses with exit n), TCC, NOVALUE, PREP, NA (not allowed by the books in this column). Nothing is decided here: the page shows
# what the run printed, cell by cell, with the rule and the expected value of each cell.
import collections
import io
import sys


def read_psv(path):
    rows = []
    for line in io.open(path, encoding='utf-8').read().split('\n'):
        if line:
            rows.append(line.split('|', 4))
    return rows


def main():
    res_p, man_p, exp_p, out_p = sys.argv[1:5]
    res = {}
    for parts in read_psv(res_p):
        res[(parts[0], parts[1])] = (parts[2], parts[3] if len(parts) > 3 else '')
    man = {}
    for parts in read_psv(man_p)[1:]:
        man[(parts[0], parts[1])] = parts
    expl = {}
    for parts in read_psv(exp_p)[1:]:
        expl[(parts[0], parts[1])] = parts[2] if len(parts) > 2 else ''
    counts = collections.Counter(v for v, _ in res.values())
    lines = ['# The matrix of TYPEs among themselves: the page of the run (haiku, 23 December 2026)', '',
             'The third matrix of the translator: the types char, uchar, short, uint, long, longlong, ulonglong and float in place of int, '
             'and pairs of different types in one operation, each cell by the operand columns V (locals), F (fields of the graph), L '
             '(literals, written as conversions with cast:), and ten hard cells (H). The expected value of every cell is computed by the '
             'C99 rules in gen_types.py before the run; the value of a cell is the int conversion of its result, printed by the program.',
             '',
             '- Results: %d lines of the run (the manifest has %d rows).' % (len(res), len(man)),
             '- Verdicts: ' + ', '.join('%s %d' % (k, counts[k]) for k in sorted(counts)) + '.',
             '- WRONG, NOVALUE, TCC, PREP: %d.' % sum(counts.get(k, 0) for k in ('WRONG', 'NOVALUE', 'TCC', 'PREP')),
             '',
             '| cell | column | verdict | expected | rule and expected value | detail |',
             '|---|---|---|---|---|---|']
    for key in sorted(res, key=lambda k: (k[0], k[1])):
        verdict, detail = res[key]
        m = man.get(key)
        expected = m[2] if m else ''
        rule = expl.get(key, '')
        lines.append('| %s | %s | %s | %s | %s | %s |' % (key[0], key[1], verdict, expected,
                                                       rule.replace('|', '/'), detail.replace('|', '/')))
    io.open(out_p, 'w', encoding='utf-8', newline='\n').write('\n'.join(lines) + '\n')
    print('written', out_p, 'rows', len(res), dict(counts))


if __name__ == '__main__':
    main()
