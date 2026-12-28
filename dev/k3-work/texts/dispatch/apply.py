# apply.py KERNELFOLDER, for 230: `dispatch(methods, code, args)` (LMX_semantics.en.md:2318-2321; the rule by fable_pc, WALK-NOTES-20261222.md, section 80): the first branch of the `case` groups of methods that has a
# method named code and takes the material args is called, args filling its inputs, as `call(args := args, code := the method)` does. The three are named in the text; code is a written text
import sys
def ed(f,*prs):
    q=sys.argv[1]+'/'+f; s=open(q,encoding='utf-8').read()
    for a,c in prs:
        assert s.count(a)==1,(f,s.count(a),a[:130]); s=s.replace(a,c)
    open(q,'w',encoding='utf-8').write(s)
ed('modifiers.lm2',('''        arena_owner_types_count_found_to_int:
            arena :@KernelArena
''','''        arena_branch_material_to_int:
            arena :@KernelArena
            @KernelLmx: branch material
            return: int
            # 1 where the branch takes the material as its actuals: every element finds an input, by its name, or by its place where it has none, whose TYPE is the element's («base-type agreement for
            # primitives», no conversion); every input with no value of its own is given. 0 where not; 2 where an element is no primitive, for which no comparison is written yet
            takes:
                @@: cells := (cast: (@@) branch\\storage), given := (cast: (@@) material\\storage)
                size_t: at := 0U, plain := 0U
                while: at < length(material)
                    slot :@@ given + at
                    at := at + 1U
                    kind :int Printer\\arena_place\\field(arena slot)
                    if: kind = Printer\\field\\comment || kind = Printer\\field\\skip || kind = Printer\\field\\mark || kind = Printer\\field\\string_mark
                        continue
                    name :@KernelLmx 0
                    if: kind = Printer\\field\\declaration || kind = Printer\\field\\record
                        name := Names\\arena_slot\\lookup(arena slot)
                    else:
                        return: 2
                    type :@KernelLmx Records\\cell_to_ref_lmx\\declared_type((cast: (@byte) slot@))
                    if: type = 0 || Types\\item_to_ref_lmx\\numeric(type) = 0
                        return: 2
                    fits :int 0
                    size_t: input := 0U, number := 0U
                    while: input < length(branch) && fits = 0
                        place :int Printer\\arena_place\\field(arena cells + input)
                        if: place = Printer\\field\\declaration || place = Printer\\field\\record
                            if: name != 0 && Names\\arena_slot\\lookup(arena cells + input) = name || name = 0 && number = plain
                                wanted :@KernelLmx Records\\cell_to_ref_lmx\\declared_type((cast: (@byte) cells[input]))
                                if: wanted = 0 || Admission\\arena_left_right_to_int\\same(arena wanted type) = 0
                                    return: 0
                                fits := 1
                            number := number + 1U
                        input := input + 1U
                    if: fits = 0
                        return: 0
                    if: name = 0
                        plain := plain + 1U
                # the inputs that nothing gives have values of their own
                input :size_t 0U
                number :size_t 0U
                while: input < length(branch)
                    place :int Printer\\arena_place\\field(arena cells + input)
                    if: place = Printer\\field\\declaration || place = Printer\\field\\record
                        if: number >= plain && Printer\\arena_value_to_int\\written(arena (cast: (@byte) cells[input])) = 0
                            named :@KernelLmx Names\\arena_slot\\lookup(arena cells + input)
                            supplied :int 0
                            each :size_t 0U
                            while: each < length(material)
                                if: Names\\arena_slot\\lookup(arena given + each) = named
                                    supplied := 1
                                each := each + 1U
                            if: supplied = 0
                                return: 0
                        number := number + 1U
                    input := input + 1U
                return: 1
        ---
        arena_owner_code_material_found_number_to_int:
            arena :@KernelArena
            @KernelLmx: owner code material
            found :@@KernelLmx
            number :@size_t
            return: int
            # THE BRANCH OF `dispatch`: the Structures `case` that stand directly in the owner in order, and their direct children in order; the first with a method named code that takes the material. In
            # found the method, in number the occurrence of its `case`, from 0. One of `branches`; `several` where the material has what no comparison is written for
            variant:
                found@ := 0
                number@ := 0U
                cells :@@ (cast: (@@) owner\\storage)
                size_t: cases := 0U, at := 0U
                while: at < length(owner)
                    slot :@@ cells + at
                    at := at + 1U
                    label :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                    if: label = 0 || Printer\\arena_name_word\\equals(arena label "case") = 0 || Printer\\arena_place\\field(arena slot) != Printer\\field\\frame
                        continue
                    holder :@KernelLmx (cast: (@KernelLmx) slot@)
                    inner :@@ (cast: (@@) holder\\storage)
                    child :size_t 0U
                    while: child < length(holder)
                        if: Printer\\arena_place\\field(arena inner + child) = Printer\\field\\frame
                            branch :@KernelLmx (cast: (@KernelLmx) (inner + child)@)
                            parts :@@ (cast: (@@) branch\\storage)
                            part :size_t 0U
                            while: part < length(branch)
                                if: Names\\arena_slot\\lookup(arena parts + part) = code && Printer\\arena_place\\field(arena parts + part) = Printer\\field\\frame
                                    fits :int Modifiers\\arena_branch_material_to_int\\takes(arena branch material)
                                    if: fits = 2
                                        return: Modifiers\\branches\\several
                                    if: fits = 1
                                        found@ := (cast: (@KernelLmx) (parts + part)@)
                                        number@ := cases
                                        return: Modifiers\\branches\\chosen
                                part := part + 1U
                        child := child + 1U
                    cases := cases + 1U
                if: cases = 0U
                    return: Modifiers\\branches\\no_case
                return: Modifiers\\branches\\no_branch
        ---
        arena_owner_types_count_found_to_int:
            arena :@KernelArena
'''))
ed('walk.lm2',('''                if: name != 0 && Printer\\arena_name_word\\equals(arena name "call") != 0 && Walk\\state_holder_to_int_call\\own_word(state name holder) != 0
                    written_call''','''                if: name != 0 && Walk\\lmx_text_to_int\\among(name "dispatch") != 0 && Walk\\state_holder_to_int_call\\own_word(state name holder) != 0
                    refused_dispatch :int Walk\\state_holder_to_int_dispatch\\refused(state holder)
                    if: refused_dispatch != 0
                        return: refused_dispatch
                if: name != 0 && Walk\\lmx_text_to_int\\among(name "call dispatch") != 0 && Walk\\state_holder_to_int_call\\own_word(state name holder) != 0
                    written_call'''),('''                if: label != 0 && Printer\\arena_name_word\\equals(arena label "call") != 0 && Walk\\state_holder_to_int_call\\own_word(state label (cast: (@KernelLmx) slot@)) != 0
''','''                if: label != 0 && Walk\\lmx_text_to_int\\among(label "dispatch") != 0 && Walk\\state_holder_to_int_call\\own_word(state label (cast: (@KernelLmx) slot@)) != 0
                    refused_dispatch :int Walk\\state_holder_to_int_dispatch\\refused(state (cast: (@KernelLmx) slot@))
                    if: refused_dispatch != 0
                        return: refused_dispatch
                if: label != 0 && Walk\\lmx_text_to_int\\among(label "call dispatch") != 0 && Walk\\state_holder_to_int_call\\own_word(state label (cast: (@KernelLmx) slot@)) != 0
'''),('''        state_holder_to_ref_lmx_call:
            state :@WalkState
            holder :@KernelLmx
            return: @KernelLmx
            unfolded:
                arena :@KernelArena state\\arena
                if: holder = 0 || length(holder) = 0U || length(holder) > 2U
                    return: 0
''','''        arena_holder_parts_to_int_dispatch:
            arena :@KernelArena
            holder :@KernelLmx
            # three cells: methods, code, args
            parts :@@
            return: int
            # the operands of `dispatch(methods, code, args)`, by place or by name: 1 where all three are written and code is a text
            read:
                parts[0] := 0
                parts[1] := 0
                parts[2] := 0
                cells :@@ (cast: (@@) holder\\storage)
                size_t: at := 0U, plain := 0U
                while: at < length(holder)
                    slot :@@ cells + at
                    at := at + 1U
                    kind :int Printer\\arena_place\\field(arena slot)
                    if: kind = Printer\\field\\comment || kind = Printer\\field\\skip || kind = Printer\\field\\mark || kind = Printer\\field\\string_mark
                        continue
                    label :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                    to :size_t plain
                    if: kind = Printer\\field\\frame && label != 0 && Printer\\arena_name_word\\equals(arena label ":=") != 0
                        pair :@KernelLmx (cast: (@KernelLmx) slot@)
                        sides :@@ (cast: (@@) pair\\storage)
                        named :@KernelLmx Names\\arena_slot\\lookup(arena sides)
                        if: length(pair) != 2U || named = 0
                            return: 0
                        to := 3U
                        if: Printer\\arena_name_word\\equals(arena named "methods") != 0
                            to := 0U
                        if: Printer\\arena_name_word\\equals(arena named "code") != 0
                            to := 1U
                        if: Printer\\arena_name_word\\equals(arena named "args") != 0
                            to := 2U
                        slot := sides + 1U
                    else:
                        plain := plain + 1U
                    if: to > 2U || parts[to] != 0
                        return: 0
                    parts[to] := (cast: (@) slot)
                if: parts[0] = 0 || parts[1] = 0 || parts[2] = 0
                    return: 0
                return: (cast: (int) (Walk\\arena_slot_to_ref_lmx_dispatch\\named(arena (cast: (@@) parts[1])) != 0))
        ---
        arena_slot_to_ref_lmx_dispatch:
            arena :@KernelArena
            slot :@@
            return: @KernelLmx
            # the name that a written text says, `"read"`: 0 where the cell is no written text, or no name of the arena is spelled so
            named:
                if: slot@ = 0 || Printer\\arena_place\\field(arena slot) != Printer\\field\\literal || Records\\value\\type_of((cast: (@byte) slot@)) != Types\\arena_to_ref_lmx\\characters(arena)
                    return: 0
                said :@KernelLmx (cast: (@KernelLmx) slot@)
                return: Names\\arena_bytes_count\\find(arena (cast: (@char) said\\storage) length(said))
        ---
        state_holder_found_number_to_int_dispatch:
            state :@WalkState
            holder :@KernelLmx
            found :@@KernelLmx
            number :@size_t
            return: int
            # the method `dispatch` calls, chosen at translation: one of Modifiers `branches`; -1 where the three are not named in the text
            chosen:
                arena :@KernelArena state\\arena
                parts :[3]@
                if: Walk\\arena_holder_parts_to_int_dispatch\\read(arena holder @parts[0]) = 0
                    return: -1
                @KernelLmx: methods := Walk\\state_slot_to_ref_lmx_addressed\\structure(state (cast: (@@) parts[0])), material := Walk\\state_slot_to_ref_lmx_addressed\\structure(state (cast: (@@) parts[2]))
                if: methods = 0 || material = 0
                    return: -1
                return: Modifiers\\arena_owner_code_material_found_number_to_int\\variant(arena methods Walk\\arena_slot_to_ref_lmx_dispatch\\named(arena (cast: (@@) parts[1])) material found number)
        ---
        state_holder_to_int_dispatch:
            state :@WalkState
            holder :@KernelLmx
            return: int
            # the words where `dispatch` calls nothing: 0 where its method is chosen
            refused:
                method :@KernelLmx 0
                number :size_t 0U
                told :int Walk\\state_holder_found_number_to_int_dispatch\\chosen(state holder @method @number)
                if: told = Modifiers\\branches\\chosen
                    return: 0
                if: told = Modifiers\\branches\\no_case
                    return: Walk\\state_rule_to_int\\refuse(state "dispatch: the Structure of the methods has no case (LMX_semantics :2321)")
                if: told = Modifiers\\branches\\no_branch
                    return: Walk\\state_rule_to_int\\refuse(state "dispatch: no branch of the case has this method and takes this material (LMX_semantics :2321)")
                if: told = -1
                    return: Walk\\state_form_to_int\\note(state "dispatch: the methods and the material are named in the text, and the code is a written text; another form" 0)
                return: Walk\\state_form_to_int\\note(state "dispatch: an element of the material that is no primitive of a name" 0)
        ---
        state_holder_to_ref_lmx_call:
            state :@WalkState
            holder :@KernelLmx
            return: @KernelLmx
            unfolded:
                arena :@KernelArena state\\arena
                head_word :@KernelLmx Names\\arena_address\\lookup(arena (cast: (@) holder))
                dispatched :@KernelLmx 0
                occurrence :size_t 0U
                parts :[3]@
                if: head_word != 0 && Printer\\arena_name_word\\equals(arena head_word "dispatch") != 0
                    if: Walk\\arena_holder_parts_to_int_dispatch\\read(arena holder @parts[0]) = 0 || Walk\\state_holder_found_number_to_int_dispatch\\chosen(state holder @dispatched @occurrence) != Modifiers\\branches\\chosen
                        return: 0
                if: holder = 0 || length(holder) = 0U || (dispatched = 0 && length(holder) > 2U)
                    return: 0
'''),('''                if: plain = 1U && code_cell = 0
                    code_cell := first_cell
                if: plain = 2U && code_cell = 0 && args_cell = 0
                    args_cell := first_cell
                    code_cell := second_cell
                if: code_cell = 0
                    return: 0
                text :@LowerText LowerOut\\to_ref_text\\new()
''','''                if: plain = 1U && code_cell = 0
                    code_cell := first_cell
                if: plain = 2U && code_cell = 0 && args_cell = 0
                    args_cell := first_cell
                    code_cell := second_cell
                if: dispatched != 0
                    code_cell := (cast: (@@) parts[0])
                    args_cell := (cast: (@@) parts[2])
                if: code_cell = 0
                    return: 0
                text :@LowerText LowerOut\\to_ref_text\\new()
'''),('''                if: Walk\\state_slot_text_to_int_path\\written(state code_cell text) != 0 || LowerOut\\text_char_to_int\\put(text '(') != 0
                    return: 0
                if: args_cell != 0
''','''                if: Walk\\state_slot_text_to_int_path\\written(state code_cell text) != 0
                    return: 0
                if: dispatched != 0
                    # the call is written as a step of the methods by the word itself, and the step takes the method chosen (state_step_out_to_int): a branch may be headed by a word of a TYPE, or be the second
                    # of its name
                    state\\dispatched := dispatched
                    if: LowerOut\\text_word_to_int\\add(text "\\\\dispatch") != 0
                        return: 0
                if: LowerOut\\text_char_to_int\\put(text '(') != 0
                    return: 0
                if: args_cell != 0
'''))
ed('interpreter.lm2',('''                if: callee = 0 && Printer\\arena_name_word\\equals(arena word "call") != 0
                    return: Interpreter\\state_slot_to_int_call\\material(state slot)
''','''                if: callee = 0 && Printer\\arena_name_word\\equals(arena word "call") != 0
                    return: Interpreter\\state_slot_to_int_call\\material(state slot)
                if: callee = 0 && Printer\\arena_name_word\\equals(arena word "dispatch") != 0
                    return: Interpreter\\state_slot_to_int_call\\dispatched(state slot)
'''),('''        # `call(@C)` and `call(@A @C)`, by names `call(args := @A, code := @C)`: the elements of A, named or not, fill the inputs of C as written actuals do
        state_slot_to_int_call:
            state :@InterpreterState
            slot :@@
            return: int
''','''        # `call(@C)` and `call(@A @C)`, by names `call(args := @A, code := @C)`: the elements of A, named or not, fill the inputs of C as written actuals do
        state_slot_to_int_call:
            state :@InterpreterState
            slot :@@
            return: int
            # `dispatch(methods, code, args)`: the branch is chosen when the call is reached; none that fits is the implicit failure `interpreter`
            dispatched:
                arena :@KernelArena state\\arena
                parts :[3]@
                if: Walk\\arena_holder_parts_to_int_dispatch\\read(arena (cast: (@KernelLmx) slot@) @parts[0]) = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "dispatch: a call of this form is not interpreted yet: dispatch(@methods \\"code\\" @args)")
                flow :int Interpreter\\state_slot_to_int\\computed(state (cast: (@@) parts[0]))
                if: flow != Interpreter\\flows\\next
                    return: flow
                methods :@KernelLmx (cast: (@KernelLmx) (cast: (uintptr_t) state\\answer\\magnitude))
                flow := Interpreter\\state_slot_to_int\\computed(state (cast: (@@) parts[2]))
                if: flow != Interpreter\\flows\\next
                    return: flow
                given :@KernelLmx (cast: (@KernelLmx) (cast: (uintptr_t) state\\answer\\magnitude))
                if: methods = 0 || given = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "a call through a null pointer")
                if: Arena\\arena_address\\held_value(arena (cast: (@byte) methods)) = 0 || Arena\\arena_address\\held_value(arena (cast: (@byte) given)) = 0 || Records\\value\\type_of((cast: (@byte) methods)) != Types\\arena_to_ref_lmx\\structure(arena) || Records\\value\\type_of((cast: (@byte) given)) != Types\\arena_to_ref_lmx\\structure(arena)
                    return: Interpreter\\state_rule_to_int\\refuse(state "dispatch: the methods and the material are Structures")
                method :@KernelLmx 0
                number :size_t 0U
                told :int Modifiers\\arena_owner_code_material_found_number_to_int\\variant(arena methods Walk\\arena_slot_to_ref_lmx_dispatch\\named(arena (cast: (@@) parts[1])) given @method @number)
                if: told = Modifiers\\branches\\several
                    return: Interpreter\\state_rule_to_int\\refuse(state "dispatch: an element of the material that is no primitive of a name is not interpreted yet")
                if: told != Modifiers\\branches\\chosen
                    return: Interpreter\\state_failure_to_int\\raised(state "dispatch: no branch of the case has this method and takes this material")
                return: Interpreter\\state_callee_actuals_labels_to_int\\handed(state method given 0)
'''))
ed('walk.lm2',('''                if: length(found) = 0U || length(found) > 2U
                    return: 0
                cells :@@ (cast: (@@) found\\storage)
                at :size_t 0U
                while: at < length(found)
                    field :int Printer\\arena_place\\field(arena cells + at)
''','''                # `dispatch` has three, and one of them is a text
                three :int Walk\\lmx_text_to_int\\among(name "dispatch")
                if: length(found) = 0U || length(found) > 2U + (cast: (size_t) three)
                    return: 0
                cells :@@ (cast: (@@) found\\storage)
                at :size_t 0U
                while: at < length(found)
                    field :int Printer\\arena_place\\field(arena cells + at)
                    if: three != 0 && field = Printer\\field\\literal
                        at := at + 1U
                        continue
'''))
ed('layout.lm2',('''            running_method :@KernelLmx
''','''            running_method :@KernelLmx
            # the Structure whose elements the next call takes as its actuals, `args` of `call` and `dispatch`: a record of it, `x :int 3`, is the value of x and no declaration handed over
            material :@KernelLmx
'''))
ed('interpreter.lm2',('''                return: Interpreter\\state_callee_actuals_labels_to_int\\handed(state method material_of 0)
''','''                state\\material := material_of
                return: Interpreter\\state_callee_actuals_labels_to_int\\handed(state method material_of 0)
'''),('''                return: Interpreter\\state_callee_actuals_labels_to_int\\handed(state method given 0)
''','''                state\\material := given
                return: Interpreter\\state_callee_actuals_labels_to_int\\handed(state method given 0)
'''),('''                inputs :size_t Interpreter\\state_group_label_to_size_t\\inputs(state callee\\parent 0)
                present :@byte (cast: (@byte) Memory\\count_size\\allocate(inputs + 1U 1U))
                if: present = 0
                    return: Interpreter\\flows\\memory
                at :size_t 0U
                while: flow = Interpreter\\flows\\next && at < inputs
''','''                of_material :int (cast: (int) (state\\material != 0 && state\\material = actuals))
                state\\material := 0
                inputs :size_t Interpreter\\state_group_label_to_size_t\\inputs(state callee\\parent 0)
                present :@byte (cast: (@byte) Memory\\count_size\\allocate(inputs + 1U 1U))
                if: present = 0
                    return: Interpreter\\flows\\memory
                at :size_t 0U
                while: flow = Interpreter\\flows\\next && at < inputs
'''),('''                    if: flow = Interpreter\\flows\\next && Interpreter\\state_group_label_marker_to_int\\is_type(state callee\\parent label) != 0
                        flow := Interpreter\\state_slot_to_int\\computed(state valued)
''','''                    of_record :int (cast: (int) (of_material != 0 && marked = Printer\\field\\record))
                    if: of_record != 0
                        label := Names\\arena_slot\\lookup(arena cells + at)
                    if: flow = Interpreter\\flows\\next && Interpreter\\state_group_label_marker_to_int\\is_type(state callee\\parent label) != 0
                        flow := Interpreter\\state_slot_to_int\\computed(state valued)
'''),('''                            # a written group of values is data, never a piece of code
                            if: Walk\\state_data_group_to_ref_lmx\\written(walking valued) = 0 && Interpreter''','''                            if: of_record != 0
                                flow := Interpreter\\state_record_value_to_int\\loaded(state (cast: (@byte) valued@) state\\answer)
                                Memory\\destination_source_count\\copy(state\\values + from + target, state\\answer, sizeof(StaticValue))
                                present[target] := 1
                                next := target + 1U
                                at := at + 1U
                                continue
                            # a written group of values is data, never a piece of code
                            if: Walk\\state_data_group_to_ref_lmx\\written(walking valued) = 0 && Interpreter'''))
