#!/usr/bin/env python3
"""translate_refusals_gen.py (helper, 23 December 2026; request SYS-TRANSLATE-REFUSALS-1 from sonnet, for Opus).

Writes translate_refusals.lm2: the first ten rows of tools/lmx_dev/acceptance_cases.tsv that expect refused:11, each test file as the
whole text of a source string, with its entry called at the end (`Entry\\run()`), asked of sys.translate by the method one\\ask, the
method of translate_asked.lm2 (lmx-dev/kernel-3/tests/translate_asked.lm2 in the sonnet tree). A source is expected to give ONE error
with the number 11 (the refusal code of the acceptance table). The run does not stop at the first failure: bit k of the result is set
when source k does not answer as expected, so the result is 0 only when all ten answer as expected. Nothing is adjusted to a result.

Sources are read from lmx-dev/kernel-3/tests (the main checkout); the test file itself is not changed.
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, '..', '..', '..'))
TESTS = os.path.join(REPO, 'lmx-dev', 'kernel-3', 'tests')
ACCEPT = os.path.join(REPO, 'tools', 'lmx_dev', 'acceptance_cases.tsv')
OUT = os.path.join(HERE, 'translate_refusals.lm2')
ROW = os.path.join(HERE, 'translate_refusals_row.tsv')


def first_ten_refused():
    rows = []
    with open(ACCEPT, encoding='utf-8') as f:
        for line in f:
            if line.startswith('#') or not line.strip():
                continue
            parts = line.rstrip('\n').split('\t')
            if len(parts) >= 4 and parts[3].strip() == 'refused:11':
                rows.append((parts[0], parts[1], parts[2]))
            if len(rows) == 10:
                break
    assert len(rows) == 10, rows
    return rows


def root_group(text):
    for line in text.split('\n'):
        if re.match(r'^[A-Z][A-Za-z0-9_]*:\s*$', line):
            return line.strip()[:-1]
    raise ValueError('no root group')


def lmx_string(text):
    assert '\r' not in text
    body = text.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
    return '"' + body + '"'


def main():
    rows = first_ten_refused()
    checks = []
    for k, (case, file_name, entry) in enumerate(rows):
        path = os.path.join(TESTS, file_name)
        with open(path, encoding='utf-8', newline='') as f:
            text = f.read()
        group = root_group(text)
        assert entry.split('\\')[0] == group, (entry, group)
        if not text.endswith('\n'):
            text += '\n'
        source = text + group + '\\run()\n'
        checks.append((k, case, file_name, entry, source))
    lines = []
    lines.append('include: "<stddef.h>"')
    lines.append('')
    lines.append('# the ten refusals of the acceptance table (the first ten rows that expect refused:11): each source is the whole test file,')
    lines.append('# its entry called at the end, asked of sys.translate by one\\ask (translate_asked.lm2): one error, with the number 11.')
    lines.append('# The result is the bits of the sources that do not answer so: bit k (1, 2, 4, ...) for source k in the order below.')
    lines.append('TranslateRefusals:')
    lines.append('    import: @layout')
    lines.append('    one:')
    lines.append('        source :@char')
    lines.append('        rows :size_t')
    lines.append('        number :int')
    lines.append('        return: int')
    lines.append('        ask:')
    lines.append('            arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())')
    lines.append('            text :@KernelLmx (cast: (@KernelLmx) Literal\\arena_bytes_count\\text(arena source Memory\\text\\measure(source)))')
    lines.append('            graph :@KernelLmx sys.fromLmx(arena text)')
    lines.append('            if: graph = 0')
    lines.append('                return: 0')
    lines.append('            made :@KernelLmx sys.translate(graph)')
    lines.append('            if: made = 0 || graph\\parent != 0')
    lines.append('                return: 0')
    lines.append('            answer :@SysTranslateFields (cast: (@SysTranslateFields) made\\storage)')
    lines.append('            if: answer\\l1 != 0 || length(answer\\errors) != rows')
    lines.append('                return: 0')
    lines.append('            if: rows != 0U')
    lines.append('                slots :@@ (cast: (@@) answer\\errors\\storage)')
    lines.append('                first :@SysDiagnosticFields (cast: (@SysDiagnosticFields) (cast: (@KernelLmx) slots[0])\\storage)')
    lines.append('                if: first\\fault != number || first\\rule = 0')
    lines.append('                    return: 0')
    lines.append('            return: 1')
    lines.append('    ---')
    lines.append('    return: int')
    lines.append('    run:')
    lines.append('        bad :int 0')
    for k, case, file_name, entry, source in checks:
        bit = 1 << k
        lines.append('        # %d: %s (%s), expected one error with the number 11' % (k, case, file_name))
        lines.append('        if: TranslateRefusals\\one\\ask(%s, 1U, 11) != 1' % lmx_string(source))
        lines.append('            bad := bad + %d' % bit)
    lines.append('        return: bad')
    lines.append('end: TranslateRefusals')
    with open(OUT, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(lines) + '\n')
    with open(ROW, 'w', encoding='utf-8', newline='\n') as f:
        f.write('case\ttest file\tentry\texpected exit\tnote\n')
        f.write('translate_refusals\ttranslate_refusals.lm2\tTranslateRefusals\\run\t0\tthe first ten refused:11 rows asked of sys.translate (one error, number 11 each)\n')
    print('written', OUT, len(lines), 'lines;', ROW)


if __name__ == '__main__':
    main()
