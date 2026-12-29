#!/usr/bin/env python3
# mac-haiku, ptraxes (mac-numbers' request): a pointer to an array in several axes, at three places (input, in place, result),
# in four forms each: ok (the same shape), open (the first axis open, the same known axes), bad (another shape), openbad (an open
# axis with another known axis). Each form on three roads: the translator (name), the letter road (name_letter, BookDriver)
# and the interpreter text (name_interp, the same text through the gives wrapper, as the arraytarget i_ rows).
# The forms follow arraytarget (at_call, at_decl, at_return and their i_ texts); only the shapes are new.
#
#   python3 gen.py        writes programs/ (36 programs) and ROWS.tsv; it changes nothing else
#
# Data: b :[3][2]int [11 12 13 14 15 16], so b[2][1] = 16 and b[0][0] = 11; each ok form returns 16 * 10 + 11 = 171.
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[3]
ARRAYTARGET = ROOT / 'dev/k3-work/mac-haiku/arraytarget/tests'
INPUTAXES = ROOT / 'dev/k3-work/mac-haiku/inputaxes/tests'
BLOCK_SRC = ROOT / 'dev/k3-work/mac-haiku/group-literal/programs/literal_merge_char_letter.lm2'
OUT = HERE / 'programs'
VALUE = 171
ENTRY_OK_TEXT = ARRAYTARGET / 'i_assign.lm2'
ENTRY_BAD_TEXT = INPUTAXES / 'array_axes_decl_refused_interp.lm2'

KINDS = {
    # kind: (input parameter shape, pointer shape in place, result parameter shape, result shape, note)
    'ok': ('[3][2]int', '@[3][2]int', '@[3][2]int', '[3][2]int', 'the same shape as b'),
    'open': ('[][2]int', '@[][2]int', '@[][2]int', '[3][2]int', 'the first axis open, the second known as in b'),
    'bad': ('[2][3]int', '@[2][3]int', '@[3][2]int', '[2][3]int', 'another shape: the written axes differ in order'),
    'openbad': ('[][3]int', '@[][3]int', '@[][3]int', '[3][2]int', 'an open axis with a known second axis that differs'),
}
DATA = 'b :[3][2]int [11 12 13 14 15 16]'
PLACE_NAME = {'in': 'input (the call)', 'decl': 'in place (the declaration)', 'res': 'result (the return)'}


def program(place, kind):
    v_in, p_in, p_res, r_res, note = KINDS[kind]
    if place == 'in':
        take = f'Take:\n    v :{v_in}\n    return: int\n    of:\n        return: v[2][1] * 10 + v[0][0]\n'
        body = (f'        {DATA}\n        u :@[3][2]int @b\n'
                f'        return: Take\\of(u@)\n')
    elif place == 'decl':
        take = ''
        body = (f'        {DATA}\n        u :{p_in} @b\n'
                f'        c :[3][2]int\n        c := u@\n'
                f'        return: c[2][1] * 10 + c[0][0]\n')
    else:  # res
        take = f'Give:\n    u :{p_res}\n    return: {r_res}\n    of:\n        return: u@\n'
        body = (f'        {DATA}\n        u :@[3][2]int @b\n'
                f'        c :[3][2]int\n        c := Give\\of(u)\n'
                f'        return: c[2][1] * 10 + c[0][0]\n')
    head = f'# ptraxes_{place}_{kind}: a pointer to an array in several axes, {PLACE_NAME[place]}, {kind}: {note}\n'
    probe = ('Probe:\n    return: int\n    run:\n        throws: copy(@`:=`\\throws)\n' + body + 'end: Probe\n')
    return head + take + probe


def letter_of(text):
    block = BLOCK_SRC.read_text(encoding='utf-8')
    block = block[block.index('BookDriver:'):]
    body = text.replace('end: Probe\n', '')
    return body.rstrip('\n') + '\n\n' + block.rstrip('\n') + '\n'


def text_of(text):
    """The program as text for the interpreter: no header comment, no includes, no throws, Probe renamed to P."""
    lines = []
    for line in text.split('\n'):
        if line.startswith('#') or line.startswith('include:') or line.startswith('end: Probe'):
            continue
        if 'throws:' in line:
            continue
        lines.append(line.replace('Probe:', 'P:'))
    return '\n'.join(lines).strip('\n') + '\n'


def escape(s):
    return s.replace('\\', '\\\\').replace('\n', '\\n').replace('"', '\\"')


def interp_ok(text):
    prefix = ENTRY_OK_TEXT.read_text(encoding='utf-8')
    prefix = prefix[:prefix.index('    run:\n')]
    prefix = prefix.split('\n', 1)[1]          # drop the old header comment
    run = ('    run:\n        if: ArrayTargetInterp\\text_expected\\gives("' + escape(text_of(text)) +
           f'", (cast: (ulonglong) {VALUE}) 0) = 0\n            return: 1\n        return: 0\n')
    return '# ptraxes interpreter text, ok: the program as a string through the gives wrapper (arraytarget i_ pattern)\n' + prefix + run


def interp_bad(text):
    prefix = ENTRY_BAD_TEXT.read_text(encoding='utf-8')
    prefix = prefix[:prefix.index('    run:\n')]
    prefix = prefix.split('\n', 1)[1]
    run = ('    run:\n        if: ArrayAxesInterp\\text_refused\\gives("' + escape(text_of(text)) +
           '") = 0\n            return: 1\n        return: 0\n')
    return '# ptraxes interpreter text, refused: the program as a string; the words of the refusal are printed\n' + prefix + run


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rows = ['# name\tfile\tentry\texpected\tnote']
    for place in ('in', 'decl', 'res'):
        for kind in KINDS:
            base = f'ptr_{place}_{kind}'
            text = program(place, kind)
            (OUT / f'{base}.lm2').write_text(text, encoding='utf-8')
            (OUT / f'{base}_letter.lm2').write_text(letter_of(text), encoding='utf-8')
            if kind in ('ok', 'open'):
                (OUT / f'{base}_interp.lm2').write_text(interp_ok(text), encoding='utf-8')
                exp_t, exp_l, exp_i, entry_i = str(VALUE), str(VALUE), '0', 'ArrayTargetInterp\\run'
                kind_note = 'ok'
            else:
                (OUT / f'{base}_interp.lm2').write_text(interp_bad(text), encoding='utf-8')
                exp_t, exp_l, exp_i, entry_i = 'refused', '126', 'refused', 'ArrayAxesInterp\\run'
                kind_note = 'refused by the translator; the code and the words are read from the run'
            note = f'{PLACE_NAME[place]}, {kind}: {KINDS[kind][4]}'
            rows.append(f'{base}\tprograms/{base}.lm2\tProbe\\run\t{exp_t}\t{note}; {kind_note}')
            rows.append(f'{base}_letter\tprograms/{base}_letter.lm2\t-\t{exp_l}\t{note}; the letter road (BookDriver)')
            rows.append(f'{base}_interp\tprograms/{base}_interp.lm2\t{entry_i}\t{exp_i}\t{note}; the same text on the interpreter road')
    (HERE / 'ROWS.tsv').write_text('\n'.join(rows) + '\n', encoding='utf-8')
    print('written', len(list(OUT.glob('*.lm2'))), 'programs and', len(rows) - 1, 'rows')


if __name__ == '__main__':
    main()
