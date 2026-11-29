# coder: compare the helper's written expectations (helper2/modern.tsv + modern/*.expected) with the after-states of
# the same sources run on a candidate (helper2-on-e/E-<name>/interp.log). Prints, per row: the interpreter's answer,
# the numbers of the after block, the numbers of the helper's expectation, and his summary.
#   python -I helper_modern_cmp.py WORK_DIR
import io
import os
import re
import sys

work = sys.argv[1]
rows = [l.rstrip('\n').split('\t') for l in io.open(work + '/helper2/modern.tsv', encoding='utf-8')]
head = rows[0]
number = re.compile(r'^\s*(?:int|f64|double|first|second|seen|calls|count|value|r|steps|entered|made): [^\n]*?(-?\d+)\s*$', re.M)


def block(text):
    b = text.index('GRAPH-AFTER-BEGIN\n') + len('GRAPH-AFTER-BEGIN\n')
    e = text.index('GRAPH-AFTER-END', b)
    return text[b:e].replace('\r\n', '\n')


print(' | '.join(head))
for row in rows[1:]:
    d = dict(zip(head, row))
    name = os.path.splitext(os.path.basename(d.get('modern_file', '')))[0]
    path = '%s/helper2-on-e/E-%s/interp.log' % (work, name)
    if not os.path.isfile(path):
        print('%-40s NOT RUN' % name)
        continue
    text = io.open(path, encoding='utf-8', errors='replace').read()
    answer = re.search(r'graph: run answered (\d+)', text)
    got = number.findall(block(text))[:8]
    expected_text = io.open('%s/helper2/modern/%s.expected' % (work, name), encoding='utf-8', errors='replace').read()
    want = number.findall(expected_text)[:8]
    print('%-40s answer %-3s got %s | helper %s %s | %s' % (name, answer.group(1) if answer else 'ok', got, want, 'NUMBERS EQUAL' if got == want else 'DIFFER', (d.get('expected_summary', '') or '')[:80]))
