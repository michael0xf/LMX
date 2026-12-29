#!/usr/bin/env python3
# books_letter_gives.py ROWS BOOKS EXAMPLE OUT (helper, 28 December 2026; opus: the LETTER post refuses a method with throws: when no catch is posted, so the 54
# value rows of the books are refused by the post, not by the interpreter; the texts are run by gives, as in tests/interpreter_field_slot.lm2, with no post).
# ROWS: the lines `name<TAB>expected` of the 54 value rows (books-letter-54.tsv); BOOKS: the books folder (the texts are read as they are, the LETTER road
# writes them verbatim); EXAMPLE: tests/interpreter_field_slot.lm2, the group text_expected (its import and the gives method are copied line by line, unchanged).
# OUT: one LMX program with one gives call for each text. Each call is preceded by a line with the row's name; gives prints the interpreter's refusal text when
# it refuses; a row without a value of the expected magnitude gets the line `not right`. A failing call does not stop the run (opus, one run for all 54).
# A literal: a backslash is doubled, a quotation mark is written \", a line break is \n (LMX_grammar: the text literal escapes).
import sys

ROWS, BOOKS, EXAMPLE, OUT = sys.argv[1:5]

lines = [l.rstrip('\n').split('\t') for l in open(ROWS, encoding='utf-8') if l.strip()]
ex = open(EXAMPLE, encoding='utf-8', newline='').read().replace('\r\n', '\n').split('\n')
start = ex.index('    text_expected:')
if ex[start - 1] != '    import: @layout':
    print('the import line is not before text_expected', file=sys.stderr)
    sys.exit(2)
end = next(i for i in range(start + 1, len(ex)) if ex[i] == '    return: int')
group = ex[start - 1:end]


def literal(text):
    out = []
    for ch in text:
        if ch == '\\':
            out.append('\\\\')
        elif ch == '"':
            out.append('\\"')
        elif ch == '\n':
            out.append('\\n')
        elif ch == '\t':
            raise SystemExit('a tab in a text: no escape chosen')
        else:
            out.append(ch)
    return '"' + ''.join(out) + '"'


def unliteral(lit):
    body = lit[1:-1]
    out, i = [], 0
    while i < len(body):
        c = body[i]
        if c == '\\':
            nxt = body[i + 1]
            out.append({'\\': '\\', '"': '"', 'n': '\n'}[nxt])
            i += 2
        else:
            out.append(c)
            i += 1
    return ''.join(out)


head = [
    'include: "<stddef.h>"',
    '',
    '# the books LETTER texts run on the interpreter by gives, one call for each (helper, 28 December 2026): no post, so no refusal of a missing catch',
    'BooksLetter:',
]
body = ['    return: int', '    run:']
checks = []
for name, expected in lines:
    text = open(BOOKS + name, encoding='utf-8', newline='').read().replace('\r\n', '\n')
    lit = literal(text)
    if unliteral(lit) != text:
        print('round trip failed for %s' % name, file=sys.stderr)
        sys.exit(2)
    body.append('        Platform\\text\\line("row %s")' % name)
    body.append('        if: BooksLetter\\text_expected\\gives(%s %sULL) = 0' % (lit, expected))
    body.append('            Platform\\text\\line("not right: no value %s for %s")' % (expected, name))
    checks.append(name)
body.append('        return: 0')
body.append('end: BooksLetter')

program = head + group + body
with open(OUT, 'w', encoding='utf-8', newline='\n') as f:
    f.write('\n'.join(program) + '\n')
print('written %s: %d rows, %d lines' % (OUT, len(checks), len(program)))
