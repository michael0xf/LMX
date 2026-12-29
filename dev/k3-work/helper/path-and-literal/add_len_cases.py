#!/usr/bin/env python3
# add_len_cases.py TREE (helper, 27 December 2026; item 7 for 228, opus): in a COPY of the 226 commit only, the length of a Structure written in the
# graph, with a comment inside (3) and without (2): two programs in tests/ with rows of the acceptance table (entry Holder\run; the expected column is the
# exit code), and the same two as cases of the interpreter check (text_expected_rule_to_int\program, the interpreter road). The repository is not touched.
import sys

TREE = sys.argv[1]
TESTS = TREE + '/lmx-dev/kernel-3/tests'

WITH_COMMENT = ("Holder:\n"
                "    Row:\n"
                "        a :int 1\n"
                "        # c\n"
                "        b :int 2\n"
                "    return: int\n"
                "    run:\n"
                "        return: length(Holder\\Row)\n")
WITHOUT_COMMENT = ("Holder:\n"
                   "    Row:\n"
                   "        a :int 1\n"
                   "        b :int 2\n"
                   "    return: int\n"
                   "    run:\n"
                   "        return: length(Holder\\Row)\n")

for name, text in (('len_comment', WITH_COMMENT), ('len_plain', WITHOUT_COMMENT)):
    with open(TESTS + '/' + name + '.lm2', 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)

ROWS = [
    ('len_comment', 'len_comment.lm2', 'Holder\\run', '3', 'length of a written Structure counts every cell: a comment inside makes 3 (opus, 26 December)'),
    ('len_plain', 'len_plain.lm2', 'Holder\\run', '2', 'length of a written Structure without a comment: 2'),
]
TABLE = TREE + '/tools/lmx_dev/acceptance_cases.tsv'
with open(TABLE, 'rb') as f:
    table = f.read().decode('utf-8')
assert 'len_comment' not in table, 'the rows are in the copy already'
if not table.endswith('\n'):
    table += '\n'
table += ''.join('\t'.join(r) + '\n' for r in ROWS)
with open(TABLE, 'wb') as f:
    f.write(table.encode('utf-8'))

# the interpreter road: the same texts as cases of the interpreter check (the backslash of the path is written twice in the test's string)
CASES = [
    r'        failed := failed + InterpreterCheck\text_expected_rule_to_int\program("Holder:\n    Row:\n        a :int 1\n        # c\n        b :int 2\n    return: int\n    run:\n        return: length(Holder\\Row)\n" 3 0)',
    r'        failed := failed + InterpreterCheck\text_expected_rule_to_int\program("Holder:\n    Row:\n        a :int 1\n        b :int 2\n    return: int\n    run:\n        return: length(Holder\\Row)\n" 2 0)',
]
PATH = TREE + '/lmx-dev/kernel-3/tests/interpreter_check.lm2'
with open(PATH, 'rb') as f:
    raw = f.read().decode('utf-8')
lines = raw.split('\n')
last = max(i for i, line in enumerate(lines) if line.startswith('        failed := failed + '))
ending = '\r' if lines[last].endswith('\r') else ''
lines[last + 1:last + 1] = [c + ending for c in CASES]
with open(PATH, 'wb') as f:
    f.write('\n'.join(lines).encode('utf-8'))
print('length cases added: rows', len(ROWS), 'interpreter cases', len(CASES))
