"""`lm_g<N>` named twice in one method (mac, for 231; docs/spec/examples/array_expressions/place_rotation).

The temporaries of a group assignment are numbered by `array_serial`; the Structure made by `return: (x y …)` and the Structure that keeps a returned group were numbered by
`heads_serial`, and both wrote `lm_g<N>`: a method with a rotation and then `return: (a b c)` declared `lm_g1` twice. Both now take their number from `array_serial`.

Usage: python3 -I apply.py KERNELFOLDER
"""
import pathlib
import sys

p = pathlib.Path(sys.argv[1]) / 'walk.lm2'
b = p.read_bytes()
s = b.decode('utf-8').replace('\r\n', '\n')

written = '''                state\\heads_serial := state\\heads_serial + 1U
                serial :size_t state\\heads_serial
                made_call :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state "RuntimeRecords" "arena_parent_count" "create_shape")
'''
assert s.count(written) == 1, s.count(written)
s = s.replace(written, '''                state\\array_serial := state\\array_serial + 1U
                serial :size_t state\\array_serial
                made_call :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state "RuntimeRecords" "arena_parent_count" "create_shape")
''')

kept = '''                state\\heads_serial := state\\heads_serial + 1U
                serial :size_t state\\heads_serial
                LowerOut\\text_count_to_int\\spaces(text indent)
                if: LowerOut\\text_word_to_int\\add(text "lm_g") != 0'''
assert s.count(kept) == 1, s.count(kept)
s = s.replace(kept, '''                state\\array_serial := state\\array_serial + 1U
                serial :size_t state\\array_serial
                LowerOut\\text_count_to_int\\spaces(text indent)
                if: LowerOut\\text_word_to_int\\add(text "lm_g") != 0''')
p.write_bytes(s.replace('\n', '\r\n' if b'\r\n' in b else '\n').encode('utf-8'))
