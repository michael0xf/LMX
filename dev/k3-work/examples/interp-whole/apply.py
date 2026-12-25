# apply.py KERNELFOLDER: `A := B` and `Pair\left := Pair\right` of declared Structures in the interpreter: the fields are copied by position (mac-opus's list).
# interpreter.lm2; over 204 (10c3b39fc), with or without examples' interp-groups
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
            # the declared Structure that slot names, `A` or `Pair\\left`, where no place of an activation is meant; 0 for anything else
            structured:
                arena :@KernelArena state\\arena
                if: Printer\\arena_place\\field(arena slot) = Printer\\field\\atom
                    single :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                    if: single = 0 || Interpreter\\state_name_to_ref_ref\\visible(state single) != 0
                        return: 0
                    above_here :@KernelLmx state\\frame\\group
                    return: Builder\\arena_level_name_to_ref_lmx\\upward(arena above_here single)
                if: Printer\\arena_place\\field(arena slot) != Printer\\field\\frame
                    return: 0
                word :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                if: word = 0 || Printer\\arena_name_word\\equals(arena word "\\\\") = 0 || length(holder) < 2U
                    return: 0
                steps :@@ (cast: (@@) holder\\storage)
                at :size_t 0U
                while: at < length(holder)
                    if: Printer\\arena_place\\field(arena steps + at) != Printer\\field\\atom
                        return: 0
                    at := at + 1U
                start :@KernelLmx Names\\arena_slot\\lookup(arena steps)
                if: Interpreter\\state_name_to_ref_ref\\visible(state start) != 0
                    return: 0
                base :@KernelLmx Interpreter\\state_name_to_ref_lmx\\modeled(state start)
                at := 1U
                while: base != 0 && at < length(holder)
                    base := Builder\\arena_level_name_to_ref_lmx\\only(arena base Names\\arena_slot\\lookup(arena steps + at))
                    at := at + 1U
                return: base
''')

lay('''                if: Printer\\arena_place\\field(arena cells) = Printer\\field\\group && Printer\\arena_name_word\\equals(arena word ":=") != 0
                    return: grouped()
                aimed :int Interpreter\\state_slot_to_int\\targeted(state cells)''', '''                if: Printer\\arena_place\\field(arena cells) = Printer\\field\\group && Printer\\arena_name_word\\equals(arena word ":=") != 0
                    return: grouped()
                # `A := B` of two declared Structures: the fields of B into A by position, A's identity kept (LMX_semantics «A declared Structure name on either side»)
                if: Printer\\arena_name_word\\equals(arena word ":=") != 0
                    into :@KernelLmx Interpreter\\state_slot_to_ref_lmx\\structured(state cells)
                    if: into != 0
                        whole_from :@KernelLmx Interpreter\\state_slot_to_ref_lmx\\structured(state cells + 1U)
                        if: whole_from != 0
                            # refused before the first write, as the compiled program is refused (walk, state_structure_whole_to_int)
                            if: length(into) != length(whole_from)
                                return: Interpreter\\state_rule_to_int\\refuse(state "the two Structures have different numbers of fields")
                            walking :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                            if: walking = 0
                                return: Interpreter\\flows\\memory
                            if: Walk\\state_layout_to_int\\differs(walking into whole_from) != 0
                                return: Interpreter\\state_rule_to_int\\refuse(state "a Structure assigned whole by a path")
                            if: whole_from != into
                                # the right side is held before the first write: it may stand inside the left
                                held_fields :@KernelLmx Arrays\\duplicate_fields_to_ref_lmx\\made(whole_from)
                                if: held_fields = 0 || Arrays\\structure_fields_destination_source_to_int\\copy(into held_fields) != 0
                                    return: Interpreter\\flows\\memory
                            return: Interpreter\\flows\\next
                aimed :int Interpreter\\state_slot_to_int\\targeted(state cells)''')

open(path, 'w', encoding='utf-8').write(text)
print('interp-whole', count)
