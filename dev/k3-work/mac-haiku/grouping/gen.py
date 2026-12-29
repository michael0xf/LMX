#!/usr/bin/env python3
# mac-haiku, grouping (mac-numbers, after fable_pc and opus, 29 December 2026). The 232 rule stays: written against written is
# equal, otherwise a refusal; an open axis is asked when the program runs. No grouping is checked here: every pair with another
# form is a refusal on both roads, the flat [6]int still takes; only the words change, and they name both forms
# ("a [3][2]int Array is given to [1][3][2]int") where the element count is the same. Refused rows: words "?" until the first run.
#
# Places: declaration, assignment, input (the call), result (the return), pointer to an Array, written list.
# Both roads: the translator (name) and the letter road (name_letter, BookDriver, no end:).
#   python3 gen.py      writes programs/ and ROWS.tsv in this folder; it changes nothing else
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[3]
BLOCK_SRC = ROOT / 'dev/k3-work/mac-haiku/group-literal/programs/literal_merge_char_letter.lm2'
OUT = HERE / 'programs'
SIX = '[1 2 3 4 5 6]'
TWELVE = '[1 2 3 4 5 6 7 8 9 10 11 12]'
ZERO6 = '[0 0 0 0 0 0]'
ZERO12 = '[0 0 0 0 0 0 0 0 0 0 0 0]'
HEAD = 'Probe:\n    return: int\n    run:\n        throws: copy(@`=`\\throws)\n'


def probe(lines):
    return HEAD + ''.join('        ' + line + '\n' for line in lines) + 'end: Probe\n'


def giver(name, param, ret, arg, lines):
    """A group `name` with a parameter and a return type, then the Probe that calls it."""
    group = f'{name}:\n    u :{param}\n    return: {ret}\n    of:\n        return: u\n'
    return group + probe(lines)


TAKE = 'Take:\n    v :{shape}\n    return: int\n    of:\n        return: v[2][1] * 10 + v[0][0]\n'

