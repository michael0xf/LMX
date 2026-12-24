# row.py NAME FILE ENTRY EXPECTED WORDS: one row more in ACCEPTANCE-ROWS.tsv; the shell's echo reads the backslash of `Check\run`, this does not
import sys
p='dev/k3-work/texts/ACCEPTANCE-ROWS.tsv'; r=sys.argv[1:]
assert len(r)==5 and not any(c in x for x in r for c in '\t\r\n'), 'five fields with no tab and no line end'
t=[l for l in open(p,newline='',encoding='utf-8').read().split('\n') if l and l.split('\t')[0]!=r[0]]
open(p,'w',newline='',encoding='utf-8').write('\n'.join(t+['\t'.join(r)])+'\n')
