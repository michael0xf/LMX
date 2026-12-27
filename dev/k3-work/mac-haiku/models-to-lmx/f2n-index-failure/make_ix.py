#!/usr/bin/env python3
# make_ix.py (mac-haiku, 27 December 2026): the narrowing that opus asked for the case f2_14 (cells[5]++ answers 1 on the compiled road,
# the interpreter fails). Five forms of an index out of range, each with an index the compiler cannot know (a variable i) and with the
# number 5, each under a catch of `interpreter` and once without a catcher: 20 programs. The expected value comes from the book, not
# from the kernel: LMX_semantics.en.md line 2137, an index out of range fails with the implicit `interpreter` failure in L3, in the
# L2 interpreter and in compiled L2; the failure is taken by the catch (acceptance row array_dynamic_refused: catch, interpreter, 42).
# So a catch program expects 99 (the value its handler returns), a program without a catcher expects a refusal.
# Also the probe for f1_10 with a written second branch (opus): chosen :int (1 ? 42 : (5 + 6)), expected 42.
# Writes programs/, twins/, EXPECTED.tsv and MANIFEST.tsv. Run from the repository root:
#   python3 -B dev/k3-work/mac-haiku/models-to-lmx/f2n-index-failure/make_ix.py
import pathlib

M = pathlib.Path('dev/k3-work/mac-haiku/models-to-lmx/f2n-index-failure')
P, TW = M / 'programs', M / 'twins'
P.mkdir(parents=True, exist_ok=True)
TW.mkdir(parents=True, exist_ok=True)

FORMS = {
    # form key: (statement lines, result expression)
    'read': ('        value :int cells[{i}]\n', 'value'),
    'write': ('        cells[{i}] := 1\n', '1'),
    'compound': ('        cells[{i}] += 1\n', '1'),
    'incr': ('        y :int (cells[{i}]++)\n', 'y'),
    'addr': ('        p :@int @cells[{i}]\n', '1'),
}
INDEX = {'var': 'i', 'lit': '5'}
SOURCE = 'docs/spec/examples/expression_slices'  # the same idea appears in the slice examples; the programs are written here


def program(name, form, index, catch):
    statement, result = FORMS[form]
    cls = f'Ix{form.capitalize()}{index.capitalize()}{"Catch" if catch else "Plain"}'
    body = (
        f'# {name}; book LMX_semantics.en.md:2137 (an index out of range fails with the implicit interpreter failure, in\n'
        f'# L3, the L2 interpreter and compiled L2); form {form}, index {index} ({"a variable the compiler cannot know" if index == "var" else "the number 5"}),\n'
        f'# {"under a catch of interpreter (the handler returns 99)" if catch else "with no catcher"}\n'
        'include: "<stddef.h>"\n\n'
        f'{cls}:\n'
        '    import: @layout\n'
        '    return: int\n'
        '    run:\n'
        '        cells :[2]int [3 11]\n'
        '        i :int 5\n'
        + statement.format(i=INDEX[index])
    )
    if catch:
        body += '        catch:\n            interpreter:\n                return: 99\n'
    body += f'        return: {result}\nend: {cls}\n'
    return body, cls


def main():
    expected, manifest = ['program\texpected'], ['program\tform\tindex\tcatch\tcontract\texpected']
    names = []
    for form in FORMS:
        for index in INDEX:
            for catch in (True, False):
                name = f'ix_{form}_{index}_{"catch" if catch else "plain"}'
                text, cls = program(name, form, index, catch)
                (P / f'{name}.lm2').write_text(text, encoding='utf-8', newline='\n')
                twin = '\n'.join(line for line in text.split('\n') if not line.startswith('end: '))
                (TW / f'{name}.lm3').write_text(twin, encoding='utf-8', newline='\n')
                value = '99' if catch else 'refusal'
                expected.append(f'{name}\t{value}')
                manifest.append('\t'.join([name, form, index, 'catch' if catch else 'plain',
                                           'LMX_semantics.en.md:2137', value]))
                names.append(name)
    # the probe for f1_10 with a written second branch (opus: if this is refused too, write to him)
    probe = ('# f1p_10_written_branch; file 1 case f1_10 with a branch that is written: 1 ? 42 : (5 + 6) is 42 (example 005 with the\n'
             '# depth form replaced by a written sum, to see whether the refusal comes only from the unwritten .(...)+)\n'
             'Probe:\n    chosen :int (1 ? 42 : (5 + 6))\n    return: int\n    run:\n        return: chosen\nend: Probe\n')
    (P / 'f1p_10_written_branch.lm2').write_text(probe, encoding='utf-8', newline='\n')
    (TW / 'f1p_10_written_branch.lm3').write_text(
        '\n'.join(line for line in probe.split('\n') if not line.startswith('end: ')), encoding='utf-8', newline='\n')
    expected.append('f1p_10_written_branch\t42')
    manifest.append('\t'.join(['f1p_10_written_branch', '-', '-', '-', 'examples/expression_slices 005, with the other branch written', '42']))
    (M / 'EXPECTED.tsv').write_text('\n'.join(expected) + '\n', encoding='utf-8', newline='\n')
    (M / 'MANIFEST.tsv').write_text('\n'.join(manifest) + '\n', encoding='utf-8', newline='\n')
    print('programs:', len(names) + 1)


if __name__ == '__main__':
    main()
