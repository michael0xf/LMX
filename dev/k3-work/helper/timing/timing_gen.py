#!/usr/bin/env python3
"""timing_gen.py (helper, 23 December 2026; the timing part of sonnet's request SYS-TRANSLATE-REFUSALS-1 for Opus).

Writes timing_asked.lm2: one running program that asks sys.translate ten times, each call one\\ask of the same source (the whole
test file refused_two_values.lm2 with its entry called at the end), the method of translate_asked.lm2 and translate_refusals.lm2.
The time of each call is printed in whole milliseconds: Clock\\ulong\\now() (lmx-dev/kernel-3/kernel/clock.lm2) reads milliseconds,
so a call shorter than a millisecond shows as 0. The program returns 0 when every call answers one error with the number 11;
otherwise it returns the number of the first call that does not (1 to 10). Nothing is adjusted to a result.

Writes rows.tsv (one row for the run driver) next to it. Sources are read from lmx-dev/kernel-3/tests in the main checkout.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, '..', '..', '..'))
TESTS = os.path.join(REPO, 'lmx-dev', 'kernel-3', 'tests')
OUT = os.path.join(HERE, 'timing_asked.lm2')
ROW = os.path.join(HERE, 'rows.tsv')
SOURCE_FILE = 'refused_two_values.lm2'
SOURCE_ROOT = 'RefusedTwo'
CALLS = 10


def lmx_string(text):
    assert '\r' not in text
    body = text.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n')
    return '"' + body + '"'


def main():
    with open(os.path.join(TESTS, SOURCE_FILE), encoding='utf-8', newline='') as f:
        text = f.read()
    if not text.endswith('\n'):
        text += '\n'
    source = text + SOURCE_ROOT + '\\run()\n'
    src = lmx_string(source)
    lines = []
    lines.append('include: "<stddef.h>"')
    lines.append('')
    lines.append('# the time of sys.translate\'s first, second and tenth call in one running program (sonnet\'s request SYS-TRANSLATE-REFUSALS-1,')
    lines.append('# the timing part): ten calls of one\\ask on the same refused:11 source (refused_two_values.lm2 with its entry called). The time')
    lines.append('# of each call is printed in whole milliseconds (Clock\\ulong\\now(), clock.lm2). The program returns 0 when every call answers')
    lines.append('# one error with the number 11; otherwise it returns the number of the first call that does not.')
    lines.append('TimingAsked:')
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
    lines.append('        t0 :ulong Clock\\ulong\\now()')
    for k in range(1, CALLS + 1):
        lines.append('        if: TimingAsked\\one\\ask(%s, 1U, 11) != 1' % src)
        lines.append('            return: %d' % k)
        lines.append('        t%d :ulong Clock\\ulong\\now()' % k)
        lines.append('        Platform\\text_code\\line("call %d ms", (cast: (int) (t%d - t%d)))' % (k, k, k - 1))
    lines.append('        return: 0')
    lines.append('end: TimingAsked')
    with open(OUT, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(lines) + '\n')
    with open(ROW, 'w', encoding='utf-8', newline='\n') as f:
        f.write('case\tfile\tentry\texpected\tnote\n')
        f.write('timing\ttiming_asked.lm2\tTimingAsked\\run\t0\tten calls of one\\ask, each printed in whole milliseconds\n')
    print('written', OUT, len(lines), 'lines;', ROW)


if __name__ == '__main__':
    main()
