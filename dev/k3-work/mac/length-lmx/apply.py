# `length` of a place of TYPE `lmx` (mac, 26 December 2026; s1913/01b, opus): `lmx` is a pointer to any Structure (the author, 23 December), so `length` asks the
# Structure while the program runs, as of `p :@Point`; the interpreter did so already. apply.py KERNELFOLDER
import os, sys
p = os.path.join(sys.argv[1], 'walk.lm2')
s = open(p, encoding='utf-8', newline='').read()
old = '''                                if: length_pointed = 0 || Walk\\arena_type_to_int\\structure(arena length_pointed) = 0
                                    length_unfit := 1
'''
new = '''                                # `lmx` names no model: the Structure it holds is asked while running
                                if: state\\found != Types\\arena_to_ref_lmx\\lmx_pointer(arena) && (length_pointed = 0 || Walk\\arena_type_to_int\\structure(arena length_pointed) = 0)
                                    length_unfit := 1
'''
assert s.count(old) == 1, s.count(old)
open(p, 'w', encoding='utf-8', newline='').write(s.replace(old, new))
print('length of lmx: walk')
