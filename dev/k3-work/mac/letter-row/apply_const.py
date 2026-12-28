"""`filled`: an input declared under `const:` is an input like any other (a letter fills it); over apply_filled.py and apply_convert.py.

Usage: python3 -I apply_const.py TREE
"""
import pathlib
import sys

p = pathlib.Path(sys.argv[1]) / 'lmx-dev/kernel-3/kernel/calls.lm2'
b = p.read_bytes()
s = b.decode('utf-8').replace('\r\n', '\n')


def edit(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:120])
    s = s.replace(old, new)


edit('if: Printer\\arena_name_word\\equals(arena word "required") != 0\n',
     'if: Printer\\arena_name_word\\equals(arena word "required") != 0 || Printer\\arena_name_word\\equals(arena word "const") != 0\n')
edit('Printer\\arena_name_word\\equals(arena word "context") != 0 || Printer\\arena_name_word\\equals(arena word "const") != 0 || ',
     'Printer\\arena_name_word\\equals(arena word "context") != 0 || ')
p.write_bytes(s.replace('\n', '\r\n' if b'\r\n' in b else '\n').encode('utf-8'))
print('applied const')
