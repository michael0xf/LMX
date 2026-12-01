# coder: compare the helper's written expectations (helperN/modern.tsv + modern/*.expected) with the after-states of
# the same sources run on a candidate (helperN-on-e/<name>/interp.log). Prints, per row: the interpreter's answer, the
# numbers of the after block, the numbers of the helper's expectation.
#   python -I helper_modern_cmp4.py WORK_DIR HELPER_DIR_NAME RUN_DIR_NAME
import io
import os
import re
import sys

work, helper, run = sys.argv[1:4]
rows = [l.rstrip('\n').split('\t') for l in io.open('%s/%s/modern.tsv' % (work, helper), encoding='utf-8')]
head = rows[0]
number = re.compile(r'^\s*(?:\w+): [^\n]*?(-?\d+)\s*$', re.M)


def block(text):
    b = text.index('GRAPH-AFTER-BEGIN\n') + len('GRAPH-AFTER-BEGIN\n')
    e = text.index('GRAPH-AFTER-END', b)
    return text[b:e].replace('\r\n', '\n')


for row in rows[1:]:
    d = dict(zip(head, row))
    name = d.get('name', '')
    path = '%s/%s/%s/interp.log' % (work, run, name + '_modern')
    if not os.path.isfile(path):
        print('%-32s NOT RUN' % name)
        continue
    text = io.open(path, encoding='utf-8', errors='replace').read()
    answer = re.search(r'graph: run answered (\d+)', text)
    got = number.findall(block(text))[:10]
    expected_text = io.open('%s/%s/modern/%s_modern.expected' % (work, helper, name), encoding='utf-8', errors='replace').read()
    want = number.findall(expected_text)[:10]
    native = io.open('%s/%s/%s_modern/native/run.log' % (work, run, name), encoding='utf-8', errors='replace').read() if os.path.isfile('%s/%s/%s_modern/native/run.log' % (work, run, name)) else ''
    forced = io.open('%s/%s/%s_modern/forced/run.log' % (work, run, name), encoding='utf-8', errors='replace').read() if os.path.isfile('%s/%s/%s_modern/forced/run.log' % (work, run, name)) else ''
    same = (block(native) == block(text)) and (block(forced) == block(text)) if native and forced else False
    print('%-32s answer %-4s routes %s | got %s | helper %s %s' % (
        name, answer.group(1) if answer else 'ok', 'EQUAL' if same else 'DIFFER', got, want,
        'NUMBERS EQUAL' if got == want else 'DIFFER'))
