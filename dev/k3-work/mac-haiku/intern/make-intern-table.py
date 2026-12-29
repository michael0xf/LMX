# make-intern-table.py INTERN: the rows of mac-sonnet's intern-find/rows.txt, in its order, taken from the acceptance table (mac-haiku).
import pathlib, sys
ROOT = pathlib.Path('/Users/mtk0xf/nyahska_planet/git/LMX')
I = pathlib.Path(sys.argv[1])
names = [l.strip() for l in (ROOT / 'dev/k3-work/mac-sonnet/intern-find/rows.txt').read_text(encoding='utf-8').splitlines() if l.strip()]
table = {}
for line in (ROOT / 'tools/lmx_dev/acceptance_cases.tsv').read_text(encoding='utf-8').splitlines():
    if line.strip() and not line.startswith('#'):
        table.setdefault(line.split('\t')[0], line)
missing = [n for n in names if n not in table]
rows = [table[n] for n in names if n in table]
(I / 'table.tsv').write_text('\n'.join(rows) + '\n', encoding='utf-8')
print('rows', len(rows), 'missing', missing)
