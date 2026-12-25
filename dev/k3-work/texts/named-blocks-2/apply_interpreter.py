# apply_interpreter.py KERNELFOLDER: a name of a Structure as an operand is its one expression in round brackets (grammar 3.7, semantics 6.2.1), in the interpreter. interpreter.lm2, layout.lm2, by words
import sys,os
F=sys.argv[1]; T={}; N={}
def lay(f,o,w,c=1):
    if f not in T: T[f]=open(os.path.join(F,f),encoding='utf-8').read(); N[f]=0
    assert T[f].count(o)==c,(f,T[f].count(o),o[:120]); T[f]=T[f].replace(o,w); N[f]+=c
lay('layout.lm2','''        InterpreterFrame:
''','''        InterpreterFrame:
            # the named block whose expression this frame computes, 0 for an activation of a method (LMX_semantics 6.2.1)
            block :@KernelLmx
''')
lay('interpreter.lm2','''                frame\\supplied := 0ULL
''','''                frame\\supplied := 0ULL
                frame\\block := 0
''')
# a bare name
lay('interpreter.lm2','''                        if: found = 0 && Types\\arena_spelling\\system(arena named) != 0
''','''                        if: found = 0
                            named_block :@KernelLmx Interpreter\\state_name_to_ref_lmx\\modeled(state named)
                            if: named_block != 0
                                return: Interpreter\\state_named_block_to_int\\valued(state named_block)
                        if: found = 0 && Types\\arena_spelling\\system(arena named) != 0
''')
# a path that ends at a block
lay('interpreter.lm2','''                        met :int Interpreter\\state_holder_to_int\\reached(state holder)
                        if: met != Interpreter\\flows\\next
                            return: met
                        if: state\\aimed_type != 0
                            return: Interpreter\\state_type_record_value_to_int''','''                        block_there :@KernelLmx Interpreter\\state_path_to_ref_lmx\\block(state holder)
                        if: block_there != 0
                            return: Interpreter\\state_named_block_to_int\\valued(state block_there)
                        met :int Interpreter\\state_holder_to_int\\reached(state holder)
                        if: met != Interpreter\\flows\\next
                            return: met
                        if: state\\aimed_type != 0
                            return: Interpreter\\state_type_record_value_to_int''')
