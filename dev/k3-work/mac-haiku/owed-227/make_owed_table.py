#!/usr/bin/env python3
# make_owed_table.py (mac-haiku, 27 December 2026): TABLE.tsv of the owed forms, from the raw rows of the released 226 run
# (build/mac-haiku/owed-226.tsv) and MANIFEST.tsv. Columns as mac-opus's list asked: form, program, book's section, expected,
# compiled, interpreted, the words; with the two verdicts. Rows are sorted by how common the form is in the owed list (the
# occurrences of finder's OWED-BY-TEXT-227.tsv, commit 2f44a5576), then by program name. Run from the repository root.
import csv
import pathlib

M = pathlib.Path('dev/k3-work/mac-haiku/owed-227')
RAW = pathlib.Path('build/mac-haiku/owed-226.tsv')
OCC = {'H_path_read': 11, 'L_method_unknown': 9, 'E_yield_value': 8, 'F_yield_loop': 8, 'I_group_assign': 7,
       'K_array_axes': 5, 'C_decimal': 4, 'G_array_int': 3, 'J_occurrence': 3, 'D_each': 3, 'M_link': 3,
       'A_named': 2, 'B_until': 2}
OWED_ID = {'A_named': '15', 'B_until': '44', 'C_decimal': '66', 'D_each': '98', 'E_yield_value': '45', 'F_yield_loop': '101',
           'G_array_int': '144', 'H_path_read': '146', 'I_group_assign': '148', 'J_occurrence': '198', 'K_array_axes': '213',
           'L_method_unknown': '184', 'M_link': '226'}


def load(path):
    with open(path, encoding='utf-8') as f:
        return [row for row in csv.DictReader(f, delimiter='\t')]


def verdict(expected, kind, value):
    if expected == 'record':
        return 'record'
    if kind == 'answer':
        if expected.lstrip('-').isdigit():
            return 'right' if value == expected else 'WRONG'
        return 'WRONG'
    if expected in ('stop', 'refusal', 'refusal/record') or expected.lstrip('-').isdigit():
        return 'words' if kind in ('refusal', 'stop', 'words', 'error', 'record') else 'WRONG'
    return 'words'


def main():
    manifest = {row['program']: row for row in load(M / 'MANIFEST.tsv')}
    raw = {row['program']: row for row in load(RAW)}
    rows = []
    for name, m in manifest.items():
        r = raw.get(name)
        if r is None:
            continue
        exp = m['expected']
        tk, tv, ik, iv = r['T kind'] if 'T kind' in r else r.get('translator kind', ''), r.get('T value', ''), '', ''
        cols = list(r.keys())
        tkind, tval = r[cols[2]], r[cols[3]]
        ikind, ival = r[cols[4]], r[cols[5]]
        compiled = tval if tkind == 'answer' else tkind
        interpreted = ival if ikind == 'answer' else ikind
        words = []
        if tkind != 'answer':
            words.append('T: ' + tval)
        if ikind != 'answer':
            words.append('I: ' + ival)
        rows.append({
            'form_id': OWED_ID.get(m['form'], ''), 'form': m['form'], 'program': name, 'book_section': m['book_section'],
            'expected': exp, 'compiled': compiled, 'interpreted': interpreted, 'words': ' || '.join(words),
            'verdict_compiled': verdict(exp, tkind, tval), 'verdict_interpreted': verdict(exp, ikind, ival),
            'role': m['role'], 'occ': OCC.get(m['form'], 0),
        })
    clash = {r['program'] for r in load(M / 'CLASH-19.tsv')}
    for row in rows:
        row['recheck_on_227'] = ('declared also in a foreign file: recheck on 227' if row['program'] in clash
                                 else 'verified: no root name declared in a foreign file')
    rows.sort(key=lambda x: (-x['occ'], x['program']))
    fields = ['form_id', 'form', 'program', 'book_section', 'expected', 'compiled', 'interpreted', 'words',
              'verdict_compiled', 'verdict_interpreted', 'role', 'recheck_on_227']
    with open(M / 'TABLE.tsv', 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter='\t', extrasaction='ignore')
        w.writeheader()
        for row in rows:
            w.writerow(row)
    counts = {}
    for row in rows:
        for k in ('verdict_compiled', 'verdict_interpreted'):
            counts[(k, row[k])] = counts.get((k, row[k]), 0) + 1
    print('rows:', len(rows))
    for key in sorted(counts):
        print(' ', key[0], key[1], counts[key])
    wrong = [r['program'] for r in rows if 'WRONG' in (r['verdict_compiled'], r['verdict_interpreted'])]
    print('WRONG rows:', wrong or 'none')


if __name__ == '__main__':
    main()
