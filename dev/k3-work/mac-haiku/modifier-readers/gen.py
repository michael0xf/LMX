#!/usr/bin/env python3
# modifier-readers (mac-haiku, 29 December 2026; mac-sonnet's request for the immutable acceptance rows): the write refusals that table 232
# does not yet check, where the node is not in its own arena: a write through an ADDRESS into a place of the kernel under `immutable`
# (kw_addr), and writes into the branch that is qualified both `independent` and `immutable` and that a Model inherits through a pointer
# field (eternal_path by a path, eternal_addr by an address). Expected: refused at translation (11) on the translator road and the sentinel
# 126 on the letter road, as the existing rows of table 232 give (kw_bare: 11; step_under_immutable_letter: 126). Book 1682 gives the
# principle: the interpreter rejects a write before it changes the value; compiled code rejects it when the target is visible.
# Texts only: nothing is run here (the runs come after mac's table 232).
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[3]
BLOCK = ROOT / 'dev/k3-work/mac-haiku/group-literal/programs/literal_merge_char_letter.lm2'
OUT = HERE / 'programs'
HEAD = 'include: "<stddef.h>"\n\n'
ETERNAL = ('independent:\n    immutable:\n        Table:\n            k :int 5\n'
            'Model:\n    n :int 7\n    table :@Table @Table\n')
CASES = [
    ('kw_addr', HEAD + 'Probe:\n    import: @layout\n    return: int\n    run:\n'
                '        ok :@int @(Thread\\status\\ok)\n        ok@ := 5\n        return: 0\n',
     'a write through an address into a place of the kernel under `immutable` (the node is not in the program\'s arena)'),
    ('eternal_path', HEAD + ETERNAL + 'Probe:\n    return: int\n    run:\n        xs :[2]Model\n'
                     '        a :@Model @xs[0]\n        a\\table\\k := 9\n        return: a\\table\\k\n',
     'a path write into the branch qualified independent and immutable, which a Model inherits through its pointer field table'),
    ('eternal_addr', HEAD + ETERNAL + 'Probe:\n    return: int\n    run:\n        xs :[2]Model\n'
                     '        a :@Model @xs[0]\n        kp :@int @(Table\\k)\n        kp@ := 9\n        return: a\\table\\k\n',
     'an address write into the same branch, taken as the address of its place Table\\k'),
]


def block():
    text = BLOCK.read_text(encoding='utf-8')
    return text[text.index('BookDriver:'):].rstrip('\n') + '\n'


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    rows = ['name\tfile\tentry\texpected\tran\tnote']
    for name, body, note in CASES:
        (OUT / (name + '.lm2')).write_text(body + 'end: Probe\n', encoding='utf-8')
        (OUT / (name + '_letter.lm2')).write_text(body + '\n' + block(), encoding='utf-8')
        rows.append('%s_translator\tprograms/%s.lm2\tProbe\\run\trefused:11\tno\t%s' % (name, name, note))
        rows.append('%s_letter\tprograms/%s_letter.lm2\t-\t126\tno\t%s; the letter road' % (name, name, note))
    (HERE / 'NEW-ROWS.tsv').write_text('\n'.join(rows) + '\n', encoding='utf-8')
    print('written', 2 * len(CASES), 'programs and', len(rows) - 1, 'rows')


if __name__ == '__main__':
    main()
