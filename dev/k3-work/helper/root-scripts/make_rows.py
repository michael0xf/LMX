#!/usr/bin/env python3
# make_rows.py TREE (helper, 27 December 2026; opus: the harness over the root by the road of the mail, the compiled row beside it, and a new script is one
# more file and one more line). Reads scripts.tsv beside this file, and for each line: copies the script to TREE/lmx-dev/kernel-3/tests/, appends its row
# to the copy's acceptance table (the compiled road: the exit code), and, where the interp column says so, appends one case to the copy's interpreter check
# (the interpreter road: `value:N` runs the text as a root, `program:N` as a program whose main runs). Only the copy of the 226 commit is touched.
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TREE = sys.argv[1]
TESTS = os.path.join(TREE, 'lmx-dev', 'kernel-3', 'tests')
TABLE = os.path.join(TREE, 'tools', 'lmx_dev', 'acceptance_cases.tsv')
CHECK = os.path.join(TESTS, 'interpreter_check.lm2')


def lmx_string(text):
    # the text as one LMX string of the check's source: backslash and quote escaped, a newline written as \n
    return '"' + text.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n') + '"'


rows, cases = [], []
with open(os.path.join(HERE, 'scripts.tsv'), encoding='utf-8') as f:
    lines = [line.rstrip('\n').rstrip('\r') for line in f if line.strip()]
header = lines[0].split('\t')
for line in lines[1:]:
    cells = dict(zip(header, line.split('\t')))
    name, file_name, entry, exit_code, interp, note = (cells['name'], cells['file'], cells['entry'],
                                                       cells['exit'], cells['interp'], cells['note'])
    with open(os.path.join(HERE, file_name), 'rb') as f:
        text = f.read().decode('utf-8')
    with open(os.path.join(TESTS, file_name), 'wb') as f:
        f.write(text.encode('utf-8'))
    rows.append((name, file_name, entry, exit_code, note))
    if interp.startswith('value:') or interp.startswith('program:'):
        kind, value = interp.split(':', 1)
        if kind == 'value':
            call = 'InterpreterCheck\\text_expected_to_int\\root(' + lmx_string(text) + ' ' + value + ')'
        else:
            call = 'InterpreterCheck\\text_expected_rule_to_int\\program(' + lmx_string(text) + ' ' + value + ' 0)'
        cases.append('        failed := failed + ' + call)

with open(TABLE, 'rb') as f:
    table = f.read().decode('utf-8')
for r in rows:
    assert ('\t' + r[0] + '\t') not in table and not table.startswith(r[0] + '\t'), 'the row is in the copy already: ' + r[0]
if not table.endswith('\n'):
    table += '\n'
table += ''.join('\t'.join(r) + '\n' for r in rows)
with open(TABLE, 'wb') as f:
    f.write(table.encode('utf-8'))

with open(CHECK, 'rb') as f:
    raw = f.read().decode('utf-8')
parts = raw.split('\n')
last = max(i for i, line in enumerate(parts) if line.startswith('        failed := failed + '))
ending = '\r' if parts[last].endswith('\r') else ''
parts[last + 1:last + 1] = [c + ending for c in cases]
with open(CHECK, 'wb') as f:
    f.write('\n'.join(parts).encode('utf-8'))
print('scripts:', len(rows), '; interpreter cases added:', len(cases))