lay('interpreter.lm2','''        # a block of the activation is entered, or left:''','''        # AN EXPRESSION MADE OF NAMED BLOCKS (grammar 3.7; LMX_semantics 6.2.1): the name of a Structure where a value is due stands for that Structure's contents in round brackets. The builder has grouped both by the
        # table of priorities before this is asked. A group of several fields is never dissolved: only ONE expression in its wrappers is that expression
        state_named_block_to_int:
            state :@InterpreterState
            block :@KernelLmx
            return: int
            # the value of the block, in state answer: computed at each occurrence, its names read from where the block stands
            valued:
                arena :@KernelArena state\\arena
                open :@InterpreterFrame state\\frame
                while: open != 0
                    if: open\\block = block
                        return: Interpreter\\state_rule_to_int\\refuse(state "a named block that comes back to itself has no value")
                    # only the blocks of this one evaluation: a method called in between begins another
                    if: open\\block = 0
                        break
                    open := open\\caller
                slot :@@ Interpreter\\state_named_block_to_ref_ref\\expression(state block)
                if: slot = 0
                    return: Interpreter\\flows\\refused
                reading :@InterpreterFrame state\\frame
                frame :@InterpreterFrame (cast: (@InterpreterFrame) Memory\\count_size\\allocate(1U sizeof(InterpreterFrame)))
                if: frame = 0
                    return: Interpreter\\flows\\memory
                frame\\group := block
                frame\\block := block
                frame\\places := Graph\\arena_parent_count\\create(arena 0 4U)
                frame\\declarers := (cast: (@@) Memory\\count_size\\allocate(4U sizeof(@)))
                frame\\unmade := (cast: (@byte) Memory\\count_size\\allocate(4U 1U))
                frame\\level := (cast: (@int) Memory\\count_size\\allocate(4U sizeof(int)))
                frame\\opened := (cast: (@byte) Memory\\count_size\\allocate(4U 1U))
                frame\\depth := 1
                frame\\parent := Interpreter\\state_group_to_ref_InterpreterFrame\\owning(state block)
                frame\\caller := reading
                flow :int Interpreter\\flows\\memory
                if: frame\\places != 0 && frame\\declarers != 0 && frame\\unmade != 0 && frame\\level != 0 && frame\\opened != 0
                    state\\frame := frame
                    flow := Interpreter\\state_slot_to_int\\computed(state slot)
                    state\\frame := reading
                Memory\\address\\free(frame\\declarers)
                Memory\\address\\free(frame\\unmade)
                Memory\\address\\free(frame\\level)
                Memory\\address\\free(frame\\opened)
                state\\linked := state\\linked - frame\\link_count
                Memory\\address\\free(frame\\links)
                Memory\\address\\free(frame)
                return: flow
        ---
        state_named_block_to_ref_ref:
            state :@InterpreterState
            block :@KernelLmx
            return: @@
            # the cell of the one expression of the block, its single wrappers taken off; 0 with the words of the refusal where it has none, or several
            expression:
                arena :@KernelArena state\\arena
                within :@KernelLmx block
                while: 1
                    cells :@@ (cast: (@@) within\\storage)
                    one :@@ 0
                    count :size_t 0U
                    at :size_t 0U
                    while: at < length(within)
                        field :int Printer\\arena_place\\field(arena cells + at)
                        if: field != Printer\\field\\comment && field != Printer\\field\\skip && field != Printer\\field\\mark && field != Printer\\field\\string_mark && field != Printer\\field\\disabled_mark
                            one := cells + at
                            count := count + 1U
                        at := at + 1U
                    if: count > 1U
                        # several fields where one of them declares are a Structure of data and methods, and no list of expressions
                        at := 0U
                        while: at < length(within)
                            if: Interpreter\\state_block_slot_to_int\\declares(state within cells + at) != 0
                                count := 0U
                            at := at + 1U
                    if: count = 0U || (count = 1U && Interpreter\\state_block_slot_to_int\\declares(state within one) != 0)
                        Interpreter\\state_rule_to_int\\refuse(state "a named block that has no value stands where a value is due")
                        return: 0
                    if: count > 1U
                        Interpreter\\state_rule_to_int\\refuse(state "a named block of several expressions in an operation is not interpreted yet")
                        return: 0
                    if: Printer\\arena_place\\field(arena one) != Printer\\field\\group
                        return: one
                    within := (cast: (@KernelLmx) one@)
                return: 0
        ---
        state_block_slot_to_int:
            state :@InterpreterState
            block :@KernelLmx
            slot :@@
            return: int
            # 1 where the cell declares a place or a Structure, or says what a result is
            declares:
                arena :@KernelArena state\\arena
                field :int Printer\\arena_place\\field(arena slot)
                if: field = Printer\\field\\record || field = Printer\\field\\declaration
                    return: 1
                if: field != Printer\\field\\frame
                    return: 0
                what :int Builder\\list_place_to_int\\cell(state\\list slot)
                if: what = Builder\\cells\\declaration || what = Builder\\cells\\word_return
                    return: 1
                if: what = Builder\\cells\\operation
                    return: 0
                return: InterpreterPost\\state_group_slot_to_int\\declares(state block slot)
        ---
        state_path_to_ref_lmx:
            state :@InterpreterState
            path :@KernelLmx
            return: @KernelLmx
            # the block that a path of names ends at, `M\\f`; 0 where a step is none of a Structure, or the last names a place
            block:
                arena :@KernelArena state\\arena
                steps :@@ (cast: (@@) path\\storage)
                if: length(path) < 2U || Printer\\arena_place\\field(arena steps + (length(path) - 1U)) != Printer\\field\\atom || Printer\\arena_place\\field(arena steps) != Printer\\field\\atom
                    return: 0
                if: Interpreter\\state_name_to_ref_ref\\visible(state Names\\arena_slot\\lookup(arena steps)) != 0
                    return: 0
                base :@KernelLmx Interpreter\\state_name_to_ref_lmx\\modeled(state Names\\arena_slot\\lookup(arena steps))
                last :@KernelLmx Names\\arena_slot\\lookup(arena steps + (length(path) - 1U))
                at :size_t 1U
                while: base != 0 && at + 1U < length(path)
                    if: Printer\\arena_place\\field(arena steps + at) != Printer\\field\\atom
                        return: 0
                    base := Interpreter\\structure_name_to_ref_lmx\\field(arena base Names\\arena_slot\\lookup(arena steps + at))
                    at := at + 1U
                if: base = 0
                    return: 0
                return: Interpreter\\structure_name_to_ref_lmx\\field(arena base last)
        ---
        # a block of the activation is entered, or left:''')
# a name of a block reads what the block reads: a declared value that the method reads only so is computed at the call
lay('interpreter.lm2','''                    if: Records\\value\\type_of(held) != Types\\arena_to_ref_lmx\\name(arena)
                        return: 0
                    return: (cast: (int) (Names\\arena_slot\\lookup(arena slot) = name))
''','''                    if: Records\\value\\type_of(held) != Types\\arena_to_ref_lmx\\name(arena)
                        return: 0
                    if: Names\\arena_slot\\lookup(arena slot) = name
                        return: 1
                    standing :@KernelLmx Interpreter\\state_name_to_ref_lmx\\modeled(state Names\\arena_slot\\lookup(arena slot))
                    if: standing = 0 || length(standing) != 1U || Interpreter\\state_block_slot_to_int\\declares(state standing (cast: (@@) standing\\storage)) != 0
                        return: 0
                    # each block is gone through once for a name, so a ring ends
                    if: AddressTable\\table_address\\find(seen (cast: (@) standing)) >= 0
                        return: 0
                    if: AddressTable\\table_address\\put(seen (cast: (@) standing)) != 0
                        return: 1
                    return: Interpreter\\state_slot_name_seen_to_int\\reads(state (cast: (@@) standing\\storage) name seen)
''')
for f in T: open(os.path.join(F,f),'w',encoding='utf-8').write(T[f]); print(f,N[f])