# name: (kind, note, expected, program text, refused?)
ROWS = {
    'decl_takes': ('declaration', 'the same form: xs is a copy, a changes and xs does not', '61',
        probe(['a :[3][2]int ' + SIX, 'xs :[3][2]int a', 'a[0][0] := 9', 'return: xs[2][1] * 10 + xs[0][0]'])),
    'decl_flat_takes': ('declaration', 'a flat [6]int still takes into [3][2]', '61',
        probe(['a :[6]int ' + SIX, 'xs :[3][2]int a', 'return: xs[2][1] * 10 + xs[0][0]'])),
    'decl_open_takes': ('declaration', 'an open first axis; its extent is asked when the program runs (3 from a)', '61',
        probe(['a :[3][2]int ' + SIX, 'xs :[][2]int a', 'return: xs[2][1] * 10 + xs[0][0]'])),
    'asg_takes': ('assignment', 'the same form', '61',
        probe(['a :[3][2]int ' + SIX, 'xs :[3][2]int ' + ZERO6, 'xs := a', 'a[0][0] := 9', 'return: xs[2][1] * 10 + xs[0][0]'])),
    'in_takes': ('input', 'the same form, by the call', '61', TAKE.format(shape='[3][2]int') + probe(
        ['a :[3][2]int ' + SIX, 'return: Take\\of(a)'])),
    'res_takes': ('result', 'the same form, returned', '61', giver('Give', '[3][2]int', '[3][2]int', None, [
        'a :[3][2]int ' + SIX, 'xs :[3][2]int', 'xs := Give\\of(a)', 'return: xs[2][1] * 10 + xs[0][0]'])),
    'ptr_takes': ('pointer to an Array', 'the same form: the pointer is copied by u@', '61',
        probe(['a :[3][2]int ' + SIX, 'u :@[3][2]int @a', 'xs :[3][2]int u@', 'return: xs[2][1] * 10 + xs[0][0]'])),
    'list_takes': ('written list', 'six written values fill [3][2]', '61',
        probe(['xs :[3][2]int ' + SIX, 'return: xs[2][1] * 10 + xs[0][0]'])),
    'decl_form_refused': ('declaration', 'the same count, another form: [1][3][2] from [3][2]', 'refused',
        probe(['a :[3][2]int ' + SIX, 'xs :[1][3][2]int a', 'return: xs[0][2][1]'])),
    'decl_form12_refused': ('declaration', 'the same count (12), another form: [3][4] from [2][3][2]', 'refused',
        probe(['a :[2][3][2]int ' + TWELVE, 'xs :[3][4]int a', 'return: xs[0][0]'])),
    'decl_six_refused': ('declaration', 'the same count (12): [2][3][2] from [6][2]', 'refused',
        probe(['a :[6][2]int ' + TWELVE, 'xs :[2][3][2]int a', 'return: xs[0][0][0]'])),
    'decl_six_back_refused': ('declaration', 'the same count (12): [6][2] from [2][3][2]', 'refused',
        probe(['a :[2][3][2]int ' + TWELVE, 'xs :[6][2]int a', 'return: xs[0][0]'])),
    'decl_26_refused': ('declaration', 'the same count (12): [2][6] from [4][3]', 'refused',
        probe(['a :[4][3]int ' + TWELVE, 'xs :[2][6]int a', 'return: xs[0][0]'])),
    'decl_32_refused': ('declaration', 'the same count (6): [3][2] from [2][3]', 'refused',
        probe(['a :[2][3]int ' + SIX, 'xs :[3][2]int a', 'return: xs[0][0]'])),
    'decl_count_refused': ('declaration', 'another count (6 and 4): the numbers of the count are the words', 'refused',
        probe(['a :[2][2]int [1 2 3 4]', 'xs :[3][2]int a', 'return: xs[0][0]'])),
    'decl_open_refused': ('declaration', 'an open axis with a known second extent that differs: [][4] from [3][2]', 'refused',
        probe(['a :[3][2]int ' + SIX, 'xs :[][4]int a', 'return: xs[0][0]'])),
    'asg_form_refused': ('assignment', 'the same count (12), another form: [3][4] := [2][3][2]', 'refused',
        probe(['a :[2][3][2]int ' + TWELVE, 'xs :[3][4]int ' + ZERO12, 'xs := a', 'return: xs[0][0]'])),
    'in_form_refused': ('input', 'the same count (12), another form, by the call: [3][4] takes [2][3][2]', 'refused',
        TAKE.format(shape='[3][4]int') + probe(['a :[2][3][2]int ' + TWELVE, 'return: Take\\of(a)'])),
    'res_form_refused': ('result', 'the same count (12), another form, returned: [3][4] from [2][3][2]', 'refused',
        giver('Give', '[2][3][2]int', '[3][4]int', None, [
            'a :[2][3][2]int ' + TWELVE, 'xs :[3][4]int', 'xs := Give\\of(a)', 'return: xs[0][0]'])),
    'ptr_form_refused': ('pointer to an Array', 'the same count (12): [3][4] through u@ of [2][3][2]', 'refused',
        probe(['a :[2][3][2]int ' + TWELVE, 'u :@[2][3][2]int @a', 'xs :[3][4]int u@', 'return: xs[0][0]'])),
    'open_form_refused': ('declaration', 'an open first axis, the known axes differ: [][4] from [3][2]', 'refused',
        probe(['a :[3][2]int ' + SIX, 'xs :[][4]int a', 'return: xs[0][0]'])),
    'list_count_refused': ('written list', 'three rows into [2][3]: the count, not the form', 'refused',
        probe(['xs :[2][3]int [[1 2 3] [4 5 6] [7 8 9]]', 'return: xs[0][0]'])),
}


def letter_of(text):
    block = BLOCK_SRC.read_text(encoding='utf-8')
    block = block[block.index('BookDriver:'):]
    return text.replace('end: Probe\n', '').rstrip('\n') + '\n\n' + block.rstrip('\n') + '\n'


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rows = ['# name\tfile\tentry\texpected\tnote']
    for name, (kind, note, expected, text) in ROWS.items():
        (OUT / f'{name}.lm2').write_text(text, encoding='utf-8')
        (OUT / f'{name}_letter.lm2').write_text(letter_of(text), encoding='utf-8')
        if expected == 'refused':
            rows.append(f'{name}\tprograms/{name}.lm2\tProbe\\run\trefused:11\t{kind}: {note}; words: ? (both forms, or the counts)')
            rows.append(f'{name}_letter\tprograms/{name}_letter.lm2\t-\t126\t{kind}: {note}; the letter road; words: ?')
        else:
            rows.append(f'{name}\tprograms/{name}.lm2\tProbe\\run\t{expected}\t{kind}: {note}; takes')
            rows.append(f'{name}_letter\tprograms/{name}_letter.lm2\t-\t{expected}\t{kind}: {note}; the letter road; takes')
    (HERE / 'ROWS.tsv').write_text('\n'.join(rows) + '\n', encoding='utf-8')
    print('written', len(ROWS), 'cases:', len(rows) - 1, 'rows on two roads')


if __name__ == '__main__':
    main()
