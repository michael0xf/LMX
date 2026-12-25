# apply.py KERNELFOLDER: in a group assignment a value at the place of an Array fills every element, `(a n) := (n 9)`, as the single assignment does (mac-opus's list,
# group_fill). interpreter.lm2; over 204 (10c3b39fc)
import sys, os

path = os.path.join(sys.argv[1], 'interpreter.lm2')
text = open(path, encoding='utf-8').read()

old = '''                            if: Interpreter\\state_type_to_ref_lmx\\element(state of_record) != 0 && Interpreter\\state_type_to_ref_lmx\\element(state (held + at)\\type) != 0
                                flow := Interpreter\\state_destination_source_to_int\\assigned(state record (cast: (@byte) (cast: (uintptr_t) (held + at)\\magnitude)))
                            else:
                                flow := Interpreter\\state_type_record_value_to_int\\stored(state of_record record held + at)
                            ---
'''
assert text.count(old) == 1, text.count(old)
new = '''                            if: Interpreter\\state_type_to_ref_lmx\\element(state of_record) != 0 && Interpreter\\state_type_to_ref_lmx\\element(state (held + at)\\type) != 0
                                flow := Interpreter\\state_destination_source_to_int\\assigned(state record (cast: (@byte) (cast: (uintptr_t) (held + at)\\magnitude)))
                            else:
                                if: Interpreter\\state_type_to_ref_lmx\\element(state of_record) != 0
                                    filled :@KernelLmx (cast: (@KernelLmx) record)
                                    each :@KernelLmx Interpreter\\state_type_to_ref_lmx\\element(state of_record)
                                    base :@byte (cast: (@byte) filled\\storage)
                                    width :size_t Types\\item\\bytes(each)
                                    i :size_t 0U
                                    while: i < length(filled) && flow = Interpreter\\flows\\next
                                        flow := Interpreter\\state_type_record_value_to_int\\stored(state each base + i * width held + at)
                                        i := i + 1U
                                else:
                                    flow := Interpreter\\state_type_record_value_to_int\\stored(state of_record record held + at)
                            ---
'''
text = text.replace(old, new)
open(path, 'w', encoding='utf-8').write(text)
print('interp-fill', 1)
