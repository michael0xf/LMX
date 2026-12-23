#!/usr/bin/env python3
"""make_rows100.py (helper, 23 December 2026; Opus's decision (1)): the refused rows that sys.translate answers the same way as the tool,
number and words both (the hundred of refusals-compare-121-20261223.txt), go into programs of at most MAX_ROWS rows each. Each program is one
row-test per refused row: the test file's whole text, its entry called at the end, asked of sys.translate by first\\ask. The answer must hold
at least one error, the FIRST error's number must be the table's N, and its words must be the tool's own words (the first plain line of the
tool's answer in the acceptance folder, compared by L1Text\\words\\equals). The program names the first row that differs and returns the number
of rows that differ (0 = all agree). The sources stay where they are (tests/); nothing is adjusted to a result.

usage: make_rows100.py <acceptance table> <refused rows (case, file, entry, N)> <compare result> <tool acceptance folder> <out folder>
"""
import os
import re
import sys

TABLE, ROWS, COMPARE, TOOL, OUT = sys.argv[1:6]
REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
TESTS = os.path.join(REPO, 'lmx-dev', 'kernel-3', 'tests')
MAX_ROWS = 15
MAX_BYTES = 260000

HEADER = r'''include: "<stddef.h>"

# {name}: {n} rows of the table that expect a refusal (refused:N) and that sys.translate answers the same way as the tool, its number and its
# words. Each row is one test file as its whole source text with its entry called at the end, asked of sys.translate by first\ask: at least
# one error, the number of the FIRST error is the table's N, and its words are the tool's own words (L1Text\words\equals). The first row that
# differs is named on the first line printed; the result is the number of rows that differ (0 = all agree). Nothing is adjusted to a result.
{name}:
    import: @layout
    first:
        source :@char
        number :int
        words :@char
        return: int
        ask:
            arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
            text :@KernelLmx (cast: (@KernelLmx) Literal\arena_bytes_count\text(arena source Memory\text\measure(source)))
            graph :@KernelLmx sys.fromLmx(arena text)
            if: graph = 0
                return: 0
            made :@KernelLmx sys.translate(graph)
            if: made = 0 || graph\parent != 0
                return: 0
            answer :@SysTranslateFields (cast: (@SysTranslateFields) made\storage)
            if: answer\l1 != 0
                return: 0
            count :size_t length(answer\errors)
            if: count = 0U
                return: 0
            slots :@@ (cast: (@@) answer\errors\storage)
            first_error :@SysDiagnosticFields (cast: (@SysDiagnosticFields) (cast: (@KernelLmx) slots[0])\storage)
            if: first_error\fault != number
                return: 0
            if: first_error\rule = 0
                return: 0
            rule_count :size_t length(first_error\rule)
            words_count :size_t Memory\text\measure(words)
            if: rule_count != words_count
                return: 0
            if: Memory\left_right_count\compare((cast: (@char) first_error\rule\storage) words rule_count) != 0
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


def words_of(case):
    """The first plain line of the tool's answer: the words of its refusal (as compare_refusals.py reads them)."""
    path = os.path.join(TOOL, case, 'tool.out')
    lines = [l.strip() for l in open(path, encoding='utf-8', errors='replace').read().replace('\r', '').split('\n')]
    plain = [l for l in lines if l and not l.startswith('tool:') and not l.startswith('L1Unit prints')]
    return plain[0] if plain else None


def agreeing_rows():
    refused = []
    for line in open(ROWS, encoding='utf-8').read().splitlines()[1:]:
        p = line.split('\t')
        if len(p) >= 4 and p[3].startswith('refused:'):
            refused.append((p[0], p[1], p[2], int(p[3].split(':')[1])))
    differ = set()
    in_list = False
    for line in open(COMPARE, encoding='utf-8').read().splitlines():
        if line.startswith('not matching:'):
            in_list = True
            continue
        if in_list and line.startswith('  '):
            differ.add(line.split()[0])
    return [r for r in refused if r[0] not in differ], differ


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
    for (case, fname, entry, n), src in batch:
        w = words_of(case)
        assert w is not None, case
        lines.append(r'        if: %s\first\ask(%s, %d, %s) != 1' % (name, lmx_string(src), n, lmx_string(w)))
        lines.append(r'            if: bad = 0')
        lines.append(r'                Platform\text_code\line("the first row that differs: %s", 0)' % case)
        lines.append(r'            bad := bad + 1')
    lines.append(r'        return: bad')
    lines.append('end: %s' % name)
    return '\n'.join(lines) + '\n'


def main():
    rows, differ = agreeing_rows()
    bs = batches(rows)
    os.makedirs(OUT, exist_ok=True)
    letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    listing = []
    for i, batch in enumerate(bs):
        letter = letters[i]
        name = 'RefusedRows%s' % letter
        fn = os.path.join(OUT, 'refused_rows_%s.lm2' % letter.lower())
        text = program(name, batch)
        with open(fn, 'w', encoding='utf-8', newline='\n') as f:
            f.write(text)
        listing.append((letter, name, batch))
    with open(os.path.join(OUT, 'names_to_remove.txt'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(r[0] for r in rows) + '\n')
    with open(os.path.join(OUT, 'rows_to_add.tsv'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('# case\ttest file\tentry\texpected exit\tnote\n')
        for letter, name, batch in listing:
            f.write('refused_rows_%s\trefused_rows_%s.lm2\t%s\\run\t0\t%d refused rows that sys.translate answers as the tool does (number and words); the first that differs is named\n'
                    % (letter.lower(), letter.lower(), name, len(batch)))
    print('rows agreeing:', len(rows), '| not agreeing (stay as tool rows):', len(differ), '| programs:', len(bs))
    for letter, name, batch in listing:
        print('  %s: %d rows' % (name, len(batch)))


if __name__ == '__main__':
    main()
