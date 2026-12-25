# apply.py KERNELFOLDER: `p@\x` and `p[0]\x` through a pointer to a Structure of the program, `[]int: a := [1 2]`, a call through a pointer declared at an outer level. interpreter.lm2; over the files of 203 (509167264)
import sys,os
p=os.path.join(sys.argv[1],'interpreter.lm2'); t=open(p,encoding='utf-8').read(); k=0
def lay(o,n):
    global t,k
    assert t.count(o)==1,(t.count(o),o[:130]); t=t.replace(o,n); k+=1
lay('''        state_holder_to_size_t:
            state :@InterpreterState
''','''        # the first step of a path that is what a pointer aims at, `p@` or `p[0]`: the name of that pointer's place, 0 where the step is anything else. `p` holds the address of a Structure of the
        # program, or for `p@` that of a record of the registry of C: such a path goes on as `p\\x` does
        state_slot_to_ref_lmx_aimed:
            state :@InterpreterState
            slot :@@
            return: @KernelLmx
            named:
                arena :@KernelArena state\\arena
                field :int Printer\\arena_place\\field(arena slot)
                label :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                if: label = 0 || (field != Printer\\field\\frame && field != Printer\\field\\square)
                    return: 0
                over :@KernelLmx (cast: (@KernelLmx) slot@)
                if: length(over) != 1U
                    return: 0
                name :@KernelLmx 0
                if: field = Printer\\field\\frame
                    if: Printer\\arena_name_word\\equals(arena label "var@") = 0 || Printer\\arena_place\\field(arena (cast: (@@) over\\storage)) != Printer\\field\\atom
                        return: 0
                    name := Names\\arena_slot\\lookup(arena (cast: (@@) over\\storage))
                else:
                    if: length(label) < 2U
                        return: 0
                    name := Names\\arena_bytes_count\\intern(arena (cast: (@char) label\\storage) length(label) - 1U)
                if: name = 0
                    return: 0
                placed :@@ Interpreter\\state_name_to_ref_ref\\visible(state name)
                if: placed = 0
                    return: 0
                if: placed@ = 0
                    return: 0
                kind :@KernelLmx Records\\value\\type_of((cast: (@byte) placed@))
                if: Interpreter\\state_type_to_int\\pointered(state kind) = 0
                    return: 0
                if: Interpreter\\state_type_to_ref_lmx_record\\registered(state kind) != 0
                    # `p[i]` of a record of C stands i records after p, and is read as an element
                    if: field = Printer\\field\\square
                        return: 0
                    return: name
                if: Interpreter\\state_type_to_ref_lmx_record\\described(state kind) = 0
                    return: 0
                return: name
        ---
        state_holder_to_size_t:
            state :@InterpreterState
''')
o='Printer\\field\\frame && Interpreter\\state_slot_to_int\\fronted(state steps + at - 1U) = 0 && '
lay('                    if: Printer\\arena_place\\field(arena steps + at - 1U) = '+o,'                    if: at = 1U && Interpreter\\state_slot_to_ref_lmx_aimed\\named(state steps) != 0\n                        return: length(holder)\n                    if: Printer\\arena_place\\field(arena steps + at - 1U) = '+o)
lay('''                first_as :int Printer\\arena_place\\field(arena steps)
                if: first_as = Printer\\field\\group ||''','''                first_as :int Printer\\arena_place\\field(arena steps)
                aimed_name :@KernelLmx Interpreter\\state_slot_to_ref_lmx_aimed\\named(state steps)
                if: aimed_name != 0 && first_as = Printer\\field\\square
                    return: apart
                if: first_as = Printer\\field\\group ||''')
