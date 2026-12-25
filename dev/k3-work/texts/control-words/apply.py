# apply.py KERNELFOLDER: `for:`, `required:` and `test:` among the statements, `choose(T)` by a kept TYPE, in the interpreter. interpreter.lm2, layout.lm2, by words; after element-type and sign-type
import sys,os
F=sys.argv[1]; T={}; N={}
def lay(f,o,w,c=1):
    if f not in T: T[f]=open(os.path.join(F,f),encoding='utf-8').read(); N[f]=0
    assert T[f].count(o)==c,(f,T[f].count(o),o[:100]); T[f]=T[f].replace(o,w); N[f]+=c
lay('layout.lm2','''        InterpreterFrame:
''','''        InterpreterFrame:
            # which inputs an explicit actual of this call supplied, by the number of the place (LMX_semantics 17.3.10)
            supplied :ulonglong
''')
lay('interpreter.lm2','''                frame\\level := (cast: (@int) Memory\\count_size\\allocate(4U sizeof(int)))
''','''                frame\\supplied := 0ULL
                frame\\level := (cast: (@int) Memory\\count_size\\allocate(4U sizeof(int)))
''')
for name,c in(('answer',2),('given',1)):
    lay('interpreter.lm2','''                if: position < count
                    Memory\\destination_source_count\\copy(%s state\\values + from + position, sizeof(StaticValue))
'''%name,'''                if: position < count
                    if: state\\frame\\used < 64U
                        state\\frame\\supplied := state\\frame\\supplied | ((cast: (ulonglong) 1) << state\\frame\\used)
                    Memory\\destination_source_count\\copy(%s state\\values + from + position, sizeof(StaticValue))
'''%name,c)
lay('interpreter.lm2','''                if: what = Builder\\cells\\word_while
                    return: looped()
''','''                if: word != 0 && Printer\\arena_place\\field(arena slot) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena word "for") != 0
                    return: stepped_through()
                if: word != 0 && Printer\\arena_place\\field(arena slot) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena word "required") != 0
                    return: supplied()
                # a check is the build's: its phase runs it, and nothing is done where the line is reached
                if: word != 0 && Printer\\arena_place\\field(arena slot) = Printer\\field\\frame && Printer\\arena_name_word\\equals(arena word "test") != 0 && Interpreter\\state_name_to_ref_lmx\\modeled(state word) = 0
                    return: Interpreter\\flows\\next
                if: what = Builder\\cells\\word_while
                    return: looped()
''')
lay('interpreter.lm2','''            # `return: x` — x converted into the TYPE the method's group describes
            answered:
''','''            # `for: (init) (condition) step` and its body: once the init, then the condition, the body, the step, in that order; `continue` goes to the step (LMX_semantics, the table of the control
            # methods); the place that the init declares is of the loop
            stepped_through:
                arena :@KernelArena state\\arena
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                if: length(holder) != 4U || Printer\\arena_place\\field(arena (cast: (@@) holder\\storage) + 3U) != Printer\\field\\group
                    return: Interpreter\\state_rule_to_int\\refuse(state "a for: of this form is not interpreted yet")
                cells :@@ (cast: (@@) holder\\storage)
                opening :@@ Interpreter\\arena_slot_to_ref_ref\\alone(arena cells)
                condition :@@ Interpreter\\arena_slot_to_ref_ref\\alone(arena cells + 1U)
                step :@@ Interpreter\\arena_slot_to_ref_ref\\alone(arena cells + 2U)
                Interpreter\\state_frame_to_int\\entered_block(state)
                flow :int Interpreter\\state_slot_to_int\\statement(state opening)
                while: flow = Interpreter\\flows\\next
                    flow := Interpreter\\state_slot_to_int\\computed(state condition)
                    if: flow != Interpreter\\flows\\next
                        break
                    if: state\\answer\\floating = 3
                        flow := Interpreter\\state_rule_to_int\\refuse(state "a decimal as a condition of for: is not interpreted yet")
                        break
                    if: Interpreter\\state_value_to_int\\truth(state state\\answer) = 0
                        break
                    flow := Interpreter\\state_structure_to_int\\walked(state (cast: (@KernelLmx) cells[3]))
                    if: flow = Interpreter\\flows\\broken
                        flow := Interpreter\\flows\\next
                        break
                    if: flow = Interpreter\\flows\\continued
                        flow := Interpreter\\flows\\next
                    if: flow = Interpreter\\flows\\next
                        flow := Interpreter\\state_slot_to_int\\statement(state step)
                Interpreter\\state_frame_to_int\\left_block(state)
                return: flow
            # `required: a b` in the code: an explicit actual of this call supplied each of these inputs (LMX_semantics 17.3.10)
            supplied:
                arena :@KernelArena state\\arena
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                cells :@@ (cast: (@@) holder\\storage)
                at :size_t 0U
                while: at < length(holder)
                    if: Printer\\arena_place\\field(arena cells + at) != Printer\\field\\atom
                        return: Interpreter\\state_rule_to_int\\refuse(state "a required: of this form in the code is not interpreted yet")
                    held :@@ Interpreter\\frame_name_to_ref_ref\\place(arena state\\frame Names\\arena_slot\\lookup(arena cells + at))
                    if: held = 0
                        return: Interpreter\\state_rule_to_int\\refuse(state "required names what is no input of the method")
                    number :size_t (cast: (size_t) (held - (cast: (@@) state\\frame\\places\\storage)))
                    if: number > 63U
                        return: Interpreter\\state_rule_to_int\\refuse(state "a required input past the sixty-fourth is not interpreted yet")
                    if: ((state\\frame\\supplied >> number) & 1ULL) = 0ULL
                        return: Interpreter\\state_rule_to_int\\refuse(state "required: no actual of this call supplied the input")
                    at := at + 1U
                return: Interpreter\\flows\\next
            # `return: x` — x converted into the TYPE the method's group describes
            answered:
''')
lay('interpreter.lm2','''                asked :@@ Interpreter\\state_slot_word_to_ref_ref\\operand(state query "type")
                if: asked = 0
                    return: 0
''','''                asked :@@ Interpreter\\state_slot_word_to_ref_ref\\operand(state query "type")
                # `choose(T)`: T is a place that keeps a TYPE, the address of its description
                if: asked = 0 && Printer\\arena_place\\field(arena query) = Printer\\field\\atom
                    if: Interpreter\\state_slot_to_int\\computed(state query) != Interpreter\\flows\\next
                        return: 0
                    if: state\\answer\\type != Interpreter\\state_word_to_ref_lmx\\typed(state Names\\arena_bytes_count\\intern(arena "lmx" 3U)) || state\\answer\\magnitude = 0ULL
                        return: 0
                    kept_type :@ (cast: (@) (cast: (uintptr_t) state\\answer\\magnitude))
                    kept_branch :@KernelLmx 0
                    if: Modifiers\\arena_owner_types_count_found_to_int\\branch(arena base @kept_type 1U @kept_branch) != Modifiers\\branches\\chosen
                        return: 0
                    return: kept_branch
                if: asked = 0
                    return: 0
''')
lay('interpreter.lm2','''        # a block of the activation is entered, or left:''','''        arena_slot_to_ref_ref:
            arena :@KernelArena
            slot :@@
            return: @@
            # the one expression inside the groups around it, `((i < 6))`
            alone:
                at :@@ slot
                while: Printer\\arena_place\\field(arena at) = Printer\\field\\group && length((cast: (@KernelLmx) at@)) = 1U
                    at := (cast: (@@) ((cast: (@KernelLmx) at@))\\storage)
                return: at
        ---
        # a block of the activation is entered, or left:''')
