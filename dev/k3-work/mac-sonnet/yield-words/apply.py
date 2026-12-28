#!/usr/bin/env python3
# one size of the words for every `yield` of a method that holds a loop (mac-sonnet, 28 December 2026): `python3 -I apply.py KERNELFOLDER`. Over join229.
import sys, pathlib, shutil
K = pathlib.Path(sys.argv[1])

def lay(name, old, new, count=1):
    p = K / name
    s = p.read_text(encoding='utf-8')
    assert s.count(old) == count, (name, old[:120], s.count(old))
    p.write_text(s.replace(old, new), encoding='utf-8', newline='\n')

lay('walk.lm2', r"""                flags :int Walk\state_size_to_int_loop_mark\counted(state)
                if: LowerOut\text_word_to_int\add(text "lm_yn, ") != 0 || LowerOut\text_number_to_int\write(text 3U + 2U * (count + (cast: (size_t) flags))) != 0""", r"""                # one size for every `yield` of the method: the flags of its loops follow the places (at most 32, loop_marks), and a size by the loops open at each `yield` would make
                # the words anew at each resumption of a method whose `yield` stand at other depths of loops
                reserve :size_t 0U
                if: Walk\state_list_word_to_int_yield\holds(state state\method "for") != 0 || Walk\state_list_word_to_int_yield\holds(state state\method "until") != 0
                    reserve := 32U
                if: LowerOut\text_word_to_int\add(text "lm_yn, ") != 0 || LowerOut\text_number_to_int\write(text 3U + 2U * (count + reserve)) != 0""")

here = pathlib.Path(__file__).resolve().parent
for f in sorted((here / 'kernel-3' / 'tests').glob('*.lm2')):
    shutil.copyfile(f, K.parent / 'tests' / f.name)
print('yield-words laid')