lay('''                if: first_as != Printer\\field\\atom
                    return: apart
                start :@KernelLmx Names\\arena_slot\\lookup(arena steps)
''','''                if: first_as != Printer\\field\\atom && aimed_name = 0
                    return: apart
                start :@KernelLmx Names\\arena_slot\\lookup(arena steps)
                if: aimed_name != 0
                    start := aimed_name
''')
lay('''                # a first step `xs[i]` of an Array of Structures by value: the element's own instance is the base
                if: Interpreter\\state_slot_to_int\\subscript(state steps) != 0
''','''                aimed_name :@KernelLmx Interpreter\\state_slot_to_ref_lmx_aimed\\named(state steps)
                if: aimed_name != 0 && Printer\\arena_place\\field(arena steps) = Printer\\field\\square
                    numbered_as :int Interpreter\\state_slot_to_int\\computed(state (cast: (@@) (cast: (@KernelLmx) steps[0])\\storage))
                    if: numbered_as != Interpreter\\flows\\next
                        return: numbered_as
                    if: state\\answer\\floating != 0 || state\\answer\\magnitude != 0ULL || Interpreter\\state_type_to_int\\pointered(state state\\answer\\type) != 0
                        return: Interpreter\\state_rule_to_int\\refuse(state "an index other than 0 of a pointer to a Structure is not interpreted yet")
                # a first step `xs[i]` of an Array of Structures by value: the element's own instance is the base
                if: aimed_name = 0 && Interpreter\\state_slot_to_int\\subscript(state steps) != 0
''')
lay('''                start :@KernelLmx Names\\arena_slot\\lookup(arena first)
                base :@KernelLmx 0
''','''                start :@KernelLmx Names\\arena_slot\\lookup(arena first)
                if: aimed_name != 0
                    start := aimed_name
                base :@KernelLmx 0
''')
lay('''                    held_at :@@ Interpreter\\state_name_to_ref_ref\\visible(state word)
                    if: held_at != 0 && held_at@ != 0
''','''                    held_at :@@ Interpreter\\state_name_to_ref_ref\\visible(state word)
                    # `f :@S @(G\\add\\of)` of an outer level
                    if: held_at = 0
                        held_at := Interpreter\\state_name_to_ref_ref\\written_above(state word)
                    if: held_at != 0 && held_at@ != 0
''')
lay('''                what :int Builder\\list_place_to_int\\cell(state\\list slot)
                # a head of two signs and more over a block''','''                # `[]int: a := [1 2], b`: the head of the block is a composed TYPE, a Structure and no word
                if: word != 0 && Printer\\arena_place\\field(arena slot) = Printer\\field\\frame && Records\\value\\type_of((cast: (@byte) word)) = Types\\arena_to_ref_lmx\\structure(arena)
                    its_kind :@KernelLmx Interpreter\\state_word_to_ref_lmx\\typed(state word)
                    if: its_kind != 0 && Interpreter\\state_type_to_ref_lmx\\element(state its_kind) != 0
                        return: Interpreter\\state_holder_type_to_int\\arrays(state (cast: (@KernelLmx) slot@) its_kind)
                what :int Builder\\list_place_to_int\\cell(state\\list slot)
                # a head of two signs and more over a block''')
lay('''        # the place of an input declared in a block, of the block's TYPE
''','''        # the names of a block whose head is an Array TYPE, each with its written list, with another Array, or with nothing
        state_holder_type_to_int:
            state :@InterpreterState
            holder :@KernelLmx
            type :@KernelLmx
            return: int
            arrays:
                arena :@KernelArena state\\arena
                cells :@@ (cast: (@@) holder\\storage)
                at :size_t 0U
                while: at < length(holder)
                    field :int Printer\\arena_place\\field(arena cells + at)
                    if: field != Printer\\field\\comment && field != Printer\\field\\skip && field != Printer\\field\\mark && field != Printer\\field\\string_mark
                        name :@KernelLmx Interpreter\\state_block_to_ref_lmx\\named(state cells + at)
                        if: name = 0
                            return: Interpreter\\state_rule_to_int\\refuse(state "a declaration of this form is not interpreted yet")
                        flow :int Interpreter\\flows\\next
                        if: field = Printer\\field\\atom
                            flow := Interpreter\\state_slot_type_name_to_int\\bare(state cells + at type name)
                        else:
                            valued :@@ (cast: (@@) (cast: (@KernelLmx) cells[at])\\storage) + 1U
                            if: Interpreter\\state_type_slot_to_int\\written(state type valued) != 0
                                flow := Interpreter\\state_type_slot_to_int\\listed(state type valued)
                                if: flow = Interpreter\\flows\\next
                                    flow := Interpreter\\state_slot_name_record_to_int\\declare(state cells + at name state\\target)
                            else:
                                source :@byte 0
                                flow := Interpreter\\state_type_slot_object_to_int\\given(state type valued @source)
                                fresh :@byte 0
                                if: flow = Interpreter\\flows\\next
                                    fresh := Interpreter\\state_type_source_count_to_ref_byte\\filled(state type 0 0U)
                                    if: fresh = 0
                                        return: Interpreter\\state_rule_to_int\\refuse(state "a place of this TYPE is not interpreted yet")
                                    flow := Interpreter\\state_destination_source_to_int\\assigned(state fresh source)
                                if: flow = Interpreter\\flows\\next
                                    flow := Interpreter\\state_slot_name_record_to_int\\declare(state cells + at name fresh)
                            ---
                        if: flow != Interpreter\\flows\\next
                            return: flow
                    at := at + 1U
                return: Interpreter\\flows\\next
        ---
        # the place of an input declared in a block, of the block's TYPE
''')
open(p,'w',encoding='utf-8').write(t); print('interpreter.lm2',k)
