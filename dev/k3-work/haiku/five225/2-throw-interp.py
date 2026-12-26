# apply_throw_interp.py (throw-225, kernel 223): the interpreter delivers a failure's payload to a catch place with `state_type_value_to_ref_byte\record` (interpreter.lm2 :7193). That conversion is for scalar TYPEs only (`Static\arena_type_to_int\scalar`, interpreter.lm2 :3669), so an Array place (`reason :[]char`) gets no record and the catch is refused at :7195 ("a place of this TYPE is not interpreted yet"). An Array place takes the handed value as a copy of its elements, of the value's own length, in `state_type_value_to_ref_byte_handed\place` (interpreter.lm2 :3708-3754); this block uses that conversion for Array places only (element of the place's TYPE != 0). Scalar and Structure places keep the refusal.
# One anchored block in interpreter.lm2 (state_container_to_int, filled). Not part of walk.lm2. The old text occurs once in the base interpreter; the new text is checked first; a second run changes nothing.
# Usage: python apply_throw_interp.py PATH/TO/a/folder/that/holds/interpreter.lm2
import os, sys

OLD = r'''                            record :@byte Interpreter\state_type_value_to_ref_byte\record(state type state\payload + number)
                            if: record = 0
                                return: Interpreter\state_rule_to_int\refuse(state "a place of this TYPE is not interpreted yet")
'''

NEW = r'''                            record :@byte Interpreter\state_type_value_to_ref_byte\record(state type state\payload + number)
                            # an Array place (its TYPE has an element; the record above gives none to a non-scalar TYPE) takes the handed value as a copy of its elements, of the value's own length: state_type_value_to_ref_byte_handed, as an Array input takes it (LMX_semantics 10.3.3); other places keep the refusal below
                            if: record = 0 && Interpreter\state_type_to_ref_lmx\element(state type) != 0
                                record := Interpreter\state_type_value_to_ref_byte_handed\place(state type state\payload + number)
                            if: record = 0
                                return: Interpreter\state_rule_to_int\refuse(state "a place of this TYPE is not interpreted yet")
'''

path = os.path.join(sys.argv[1], 'interpreter.lm2')
text = open(path, encoding='utf-8', newline='').read()
if text.count(NEW) >= 1:
    print('already applied; nothing changed')
else:
    count = text.count(OLD)
    assert count == 1, f'old text occurs {count} times, expected 1'
    text = text.replace(OLD, NEW)
    open(path, 'w', encoding='utf-8', newline='').write(text)
    print('applied 1 of 1 blocks to', path)
