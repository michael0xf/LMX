# make-table.py WORK: the rows of pkt 71 for the acceptance by the tool: the cases of prepare.sh's cases.tsv named by the
# interpreter, nested, turn, yield_each, interp, collect and post_form words, then mac-opus's three rows (judge.tsv). (mac-haiku)
import pathlib, re, sys
W = pathlib.Path(sys.argv[1])
keep = re.compile(r'yield_each|interp|collect|post_form|_turn$|turn_idle_drop')
rows = []
for line in (W / 'cases.tsv').read_text(encoding='utf-8').splitlines():
    if line.strip() and not line.startswith('#') and keep.search(line.split('\t')[0]):
        rows.append(line)
rows += [l for l in (W / 'judge.tsv').read_text(encoding='utf-8').splitlines() if l.strip()]
(W / 'table.tsv').write_text('\n'.join(rows) + '\n', encoding='utf-8')
print('rows in the table:', len(rows))
