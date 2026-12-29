#!/usr/bin/env python3
# type-input (examples' request, 29 December 2026): the first argument is a variable that holds the type. The declaration `t :lmx type(x)`
# is the book's form (html/LMX_semantics.en.md line 2316), and the call passes it by position, as in identity(type(x) x) (line 642).
# Expected 42: x is 41, identity returns x, and 1 is added. Texts only; the run comes after mac's table.
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[3]
BLOCK = ROOT / 'dev/k3-work/mac-haiku/group-literal/programs/literal_merge_char_letter.lm2'
OUT = HERE / 'programs'
HEAD = 'include: "<stddef.h>"\n\n'
IDENTITY = 'Identity:\n    T :lmx\n    arg :T\n    return: T\n    identity:\n        return: arg\n'
PROBE = ('Probe:\n    return: int\n    run:\n        x :int 41\n        t :lmx type(x)\n'
         '        got :int Identity\\identity(t x)\n        return: got + 1\n')
NOTE = 'the type variable t :lmx type(x) passed first by position (book 2316 and 642)'


def block():
    text = BLOCK.read_text(encoding='utf-8')
    return text[text.index('BookDriver:'):].rstrip('\n') + '\n'


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    body = HEAD + IDENTITY + PROBE
    (OUT / 'ty_var.lm2').write_text(body + 'end: Probe\n', encoding='utf-8')
    (OUT / 'ty_var_letter.lm2').write_text(body + '\n' + block(), encoding='utf-8')
    rows = ['ty_var_translator\tprograms/ty_var.lm2\tProbe\\run\t42\t' + NOTE,
            'ty_var_letter\tprograms/ty_var_letter.lm2\t-\t42\t' + NOTE + '; the letter road']
    rows_file = HERE / 'ROWS.tsv'
    existing = rows_file.read_text(encoding='utf-8') if rows_file.exists() else ''
    added = [r for r in rows if r.split('\t')[0] not in existing]
    if added:
        rows_file.write_text(existing + ('' if existing.endswith('\n') or not existing else '\n') + '\n'.join(added) + '\n',
                             encoding='utf-8')
    print('written 2 programs; rows added:', len(added))


if __name__ == '__main__':
    main()
