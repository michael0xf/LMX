#!/usr/bin/env python3
# finally, over 4a: the records of the owners at a landing (mac-sonnet, 27 December 2026): `python3 -I apply.py KERNELFOLDER`. Lays over finally4a
# in a kernel that has mac-opus's owner-record.
import sys, pathlib
K = pathlib.Path(sys.argv[1])

def lay(name, old, new):
    p = K / name
    s = p.read_text(encoding='utf-8')
    assert s.count(old) == 1, (name, old[:100], s.count(old))
    p.write_text(s.replace(old, new), encoding='utf-8', newline='\n')

# the top of the records is taken before the landing is set, as a guard of `catch:` takes it
lay('walk.lm2', r'''                if: LowerOut\text_word_to_int\add(text "()\n") != 0
                    return: 2
                LowerOut\text_count_to_int\spaces(text indent)
                if: LowerOut\text_word_to_int\add(text "lm_fp") != 0''', r'''                if: LowerOut\text_word_to_int\add(text "()\n") != 0
                    return: 2
                LowerOut\text_count_to_int\spaces(text indent)
                if: LowerOut\text_word_to_int\add(text "lm_fo") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_word_to_int\add(text " :@ ") != 0
                    return: 2
                if: Walk\state_text_text_text_to_int_finally\called(state "owners_to_ref" "top" text) != 0
                    return: 1
                if: LowerOut\text_word_to_int\add(text "(lm_fh") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_word_to_int\add(text ")\n") != 0
                    return: 2
                LowerOut\text_count_to_int\spaces(text indent)
                if: LowerOut\text_word_to_int\add(text "lm_fp") != 0''')
# and given back at the landing: what was linked by the methods that were leapt over is no more
lay('walk.lm2', r'''                if: Walk\state_number_indent_text_to_int_finally\paste(state number inner text) != 0
                    return: 2
                LowerOut\text_count_to_int\spaces(text inner)
                if: Walk\state_text_text_text_to_int_finally\called(state "raise_to_int" "failed" text) != 0''', r'''                LowerOut\text_count_to_int\spaces(text inner)
                if: Walk\state_text_text_text_to_int_finally\called(state "owners_to_int" "back" text) != 0
                    return: 1
                if: LowerOut\text_word_to_int\add(text "(lm_fh") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_word_to_int\add(text ", lm_fo") != 0 || LowerOut\text_number_to_int\write(text serial) != 0 || LowerOut\text_word_to_int\add(text ")\n") != 0
                    return: 2
                if: Walk\state_number_indent_text_to_int_finally\paste(state number inner text) != 0
                    return: 2
                LowerOut\text_count_to_int\spaces(text inner)
                if: Walk\state_text_text_text_to_int_finally\called(state "raise_to_int" "failed" text) != 0''')
print('finally4a-records laid')
