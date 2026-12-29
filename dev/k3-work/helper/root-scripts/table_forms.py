#!/usr/bin/env python3
# table_forms.py (helper, 27 December 2026; opus: "one row for each form, the expected value by the sentence of the book (17.1), before you look what the
# kernel says"). Adds the rows of the expression forms (a sum, a bare name, a parenthesized call, a double, a text, the ternary) and of the forms that give no
# value (a declaration, a loop) to scripts.tsv, and sets the ternary of item 2 to its value 2 (the chosen branch; an expression whose value nobody took).
# The exit column is the expected exit code of the compiled road; the interp column is the value the interpreter road must give (value:N) or none (-).
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(HERE, 'scripts.tsv')
ROWS = [
    ('form_sum', 'form_sum.lm2', '-', '5', 'value:5', '2 + 3 as the last root line: an expression, its value nobody took is the exit value'),
    ('form_name', 'form_name.lm2', '-', '7', 'value:7', 'a bare name as the last root line (x :int 7): an expression, its value is the exit value'),
    ('form_paren', 'form_paren.lm2', '-', '2', 'value:2', 'a parenthesized call as the last root line: an expression'),
    ('form_double', 'form_double.lm2', '-', '0', 'value:0', 'a double 2.5 as the last root line: 0 only if the actor table has no route real to int (book 17.1 and line 247); decided by the table'),
    ('form_text', 'form_text.lm2', '-', '0', 'value:0', 'a text as the last root line: no route to int, so 0 (book 17.1)'),
    ('form_tern', 'form_tern.lm2', '-', '2', 'value:2', 'the ternary as the last root line: an expression; the chosen branch Two gives 2 (item 2)'),
    ('form_decl', 'form_decl.lm2', '-', '0', 'value:0', 'a declaration as the last root line gives none: 0'),
    ('form_while', 'form_while.lm2', '-', '0', 'value:0', 'a loop as the last root line gives none: 0'),
]
lines = open(PATH, encoding='utf-8').read().split('\n')
header = lines[0]
body = [l for l in lines[1:] if l.strip()]
fixed = []
for line in body:
    cells = line.split('\t')
    if cells[0] == 'root_cond_stmt':
        cells[3] = '2'
        cells[4] = 'value:2'
        cells[5] = 'item 2: a conditional as a root statement is an expression; the chosen branch gives 2 (opus, 27 December); the interpreter refused it by words before'
        line = '\t'.join(cells)
    fixed.append(line)
names = {l.split('\t')[0] for l in fixed}
for name, file_name, entry, exit_code, interp, note in ROWS:
    assert name not in names, name
    fixed.append('\t'.join([name, file_name, entry, exit_code, interp, note]))
open(PATH, 'w', encoding='utf-8', newline='\n').write('\n'.join([header] + fixed) + '\n')
print('rows:', len(fixed))
