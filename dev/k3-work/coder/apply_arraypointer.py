"""Delta over apply_arrayaddress.py: on the interpreter a POINTER to an Array is not the Array. `arrayed` follows a pointer to
what it stands at, so `later := u` and `slots := others` were refused; only a name that is itself declared an Array is one.

Usage: python3 -I apply_arraypointer.py TREE   (over a tree that holds apply_arrayaddress.py)
"""
import pathlib
import sys

tree = pathlib.Path(sys.argv[1])
p = tree / 'lmx-dev/kernel-3/kernel/interpreter.lm2'
b = p.read_bytes()
s = b.decode('utf-8').replace('\r\n', '\n')


def sub(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:120])
    s = s.replace(old, new)


sub('''                                if: passed != 0 && Interpreter\\state_group_position_to_ref_lmx\\input_array(state callee\\parent target) = 0 && of_sys = 0
''', '''                                if: passed != 0 && of_sys = 0 && Interpreter\\state_group_position_to_int\\pointer_input(state callee\\parent target) != 0 && Interpreter\\state_slot_to_int_declared_array\\itself(state valued) != 0
''')
# the input that is known to be a pointer: a group of Array inputs is copied at the callee and is no pointer
sub('''            char_array:
                arena :@KernelArena state\\arena
                type :@KernelLmx Interpreter\\state_group_position_to_ref_lmx\\input_array(state group position)
''', '''            pointer_input:
                arena :@KernelArena state\\arena
                cells :@@ (cast: (@@) group\\storage)
                seen :size_t 0U
                at :size_t 0U
                while: at < length(group)
                    if: Builder\\list_place_to_int\\cell(state\\list cells + at) = Builder\\cells\\declaration
                        if: Interpreter\\state_group_label_marker_to_int\\is_type(state group Names\\arena_slot\\lookup(arena cells + at)) = 0
                            if: seen = position
                                declared :@KernelLmx 0
                                head :@KernelLmx Builder\\arena_place_declared_to_ref_lmx\\head(arena cells + at @declared)
                                # `value :T` of an automatic TYPE is resolved by the call to the TYPE of the actual: nothing is known to be a pointer
                                if: head != 0 && Interpreter\\state_group_label_marker_to_int\\is_type(state group head) != 0
                                    return: 0
                                type :@KernelLmx Records\\value\\type_of((cast: (@byte) (cells + at)@))
                                if: head != 0
                                    type := Interpreter\\state_word_to_ref_lmx\\typed(state head)
                                if: type = 0
                                    return: 1
                                return: (cast: (int) (Interpreter\\state_type_to_ref_lmx\\element(state type) = 0))
                            seen := seen + 1U
                        ---
                    at := at + 1U
                return: 0
            char_array:
                arena :@KernelArena state\\arena
                type :@KernelLmx Interpreter\\state_group_position_to_ref_lmx\\input_array(state group position)
''')
# `:=` of an Array into a place that points at an Array writes its elements there: nothing takes its address
sub('''                if: Printer\\arena_name_word\\equals(arena word ":=") != 0 && Interpreter\\state_type_slot_to_int_unaddressed\\unaddressed(state of_record cells + 1U) != 0
''', '''                copied_over :int 0
                pointee_of :@KernelLmx Interpreter\\state_type_to_ref_lmx\\behind(state of_record)
                if: pointee_of != 0 && Interpreter\\state_type_to_ref_lmx\\element(state pointee_of) != 0
                    copied_over := 1
                if: Printer\\arena_name_word\\equals(arena word ":=") != 0 && copied_over = 0 && Interpreter\\state_type_slot_to_int_unaddressed\\unaddressed(state of_record cells + 1U) != 0
''')
sub('''                return: (cast: (int) (Interpreter\\state_slot_to_ref_byte\\arrayed(state slot) != 0))
        ---
        state_destination_source_to_int:
''', '''                return: Interpreter\\state_slot_to_int_declared_array\\itself(state slot)
        ---
        # 1 where the name at slot is itself declared an Array: a pointer to one is a value of its own, and stands for what it points at only where it is read
        state_slot_to_int_declared_array:
            state :@InterpreterState
            slot :@@
            return: int
            itself:
                arena :@KernelArena state\\arena
                named :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: named = 0 || (Printer\\arena_place\\field(arena slot) != Printer\\field\\atom && (Records\\value\\type_of((cast: (@byte) slot@)) != Types\\arena_to_ref_lmx\\name(arena)))
                    return: 0
                if: Interpreter\\state_name_to_int\\selected(state named) != Interpreter\\flows\\next
                    return: 0
                found :@@ Interpreter\\state_name_to_ref_ref\\visible(state named)
                if: found = 0
                    return: 0
                declared :@KernelLmx Records\\value\\type_of((cast: (@byte) found@))
                return: (cast: (int) (Interpreter\\state_type_to_ref_lmx\\behind(state declared) = 0 && Interpreter\\state_type_to_ref_lmx\\element(state declared) != 0))
        ---
        state_destination_source_to_int:
''')
p.write_bytes(s.replace('\n', '\r\n' if b'\r\n' in b else '\n').encode('utf-8'))
print('applied arraypointer')
# the two rows with their pointer cases
HERE = pathlib.Path(__file__).resolve().parent
for f in ('array_address_interp.lm2', 'array_address_translate.lm2'):
    (tree / 'lmx-dev/kernel-3/tests' / f).write_bytes((HERE / 'kernel-3/tests' / f).read_bytes().replace(b'\r\n', b'\n'))
print('arraypointer rows written')
