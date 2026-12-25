# apply.py KERNELFOLDER: `context: x :T` in the interpreter (LMX_semantics 17.3.5: «In `context: x :T`, an earlier `lmx` value `T` supplies it. The same requirement applies to an explicit argument and a value
# from the caller»): T is the TYPE of what comes, of the argument or of the caller's place. interpreter.lm2, by words
import sys,os
p=os.path.join(sys.argv[1],'interpreter.lm2'); t=open(p,encoding='utf-8').read(); n=0
def lay(o,w):
    global t,n
    assert t.count(o)==1,(t.count(o),o[:90]); t=t.replace(o,w); n+=1
# an input inside `context:`, `const:`, `required:` names the TYPE as one beside them does
lay('''            # 1 where label names a `lmx` input of group that another declaration of the group names as its TYPE
            is_type:
''','''            # 1 where a declaration in the block of a modifier of the DATA group names label as its TYPE
            named_in_a_block:
                arena :@KernelArena state\\arena
                cells :@@ (cast: (@@) group\\storage)
                at :size_t 0U
                while: at < length(group)
                    block :@KernelLmx Interpreter\\state_block_to_ref_lmx\\modified(state cells + at)
                    if: block != 0
                        inner :@@ (cast: (@@) block\\storage)
                        each :size_t 0U
                        while: each < length(block)
                            if: Builder\\list_place_to_int\\cell(state\\list inner + each) = Builder\\cells\\declaration
                                declared :@KernelLmx 0
                                if: Builder\\arena_place_declared_to_ref_lmx\\head(arena inner + each @declared) = label
                                    return: 1
                                ---
                            each := each + 1U
                        if: Interpreter\\state_group_label_marker_to_int\\named_in_a_block(state block label) != 0
                            return: 1
                        ---
                    at := at + 1U
                return: 0
            # 1 where label names a `lmx` input of group that another declaration of the group names as its TYPE
            is_type:
''')
i=t.index('            is_type:\n'); o='                used :int 0\n'; j=t.index(o,i)
t=t[:j]+'                used :int Interpreter\\state_group_label_marker_to_int\\named_in_a_block(state group label)\n'+t[j+len(o):]; n+=1
# the value, and with it the TYPE, of the caller's place
lay('''                        if: length(holder) = 2U
                            return: Interpreter\\state_slot_type_name_to_int\\bare(state slot kind label)
                        waits := 1
''','''                        if: length(holder) = 2U && generic = 0
                            return: Interpreter\\state_slot_type_name_to_int\\bare(state slot kind label)
                        waits := 1
''')
lay('''                if: generic != 0
                    if: position >= count
                        return: Interpreter\\state_rule_to_int\\refuse(state "an input whose TYPE comes with its value is given none")
''','''                if: generic != 0
                    if: position >= count && waits != 0
                        brought :int Interpreter\\state_slot_name_value_to_int\\of_caller(state slot label given)
                        if: brought != Interpreter\\flows\\next
                            return: brought
                        waits := 0
''')
lay('''        # ONE ACTIVATION: the frame of the method of a group, its inputs''','''        state_slot_name_value_to_int:
            state :@InterpreterState
            slot :@@
            name :@KernelLmx
            value :@StaticValue
            return: int
            # the value of the caller's place of the name, for an input declared at slot in a `context:` block of the running group; refused where none is there
            of_caller:
                arena :@KernelArena state\\arena
                cells :@@ (cast: (@@) state\\frame\\group\\storage)
                contextual :int 0
                at :size_t 0U
                while: at < length(state\\frame\\group)
                    block :@KernelLmx Interpreter\\state_block_to_ref_lmx\\modified(state cells + at)
                    if: block != 0 && Interpreter\\arena_slot_to_int_context\\block(arena cells + at) != 0
                        inner :@@ (cast: (@@) block\\storage)
                        if: slot >= inner && slot < inner + length(block)
                            contextual := 1
                        ---
                    at := at + 1U
                met :int 0
                link :@InterpreterLink 0
                if: contextual != 0
                    link := (cast: (@InterpreterLink) Memory\\count_size\\allocate(1U sizeof(InterpreterLink)))
                    if: link = 0
                        return: Interpreter\\flows\\memory
                    met := Interpreter\\state_frame_name_link_to_int\\seen(state state\\frame\\caller name link)
                    if: met = 0 && state\\within != 0
                        Memory\\address\\free(link)
                        return: Interpreter\\state_rule_to_int\\refuse(state "the place of a caller beyond the machine code that began this run is not interpreted yet")
                    ---
                if: met = 0
                    Memory\\address\\free(link)
                    return: Interpreter\\state_rule_to_int\\refuse(state "an input whose TYPE comes with its value is given none")
                owner :@InterpreterFrame link\\frame
                number :size_t link\\position
                Memory\\address\\free(link)
                if: owner\\unmade[number] = 3
                    return: Interpreter\\state_rule_to_int\\refuse(state "a read of a place that holds no value")
                source :@@ (cast: (@@) owner\\places\\storage) + number
                ready :int Interpreter\\state_from_found_to_int\\needed(state owner source)
                if: ready != Interpreter\\flows\\next
                    return: ready
                read :int Interpreter\\state_record_value_to_int\\loaded(state (cast: (@byte) source@) value)
                # the TYPE is that of the place, and not the one that its value has in an expression
                if: read = Interpreter\\flows\\next
                    value\\type := Records\\value\\type_of((cast: (@byte) source@))
                return: read
        ---
        # ONE ACTIVATION: the frame of the method of a group, its inputs''')
# `return: T`: the result has the TYPE that came, wherever the line stands in the DATA
lay('''                    state\\frame\\procedure := 1
                    return: Interpreter\\flows\\next
''','''                    state\\frame\\procedure := 1
                    return: Interpreter\\flows\\next
                if: state\\frame\\type = 0
                    state\\frame\\type := Interpreter\\state_group_to_ref_lmx\\result_came(state group)
''')
lay('''        # the inputs that the cells of holder declare, the DATA of group itself or the block of a modifier in it: taken''','''        state_group_to_ref_lmx:
            state :@InterpreterState
            group :@KernelLmx
            return: @KernelLmx
            # the TYPE that `return: T` of the group names where T came with an input of this call; 0 for any other description
            result_came:
                arena :@KernelArena state\\arena
                cells :@@ (cast: (@@) group\\storage)
                at :size_t 0U
                while: at < length(group)
                    if: Builder\\list_place_to_int\\cell(state\\list cells + at) = Builder\\cells\\word_return
                        answers :@KernelLmx (cast: (@KernelLmx) (cells + at)@)
                        if: length(answers) = 1U
                            word :@KernelLmx Names\\arena_slot\\lookup(arena (cast: (@@) answers\\storage))
                            if: Interpreter\\state_group_label_marker_to_int\\is_type(state group word) != 0
                                marked :@@ Interpreter\\frame_name_to_ref_ref\\place(arena state\\frame word)
                                if: marked != 0
                                    return: (cast: (@@KernelLmx) marked@)@
                                ---
                            ---
                        ---
                    at := at + 1U
                return: 0
        ---
        # the inputs that the cells of holder declare, the DATA of group itself or the block of a modifier in it: taken''')
open(p,'w',encoding='utf-8').write(t); print('interpreter.lm2',n)