ed('walk.lm2',('''                while: at < length(holder)
                    label :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                    if: Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame && label != 0 && Printer\\arena_name_word\\equals(arena label ":=") != 0
                        pair :@KernelLmx (cast: (@KernelLmx) cells[at])
                        sides :@@ (cast: (@@) pair\\storage)
                        named :@KernelLmx Names\\arena_slot\\lookup(arena sides)
                        if: length(pair) != 2U || named = 0
                            return: 0
                        if: Printer\\arena_name_word\\equals(arena named "code") != 0
                            code_cell''','''                # the operands of `dispatch` are read above
                while: at < length(holder) && dispatched = 0
                    label :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                    if: Printer\\arena_place\\field(arena cells + at) = Printer\\field\\frame && label != 0 && Printer\\arena_name_word\\equals(arena label ":=") != 0
                        pair :@KernelLmx (cast: (@KernelLmx) cells[at])
                        sides :@@ (cast: (@@) pair\\storage)
                        named :@KernelLmx Names\\arena_slot\\lookup(arena sides)
                        if: length(pair) != 2U || named = 0
                            return: 0
                        if: Printer\\arena_name_word\\equals(arena named "code") != 0
                            code_cell'''),('''                group :@KernelLmx out\\container
                state\\wanted := name
                callee :@KernelLmx chosen
''','''                group :@KernelLmx out\\container
                state\\wanted := name
                # the step that `dispatch` made of itself: its method is chosen
                if: chosen = 0 && state\\dispatched != 0 && Printer\\arena_name_word\\equals(arena name "dispatch") != 0
                    chosen := state\\dispatched
                    group := chosen\\parent
                callee :@KernelLmx chosen
'''))
q=sys.argv[1]+'/layout.lm2'; s=open(q,encoding='utf-8').read()
k=[l for l in s.split('\n') if 'stated_serial :size_t' in l]; assert len(k)==1,k
s=s.replace(k[0]+'\n',k[0]+'\n            # the method that the last `dispatch(methods, code, args)` chose (kernel/walk.lm2 state_holder_to_ref_lmx_call)\n            dispatched :@KernelLmx\n'); open(q,'w',encoding='utf-8').write(s)
print('dispatch lies')
