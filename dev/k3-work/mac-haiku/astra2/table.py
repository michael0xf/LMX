# table.py PREP OUT: the rows of the Astra table: from the prepared cases (the Astra cases.tsv of 16:27) the rows named by the
# interpreter, nested, turn, yield_each, interp, collect and post_form words, and the three judge rows (mac-haiku, 30 December 2026).
import pathlib, re, sys
PREP = pathlib.Path(sys.argv[1]); OUT = pathlib.Path(sys.argv[2])
keep = re.compile(r'yield_each|interp|collect|post_form|_turn$|turn_idle_drop')
rows = [l for l in (PREP / 'cases.tsv').read_text(encoding='utf-8').splitlines()
        if l.strip() and not l.startswith('#') and keep.search(l.split('\t')[0])]
rows += [l for l in (PREP / 'judge.tsv').read_text(encoding='utf-8').splitlines() if l.strip()]
OUT.write_text('\n'.join(rows) + '\n', encoding='utf-8')
print('rows:', len(rows))
