#!/usr/bin/env python3
# finally, the flag of a scope (mac-sonnet, 27 December 2026): `python3 -I apply.py KERNELFOLDER`. Lays over finally2 (dev/k3-work/mac-sonnet/finally2).
import sys, pathlib
p = pathlib.Path(sys.argv[1]) / 'walk.lm2'
s = p.read_text(encoding='utf-8')
def one(old, new):
    global s
    assert s.count(old) == 1, (old[:100], s.count(old))
    s = s.replace(old, new)
one(r'''                if: buffer = 0
                    return: 2
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
''', r'''                if: buffer = 0
                    return: 2
                # the action runs only where the statement was reached: a failure before it may jump to a handler that stands behind it, inside these lines
                state\array_serial := state\array_serial + 1U
                flag :size_t state\array_serial
                if: state\heads = 0
                    state\heads := LowerOut\to_ref_text\new()
                if: state\heads = 0 || LowerOut\text_word_to_int\add(state\heads "    lm_fr") != 0 || LowerOut\text_number_to_int\write(state\heads flag) != 0 || LowerOut\text_word_to_int\add(state\heads " :int 0\n") != 0
                    return: 2
                if: LowerOut\text_word_to_int\add(buffer "    if: lm_fr") != 0 || LowerOut\text_number_to_int\write(buffer flag) != 0 || LowerOut\text_word_to_int\add(buffer " != 0\n        lm_fr") != 0 || LowerOut\text_number_to_int\write(buffer flag) != 0 || LowerOut\text_word_to_int\add(buffer " := 0\n") != 0
                    return: 2
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
''')
one(r'''                    one_made :int Walk\state_slot_indent_text_to_int_piece\statement(state inner_cells + step 4U buffer)
''', r'''                    one_made :int Walk\state_slot_indent_text_to_int_piece\statement(state inner_cells + step 8U buffer)
''')
one(r'''                state\fin_count := number + 1U
                state\done_list := 0
                next_at :size_t at + 1U
''', r'''                state\fin_count := number + 1U
                state\done_list := 0
                if: LowerOut\text_count_to_int\spaces(text indent) != 0 || LowerOut\text_word_to_int\add(text "lm_fr") != 0 || LowerOut\text_number_to_int\write(text flag) != 0 || LowerOut\text_word_to_int\add(text " := 1\n") != 0
                    return: 2
                next_at :size_t at + 1U
''')
p.write_text(s, encoding='utf-8', newline='\n')
print('finally-flag laid')
