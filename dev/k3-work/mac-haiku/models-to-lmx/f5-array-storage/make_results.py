# make_results.py (mac-haiku, 27 December 2026): the M5 result table from rows-227-27dec.tsv (kernel 227, both roads).
import csv, pathlib
HERE = pathlib.Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / 'rows-227-27dec.tsv', encoding='utf-8'), delimiter='\t'))


def cut(text, n=110):
    text = ' '.join(text.split()).replace('|', '/')
    return text if len(text) <= n else text[:n - 3] + '...'


out = ['# M5 on kernel 227, both roads (27 December 2026)', '',
       'Rows: rows-227-27dec.tsv (the run_store.py output; kernel 227 copy, tool and runner of mac-haiku, LMX_TESTS_COMMIT=7098bae00).',
       'A repeat of f5_t104 and f5_t508 gave the same answers. A translator value above 255 is only checked modulo 256 (the exit code).', '',
       '| program | expected | translator (verdict) | interpreter (verdict) |', '|---|---|---|---|']
counts = {}
for r in rows:
    out.append(f"| {r['program']} | {r['expected']} | {r['verdict translator']}: {cut(r['translator value'])} "
               f"| {r['verdict interpreter']}: {cut(r['interpreter value'])} |")
    for road in ('translator', 'interpreter'):
        k = (road, r['verdict ' + road])
        counts[k] = counts.get(k, 0) + 1
out += ['', '## Counts', '']
for (road, verdict), n in sorted(counts.items()):
    out.append(f'- {road}: {verdict} = {n}')
(HERE / 'RESULTS-227-27dec.md').write_text('\n'.join(out) + '\n', encoding='utf-8')
print('rows:', len(rows))
