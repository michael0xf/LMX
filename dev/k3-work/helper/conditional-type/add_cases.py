#!/usr/bin/env python3
# add_cases.py TREE (helper, 27 December 2026): in a COPY of the 226 commit only, adds the four conditional rows to the copy's acceptance table
# (tools/lmx_dev/acceptance_cases.tsv; the expected column is the exit code of the program, the value mod 256) and the same four cases to the
# copy's interpreter check (lmx-dev/kernel-3/tests/interpreter_check.lm2, the run of `small`). The repository itself is not touched.
import sys

TREE = sys.argv[1]

TABLE = TREE + '/tools/lmx_dev/acceptance_cases.tsv'
ROWS = [
    ('cond_untaken_taken', 'cond_untaken_taken.lm2', 'Probe\\run', '198',
     'conditional: the untaken branch is an assignment, its TYPE is the TYPE of its place; the value 454 by exit code (454 mod 256)'),
    ('cond_untaken_other', 'cond_untaken_other.lm2', 'Probe\\run', '99',
     'conditional: the untaken branch is an assignment (flag 0); the value 99 by exit code'),
    ('cond_common_0', 'cond_common_0.lm2', 'Probe\\run', '1',
     'conditional: decimal of a declared TYPE, the untaken name is int; value = 3 holds (exit 1)'),
    ('cond_common_1', 'cond_common_1.lm2', 'Probe\\run', '0',
     'conditional: decimal, flag 1 takes 1.5; value = 3 does not hold (exit 0)'),
]
with open(TABLE, 'rb') as f:
    table = f.read().decode('utf-8')
assert 'cond_untaken_taken' not in table, 'the rows are in the copy already'
if not table.endswith('\n'):
    table += '\n'
table += ''.join('\t'.join(r) + '\n' for r in ROWS)
with open(TABLE, 'wb') as f:
    f.write(table.encode('utf-8'))

CASES = [
    r'        failed := failed + InterpreterCheck\text_value_rule_to_int\one("x :int 0\n        y :int 5\n        flag :int 1\n        value :int flag ? (x := 4) : (y := 9)\n        return: x * 100 + y * 10 + value" 454 0 "" 0 0)',
    r'        failed := failed + InterpreterCheck\text_value_rule_to_int\one("x :int 0\n        y :int 5\n        flag :int 0\n        value :int flag ? (x := 4) : (y := 9)\n        return: x * 100 + y * 10 + value" 99 0 "" 0 0)',
    # the decimal conditionals: the written 1.5 is not held in a conditional yet, so the interpreter refuses them by these words (the translator gives the values)
    r'        failed := failed + InterpreterCheck\text_value_rule_to_int\one("n :int 3\n        flag :int 0\n        value :decimal flag ? 1.5 : n\n        return: (cast: (int) (value = 3))" 0 "a conditional whose other branch has no TYPE that is told without evaluating it is not interpreted yet" "" 0 0)',
    r'        failed := failed + InterpreterCheck\text_value_rule_to_int\one("n :int 3\n        flag :int 1\n        value :decimal flag ? 1.5 : n\n        return: (cast: (int) (value = 3))" 0 "a written number with a fraction is decimal, which the interpreter does not hold yet" "" 0 0)',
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
print('rows added:', len(ROWS), '; interpreter cases added after line', last + 1)
