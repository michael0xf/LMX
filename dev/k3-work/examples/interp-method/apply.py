# apply.py KERNELFOLDER: paths to a method in the interpreter (mac-opus's list): `(@Done)\go` as a value is its address; `plain\(0)m(…)` calls the occurrence of that number.
# interpreter.lm2; over 204 (10c3b39fc) after examples' interp-groups, computed-step, forest, interp-whole, interp-fill
import sys, os

path = os.path.join(sys.argv[1], 'interpreter.lm2')
text = open(path, encoding='utf-8').read()
count = 0


def lay(old, new):
    global text, count
    assert text.count(old) == 1, (text.count(old), old[:140])
    text = text.replace(old, new)
    count += 1


lay('''        state_slot_to_ref_lmx:
            state :@InterpreterState
            slot :@@
            return: @KernelLmx
''', '''        state_slot_to_ref_lmx:
            state :@InterpreterState
            slot :@@
            return: @KernelLmx
            # the Structure or method that `@X\\a\\b` names, a path begun by the address of X; 0 for anything else
            based_address:
                arena :@KernelArena state\\arena
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                if: length(holder) < 2U
                    return: 0
                steps :@@ (cast: (@@) holder\\storage)
                word :@KernelLmx Names\\arena_slot\\lookup(arena steps)
                if: Printer\\arena_place\\field(arena steps) != Printer\\field\\frame || word = 0 || Printer\\arena_name_word\\equals(arena word "@") = 0
                    return: 0
                first :@KernelLmx (cast: (@KernelLmx) steps[0])
                if: length(first) != 1U || Printer\\arena_place\\field(arena (cast: (@@) first\\storage)) != Printer\\field\\atom
                    return: 0
                named :@KernelLmx Names\\arena_slot\\lookup(arena (cast: (@@) first\\storage))
                if: named = 0 || Interpreter\\state_name_to_ref_ref\\visible(state named) != 0
                    return: 0
                above_here :@KernelLmx state\\frame\\group
                here :@KernelLmx Builder\\arena_level_name_to_ref_lmx\\upward(arena above_here named)
                at :size_t 1U
                while: here != 0 && at < length(holder)
                    if: Printer\\arena_place\\field(arena steps + at) != Printer\\field\\atom
                        return: 0
                    here := Builder\\arena_level_name_to_ref_lmx\\only(arena here Names\\arena_slot\\lookup(arena steps + at))
                    at := at + 1U
                return: here
''')

# a last step `(n)m(…)` is a call of the n-th occurrence
lay('''                    if: Printer\\arena_place\\field(arena steps + length(holder) - 1U) != Printer\\field\\frame || Operations\\list_slot_to_size_t\\computed_step(state\\list slot) + 1U = length(holder)
                        fixed :int Interpreter\\state_holder_to_int\\declared_address(state holder)''', '''                    counted_call :@KernelLmx 0
                    if: Printer\\arena_place\\field(arena steps + length(holder) - 1U) = Printer\\field\\composite
                        counted_parts :@KernelLmx (cast: (@KernelLmx) steps[length(holder) - 1U])
                        if: length(counted_parts) = 2U && Printer\\arena_place\\field(arena (cast: (@@) counted_parts\\storage) + 1U) = Printer\\field\\frame
                            counted_call := (cast: (@KernelLmx) ((cast: (@@) counted_parts\\storage))[1])
                    if: (Printer\\arena_place\\field(arena steps + length(holder) - 1U) != Printer\\field\\frame && counted_call = 0) || Operations\\list_slot_to_size_t\\computed_step(state\\list slot) + 1U = length(holder)
                        aimed_at :@KernelLmx Interpreter\\state_slot_to_ref_lmx\\based_address(state slot)
                        if: aimed_at != 0
                            walking :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                            if: walking = 0
                                return: Interpreter\\flows\\memory
                            aimed_type :@KernelLmx Builder\\arena_type_count\\pointers(arena Walk\\state_owner_to_ref_lmx\\described(walking aimed_at) 1U 0)
                            if: aimed_type = 0
                                return: Interpreter\\flows\\memory
                            pointed_at :@StaticValue state\\answer
                            pointed_at\\state := Static\\states\\known
                            pointed_at\\negative := 0
                            pointed_at\\floating := 0
                            pointed_at\\exponent := 0
                            pointed_at\\type := aimed_type
                            pointed_at\\magnitude := (cast: (ulonglong) (cast: (uintptr_t) aimed_at))
                            return: Interpreter\\flows\\next
                        fixed :int Interpreter\\state_holder_to_int\\declared_address(state holder)''')

lay('''                    actuals := (cast: (@KernelLmx) steps[length(holder) - 1U])
                    if: base != 0
                        callee := Interpreter\\state_base_name_to_ref_lmx\\stepped(state base Names\\arena_slot\\lookup(arena steps + length(holder) - 1U))''', '''                    actuals := (cast: (@KernelLmx) steps[length(holder) - 1U])
                    if: counted_call != 0
                        actuals := counted_call
                        chosen_at :@@ 0
                        if: base != 0
                            chosen_at := Interpreter\\state_base_step_to_ref_ref\\occurrence(state base steps + length(holder) - 1U)
                        if: chosen_at = 0 || Records\\value\\type_of((cast: (@byte) chosen_at@)) != Types\\arena_to_ref_lmx\\structure(arena)
                            return: Interpreter\\state_rule_to_int\\refuse(state "the occurrence selects no field of that name")
                        callee := (cast: (@KernelLmx) chosen_at@)
                    if: base != 0 && counted_call = 0
                        callee := Interpreter\\state_base_name_to_ref_lmx\\stepped(state base Names\\arena_slot\\lookup(arena steps + length(holder) - 1U))''')

open(path, 'w', encoding='utf-8').write(text)
print('interp-method', count)
