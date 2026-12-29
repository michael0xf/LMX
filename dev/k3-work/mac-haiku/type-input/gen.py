#!/usr/bin/env python3
# mac-haiku, type-input (opus's probe for fable_pc, 29 December 2026): a method that declares depth, called in the forms of the book.
# Texts only; no runs until mac's release table is done. Book: html/LMX_semantics.en.md 6.2 (line 642: the same holds for depth) and
# 6.2.4 (lines 712-727): "An absent modifier retains the selected method's default"; "depth := n is the last argument"; "A method without
# a depth input rejects this call"; "A visible name depth alone does not affect traversal". The method form is the examples' form: a group
# with its inputs, and the method of.
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[3]
BLOCK = ROOT / 'dev/k3-work/mac-haiku/group-literal/programs/literal_merge_char_letter.lm2'
OUT = HERE / 'programs'
HEAD = 'include: "<stddef.h>"\n\n'
PICK = ('Pick:\n    a :int\n    b :int\n    depth :int 5\n    return: int\n    of:\n'
        '        return: a * 10 + b + depth\n')
PICK_ND = ('PickNd:\n    a :int\n    b :int\n    depth :int\n    return: int\n    of:\n'
           '        return: a * 10 + b + depth\n')
PLAIN = ('Plain:\n    a :int\n    b :int\n    return: int\n    of:\n'
         '        return: a * 10 + b\n')
# name, the group, the run lines, the expected value (or refused), the note
CASES = [
    ('depth_default', PICK, ['return: Pick\\of(1 2)'], '17',
     'no depth in the call: the method default 5 is kept (6.2.4)'),
    ('depth_name', PICK, ['return: Pick\\of(1 2 depth := 1)'], '13',
     'depth := 1 by name, the last argument'),
    ('depth_position', PICK, ['return: Pick\\of(1 2 1)'], '13',
     'depth by position: the third input of the declaration'),
    ('depth_caller_frame', PICK, ['depth :int 7', 'return: Pick\\of(1 2)'], '17',
     'the caller has depth 7 in its frame; 6.2.4: a visible name depth alone does not affect traversal'),
    ('depth_no_default', PICK_ND, ['return: PickNd\\of(1 2)'], 'the kernel message, word for word',
     'the method declares depth with no default: no expectation, the kernel message is recorded'),
    ('depth_no_input', PLAIN, ['return: Plain\\of(1 2 depth := 1)'], 'refused',
     'the method has no depth input: 6.2.4 rejects the call'),
]


def probe(lines):
    return 'Probe:\n    return: int\n    run:\n' + ''.join('        ' + line + '\n' for line in lines)


def block():
    text = BLOCK.read_text(encoding='utf-8')
    return text[text.index('BookDriver:'):].rstrip('\n') + '\n'


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rows = ['# name\tfile\tentry\texpected\tnote']
    for name, group, lines, expected, note in CASES:
        body = HEAD + group + '\n' + probe(lines)
        (OUT / f'{name}.lm2').write_text(body + 'end: Probe\n', encoding='utf-8')
        (OUT / f'{name}_letter.lm2').write_text(body + '\n' + block(), encoding='utf-8')
        tr = 'refused:11' if expected == 'refused' else expected
        lt = '126' if expected == 'refused' else expected
        rows.append(f'{name}_translator\tprograms/{name}.lm2\tProbe\\run\t{tr}\t{note}')
        rows.append(f'{name}_letter\tprograms/{name}_letter.lm2\t-\t{lt}\t{note}; the letter road')
    (HERE / 'ROWS.tsv').write_text('\n'.join(rows) + '\n', encoding='utf-8')
    print('written', 2 * len(CASES), 'programs,', len(rows) - 1, 'rows')


if __name__ == '__main__':
    main()
