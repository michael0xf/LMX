#!/usr/bin/env python3
"""make_refusals.py (helper, 23 December 2026; sonnet's request on the continuation of SYS-TRANSLATE-REFUSALS-1, for Opus).

The table rows that expect a refusal (refused:N) and are not yet in translate_refusals.lm2 are moved into programs of at most 15
rows each (and a size cap on the source text). In each program a row is one test file as the whole source text, its entry called at
the end (`Entry()`), asked of sys.translate by first\ask: the answer must hold at least one error, and the number of the FIRST error
must be the table's N. The count of error lines is printed, not compared. The program prints, per row, the case name with its expected
N, the count of errors, the first error's number and rule; the result is the number of rows that do not answer so (0 = all match).
Nothing is adjusted to a result. The sources are read from the table's tests folder (main), CRLF made LF.

usage: make_refusals.py <acceptance table> <out folder>
"""
import os
import sys

ACCEPT, OUT = sys.argv[1], sys.argv[2]
REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
TESTS = os.path.join(REPO, 'lmx-dev', 'kernel-3', 'tests')
FIRST_TEN = {'refused_two_values', 'refused_return_values', 'refused_call_scalar', 'refused_index_scalar',
             'refused_type_names_nothing', 'refused_no_right', 'refused_no_left', 'absent_store', 'absent_step',
             'refused_no_left_statement'}
MAX_ROWS = 15
MAX_BYTES = 260000

HEADER = r'''include: "<stddef.h>"

# {name}: {n} rows of the table that expect a refusal (refused:N), each test file as the whole source text with its entry called at the
# end, asked of sys.translate by first\ask: at least one error, and the number of the FIRST error is the table's N (the count of error
# lines is printed, not compared). Printed per row: the case and its N, then the count of errors, the first error's number and its rule.
# The result is the number of rows that do not answer so (0 = all match). Nothing is adjusted to a result.
{name}:
    import: @layout
    first:
        source :@char
        number :int
        return: int
        ask:
            arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
            text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
            graph :@KernelLmx sys.fromLmx(arena text)
            if: graph = 0
                Platform\text_code\line("  no graph", 0)
                return: 0
            made :@KernelLmx sys.translate(graph)
            if: made = 0 || graph\parent != 0
                Platform\text_code\line("  no translation", 0)
                return: 0
            answer :@SysTranslateFields (cast: (@SysTranslateFields) made\storage)
            if: answer\l1 != 0
                Platform\text_code\line("  l1 not zero", 0)
                return: 0
            count :size_t length(answer\errors)
            Platform\text_code\line("  errors", (cast: (int) count))
            if: count = 0U
                return: 0
            slots :@@ (cast: (@@) answer\errors\storage)
            first_error :@SysDiagnosticFields (cast: (@SysDiagnosticFields) (cast: (@KernelLmx) slots[0])\storage)
            Platform\text_code\line("  first number", (cast: (int) first_error\fault))
            if: first_error\rule = 0
                Platform\text_code\line("  no words", 0)
                return: 0
            Platform\text_code\line("  words", 0)
            Platform\text_count\line((cast: (@char) first_error\rule\storage) length(first_error\rule))
            if: first_error\fault != number
                return: 0
            return: 1
    ---
    return: int
    run:
        bad :int 0
'''


def lmx_string(text):
    assert '\r' not in text
    body = text.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
    return '"' + body + '"'


def rows_to_move():
    rows = []
    with open(ACCEPT, encoding='utf-8') as f:
        for line in f:
            if line.startswith('#') or not line.strip():
                continue
            p = line.rstrip('\n').split('\t')
            if len(p) >= 4 and p[3].strip().startswith('refused:'):
                case, fname, entry, expected = p[0], p[1].strip(), p[2].strip(), p[3].strip()
                if case in FIRST_TEN or fname[:-4] in FIRST_TEN:
                    continue
                rows.append((case, fname, entry, int(expected.split(':')[1])))
    return rows


def source_of(fname, entry):
    with open(os.path.join(TESTS, fname), encoding='utf-8', newline='') as f:
        text = f.read().replace('\r\n', '\n')
    if not text.endswith('\n'):
        text += '\n'
    return text + entry + '()\n'


def batches(rows):
    out, cur, size = [], [], 0
    for r in rows:
        src = source_of(r[1], r[2])
        if cur and (len(cur) >= MAX_ROWS or size + len(src) > MAX_BYTES):
            out.append(cur)
            cur, size = [], 0
        cur.append((r, src))
        size += len(src)
    if cur:
        out.append(cur)
    return out


def program(name, batch):
    lines = [HEADER.format(name=name, n=len(batch)).rstrip('\n')]
    for r, src in batch:
        case, fname, entry, n = r
        lines.append(r'        Platform\text_code\line("%s", %d)' % (case, n))
        lines.append(r'        if: %s\first\ask(%s, %d) != 1' % (name, lmx_string(src), n))
        lines.append(r'            bad := bad + 1')
    lines.append(r'        return: bad')
    lines.append('end: %s' % name)
    return '\n'.join(lines) + '\n'


def main():
    rows = rows_to_move()
    bs = batches(rows)
    os.makedirs(OUT, exist_ok=True)
    letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    listing = []
    for i, batch in enumerate(bs):
        letter = letters[i]
        name = 'Refusals%s' % letter
        text = program(name, batch)
        fn = os.path.join(OUT, 'refusals_%s.lm2' % letter.lower())
        with open(fn, 'w', encoding='utf-8', newline='\n') as f:
            f.write(text)
        listing.append((letter, name, fn, len(batch), len(text)))
    with open(os.path.join(OUT, 'rows.tsv'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('case\ttest file\tentry\texpected exit\tnote\n')
        for letter, name, fn, n, size in listing:
            f.write('refusals_%s\trefusals_%s.lm2\t%s\\run\t0\tthe refused rows of the table, %d rows, asked of sys.translate by first\\ask\n'
                    % (letter.lower(), letter.lower(), name, n))
    print('rows moved:', len(rows), '| programs:', len(bs))
    for letter, name, fn, n, size in listing:
        print('  %s: %d rows, %d bytes' % (name, n, size))


if __name__ == '__main__':
    main()
