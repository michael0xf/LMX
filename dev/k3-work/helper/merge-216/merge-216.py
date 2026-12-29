#!/usr/bin/env python3
"""merge-216.py NAMES225 ROWS226 OUT (helper, 27 December 2026): one table of the 216 names of the library, keyed by name and path.

NAMES225 is examples' table (dev/k3-work/examples/library-files/NAMES-225.tsv, columns name, path, files, tool, words): each name called bare, the
library attached by name, measured on 225 with patches. ROWS226 is the rows.tsv of kernel_status.py on 226 (columns name, family, path, source,
groups, actuals, tool_status, first_tool_result, interpreter_status, interpreter_result): each variant called with its arguments, the library attached
by the case's packages. Both give the translation a name reaches (`tool` 0 or C is translated) and the answer of the interpreter on 226.

OUT gets one row per key: name, path, family (226), the 225 columns, the 226 columns, and `differs` where translation differs between the two.
A summary goes to OUT.summary: counts, keys only on one side, keys listed twice on one side, and the differences by name."""
import csv
import sys
from collections import Counter

NAMES225, ROWS226, OUT = sys.argv[1:4]


def read(path):
    with open(path, encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def key(row):
    # the two tables spell an operator name differently (`->` against ->): the backticks are not part of the name
    return (row['name'].strip('`'), row['path'])


def translated_225(row):
    return row['tool'].strip() in ('0', 'C')


def translated_226(row):
    return row['tool_status'] == '0' and row['first_tool_result'] == 'C'


def main():
    a_rows, b_rows = read(NAMES225), read(ROWS226)
    dup_a = sorted(k for k, n in Counter(map(key, a_rows)).items() if n > 1)
    dup_b = sorted(k for k, n in Counter(map(key, b_rows)).items() if n > 1)
    a = {key(r): r for r in a_rows}
    b = {key(r): r for r in b_rows}
    keys = list(dict.fromkeys(list(a) + list(b)))
    header = ['name', 'path', 'family', 'k225_files', 'k225_tool', 'k225_words', 'k226_tool', 'k226_words',
              'k226_interp', 'k226_interp_words', 'differs']
    rows, differences, only_a, only_b = [], [], [], []
    for k in keys:
        ra, rb = a.get(k), b.get(k)
        if ra is None:
            only_b.append(k)
        if rb is None:
            only_a.append(k)
        t225 = translated_225(ra) if ra else None
        t226 = translated_226(rb) if rb else None
        differs = '' if (t225 is None or t226 is None or t225 == t226) else 'yes'
        if differs:
            differences.append((k, t225, t226))
        rows.append([k[0], k[1], rb['family'] if rb else '',
                     ra['files'] if ra else '', ra['tool'] if ra else '', ra['words'] if ra else '',
                     ('C' if t226 else rb['tool_status']) if rb else '',
                     ('' if not rb or t226 else rb['first_tool_result']) if rb else '',
                     ('ok' if rb and rb['interpreter_status'] == '0' else (rb['interpreter_status'] if rb else '')),
                     ('' if not rb or rb['interpreter_status'] == '0' else rb['interpreter_result']) if rb else '',
                     differs])
    with open(OUT, 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f, dialect='excel-tab', lineterminator='\n')
        w.writerow(header)
        w.writerows(rows)
    names = sorted({k[0] for k in differences})
    with open(OUT + '.summary', 'w', encoding='utf-8', newline='\n') as f:
        f.write(f'keys: {len(keys)}; on both sides: {len(keys) - len(only_a) - len(only_b)}\n')
        f.write(f'only on 225: {len(only_a)}; only on 226: {len(only_b)}\n')
        f.write(f'keys listed twice on 225: {len(dup_a)}; on 226: {len(dup_b)}\n')
        f.write(f'translation differs: {len(differences)}\n')
        for (name, path), t225, t226 in differences:
            f.write(f'  {name} {path}: 225 {"translated" if t225 else "refused"}, 226 {"translated" if t226 else "refused"}\n')
        f.write(f'names with a difference: {len(names)}\n')
        for k in only_a:
            f.write(f'only on 225: {k[0]} {k[1]}\n')
        for k in only_b:
            f.write(f'only on 226: {k[0]} {k[1]}\n')
    print(f'{OUT}: {len(keys)} keys, {len(differences)} differences, {len(only_a)} only on 225, {len(only_b)} only on 226')


if __name__ == '__main__':
    main()