# the block that `until:` takes may have a name, `readLoop:`: it is run as the block it is, and calls nothing
lay('interpreter.lm2','''                                round :int Interpreter\\state_slot_to_int\\statement(state cells + at - 1U)
''','''                                round :int Interpreter\\state_structure_to_int\\walked(state (cast: (@KernelLmx) cells[at - 1U]))
''')
# `type(x)` of a place reads no value: a place with none has its TYPE too
lay('interpreter.lm2','''                measured :@byte Interpreter\\state_slot_to_ref_byte\\arrayed(state cells)
                if: measured != 0
                    described := Records\\value\\type_of(measured)
                else:
''','''                measured :@byte Interpreter\\state_slot_to_ref_byte\\arrayed(state cells)
                if: measured != 0
                    described := Records\\value\\type_of(measured)
                if: described = 0 && Printer\\arena_place\\field(arena cells) = Printer\\field\\atom
                    stands_at :@@ Interpreter\\state_name_to_ref_ref\\visible(state Names\\arena_slot\\lookup(arena cells))
                    if: stands_at != 0 && stands_at@ != 0
                        described := Printer\\arena_value\\head(arena (cast: (@byte) stands_at@))
                if: described = 0
''')
# a word of a system TYPE where a value is due is the shared description that `type(x)` gives
lay('interpreter.lm2','''                        if: found = 0
                            walking :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                            if: walking != 0
                                member_at :@@''','''                        if: found = 0 && Types\\arena_spelling\\system(arena named) != 0
                            spelled_type :@KernelLmx Interpreter\\state_word_to_ref_lmx\\typed(state named)
                            spelled_mark :@byte 0
                            if: spelled_type != 0
                                spelled_mark := Records\\arena_description_source\\write(arena Interpreter\\state_word_to_ref_lmx\\typed(state Names\\arena_bytes_count\\intern(arena "lmx" 3U)) (cast: (@) @spelled_type))
                            if: spelled_mark = 0
                                return: Interpreter\\flows\\memory
                            return: Interpreter\\state_record_value_to_int\\loaded(state spelled_mark answer)
                        if: found = 0
                            walking :@WalkState Interpreter\\state_to_ref_WalkState\\asked(state)
                            if: walking != 0
                                member_at :@@''')
for f in T: open(os.path.join(F,f),'w',encoding='utf-8').write(T[f]); print(f,N[f])
