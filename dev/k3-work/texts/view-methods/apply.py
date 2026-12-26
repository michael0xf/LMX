# apply.py KERNELFOLDER: a pointer to a Structure that holds methods (over 700447ced0, after ../nested-rows/apply.py and ../field-call/apply.py). Exact lines, each once.
import sys
D=sys.argv[1]+'/'
def edit(f,pairs):
    t=open(D+f,encoding='utf-8').read()
    for a,b in pairs:
        if t.count(a)!=1: sys.exit('%s: %d times: %s'%(f,t.count(a),a[:120]))
        t=t.replace(a,b)
    open(D+f,'w',encoding='utf-8').write(t)
edit('walk.lm2',[
('''                owner :@KernelLmx (cast: (@KernelLmx) ((cast: (@KernelTypeFields) target\\storage)\\target)@)
                if: Walk\\state_holder_to_int\\holds_code(state owner) != 0
                    return: 0
                return: owner
''','''                owner :@KernelLmx (cast: (@KernelLmx) ((cast: (@KernelTypeFields) target\\storage)\\target)@)
                # a Structure that holds groups of methods beside its data is a Model as one of data alone (STRUCTURE-AND-MODEL-20261225.md, the ruling of 26 December); a method, a group
                # with inputs and a `return:` of its own, and a signature are none
                if: Walk\\state_holder_to_int\\holds_code(state owner) != 0
                    if: owner = 0 || Walk\\state_group_to_int\\declares_result(state owner) != 0 || Unit\\state_slot_to_int\\holds_method(state (cast: (@@) @owner)) = 0
                        return: 0
                return: owner
'''),
('''                    if: Names\\arena_slot\\lookup(arena ours + at) != Names\\arena_slot\\lookup(arena theirs + at)
                        return: 1
                    if: Printer\\arena_place\\field(arena ours + at) = Printer\\field\\record && Printer\\arena_place\\field(arena theirs + at) = Printer\\field\\record
''','''                    if: Names\\arena_slot\\lookup(arena ours + at) != Names\\arena_slot\\lookup(arena theirs + at)
                        return: 1
                    # a cell that is a method or holds methods is equal to itself only: another body is another function, and compiled code would call the Model's
                    if: (ours + at)@ != (theirs + at)@ && (UnitDeclarations\\arena_slot_to_int\\is_method(arena ours + at) != 0 || UnitDeclarations\\arena_slot_to_int\\is_method(arena theirs + at) != 0)
                        return: 1
                    if: Printer\\arena_place\\field(arena ours + at) = Printer\\field\\record && Printer\\arena_place\\field(arena theirs + at) = Printer\\field\\record
''')])
# STEP 3, its exact part: `p\group\go(args)`, a method that takes nothing of the Structure it stands in: the Model's function is the function of every Structure that the place may hold
# (tiers 0 and 1). A method that needs a place of its Structure must take the OCCURRENCE's, read through p: not written yet, by words, never the Model's own place
edit('layout.lm2',[('''            path_cell :@@, path_owner :@KernelLmx
            method_ref :@KernelLmx
''','''            path_cell :@@, path_owner :@KernelLmx
            # the Model of the pointer whose target the path goes into, while container is a group of methods inside it; 0 where the path names the Structure itself
            view :@KernelLmx
            method_ref :@KernelLmx
'''),
('''            called_field :@@
''','''            called_field :@@
            # the Model of the pointer behind which the called method stands (`p\\\\group\\\\go(args)`); 0 where the path names its Structure
            called_view :@KernelLmx
''')])
edit('unit.lm2',[('''                state\\called_field := 0
''','''                state\\called_field := 0
                state\\called_view := 0
''')])
edit('walk.lm2',[
('''                made\\path_owner := 0
                made\\method_ref := 0
''','''                made\\path_owner := 0
                made\\view := 0
                made\\method_ref := 0
'''),
('''                state\\callee := 0
                state\\called_field := 0
                field_cell :@@ 0
''','''                state\\callee := 0
                state\\called_field := 0
                state\\called_view := 0
                field_cell :@@ 0
'''),
('''                    state\\pathtype := Walk\\state_type_slot_to_ref_lmx\\step(state state\\pathtype step)
                    state\\steptype := state\\pathtype
                    Walk\\state_name_place_to_int\\row(state name 5)
''','''                    # a group of methods inside the Structure that a pointer points at
                    if: out\\container = 0 && state\\pathtype != 0 && state\\flat != 0
                        behind :@KernelLmx Walk\\state_model_to_ref_lmx\\of_type(state state\\pathtype 0)
                        if: behind != 0
                            kept_behind :int state\\named
                            state\\named := 0
                            inside :@KernelLmx Walk\\state_holder_name_to_ref_lmx\\level(state behind name)
                            is_group :int (cast: (int) (state\\named = 1 && inside != 0 && Unit\\state_slot_to_int\\holds_method(state (cast: (@@) @inside)) != 0))
                            state\\named := kept_behind
                            if: is_group != 0
                                out\\container := inside
                                out\\view := behind
                                state\\pathtype := 0
                                return: 0
                    state\\pathtype := Walk\\state_type_slot_to_ref_lmx\\step(state state\\pathtype step)
                    state\\steptype := state\\pathtype
                    Walk\\state_name_place_to_int\\row(state name 5)
'''),
('''                if: field = Printer\\field\\atom
                    if: out\\container != 0
                        inner :@KernelLmx Walk\\state_holder_name_to_ref_lmx\\level(state out\\container name)
                        level_named :int state\\named
''','''                if: field = Printer\\field\\atom
                    if: out\\container != 0
                        inner :@KernelLmx Walk\\state_holder_name_to_ref_lmx\\level(state out\\container name)
                        level_named :int state\\named
                        # behind a pointer only the way to a method is written: a place there is the target's, not the Model's
                        if: out\\view != 0 && (level_named != 1 || inner = 0 || Unit\\state_slot_to_int\\holds_method(state (cast: (@@) @inner)) = 0)
                            state\\wanted := name
                            return: Walk\\state_form_to_int\\note(state "a place of a group of methods behind a pointer to its Structure" 0)
'''),
('''                if: state\\named != 1 && state\\flat != 0 && group != state\\group
''','''                if: state\\named != 1 && state\\flat != 0 && group != state\\group && out\\view = 0
'''),
('''                state\\called_shape := field_shape
                state\\called_method := field_method
''','''                state\\called_shape := field_shape
                state\\called_method := field_method
                state\\called_view := out\\view
                out\\view := 0
'''),
('''                current :@KernelLmx state\\pathtype
                if: outcome = 0 && out\\container != 0
''','''                if: outcome = 0 && out\\view != 0
                    return: Walk\\state_form_to_int\\note(state "a method behind a pointer to its Structure that is named and not called" 0)
                current :@KernelLmx state\\pathtype
                if: outcome = 0 && out\\container != 0
'''),
('''                pathed :int named_path()
                state\\guard_callee := 0
                if: pathed != 0
                    return: pathed
                if: after = 0U
                    plain_text :int Walk\\state_slot_text_to_int\\emit(state frame text)
                    if: plain_text != 0
                        return: plain_text
''','''                view :@KernelLmx state\\called_view
                state\\called_view := 0
                viewed_method :@KernelLmx state\\callee
                if: view != 0 && Walk\\state_method_view_to_int\\apart(state viewed_method view) = 0
                    state\\wanted := Names\\arena_address\\lookup(arena (cast: (@) viewed_method))
                    return: Walk\\state_form_to_int\\note(state "a method behind a pointer that uses its own Structure: the places of the Structure the pointer holds are not handed to it" 0)
                pathed :int named_path()
                state\\guard_callee := 0
                if: pathed != 0
                    return: pathed
                actuals_from :size_t text\\used
                if: after = 0U
                    plain_text :int Walk\\state_slot_text_to_int\\emit(state frame text)
                    if: plain_text != 0
                        return: plain_text
                    if: view != 0 && Walk\\text_size_to_size_t\\actuals(text actuals_from) != Walk\\state_method_view_to_size_t\\taken(state viewed_method view)
                        state\\wanted := Names\\arena_address\\lookup(arena (cast: (@) viewed_method))
                        return: Walk\\state_form_to_int\\note(state "a method behind a pointer that uses its own Structure: the places of the Structure the pointer holds are not handed to it" 0)
'''),
('''                called_text :int Walk\\state_slot_text_to_int\\emit(state frame text)
                if: called_text != 0
                    return: called_text
''','''                if: view != 0
                    return: Walk\\state_form_to_int\\note(state "a step after a call of a method behind a pointer" 0)
                called_text :int Walk\\state_slot_text_to_int\\emit(state frame text)
                if: called_text != 0
                    return: called_text
'''),
('''        state_shape_to_ref_lmx:
''','''        state_method_view_to_int:
            state :@WalkState
            method :@KernelLmx
            view :@KernelLmx
            return: int
            # 1 where the text of method names nothing that stands in view: no path with a leading `\\\\`, no method or group of the Structures between it and view (the places of those that it names are
            # hidden actuals of the call, which the caller counts). 0 where it does, or where memory is short
            apart:
                arena :@KernelArena state\\arena
                room :size_t 64U
                stack :@@ (cast: (@@) Memory\\count_size\\allocate(room sizeof(@)))
                positions :@size_t (cast: (@size_t) Memory\\count_size\\allocate(room sizeof(size_t)))
                answer :int 1
                if: stack = 0 || positions = 0
                    answer := 0
                depth :size_t 1U
                if: answer != 0
                    stack[0] := (cast: (@) method)
                    positions[0] := 0U
                kept :int state\\named
                while: answer != 0 && depth > 0U
                    node :@KernelLmx (cast: (@KernelLmx) stack[depth - 1U])
                    at :size_t positions[depth - 1U]
                    if: at >= length(node)
                        depth := depth - 1U
                        continue
                    positions[depth - 1U] := at + 1U
                    here :@@ (cast: (@@) node\\storage) + at
                    if: Records\\value\\type_of((cast: (@byte) here@)) = Types\\arena_to_ref_lmx\\structure(arena) && Walk\\state_slot_to_int\\lexical(state here) != 0
                        answer := 0
                    name :@KernelLmx Names\\arena_slot\\lookup(arena here)
                    if: answer != 0 && name != 0 && Printer\\arena_name\\composite(arena name) = 0
                        holder :@KernelLmx method\\parent
                        while: holder != 0 && answer != 0
                            state\\named := 0
                            met :@KernelLmx Walk\\state_holder_name_to_ref_lmx\\level(state holder name)
                            if: state\\named != 0 && met != 0 && Walk\\state_slot_to_int\\callable(state (cast: (@@) @met)) != 0
                                answer := 0
                            if: holder = view
                                break
                            holder := holder\\parent
                    if: answer != 0 && Records\\value\\type_of((cast: (@byte) here@)) = Types\\arena_to_ref_lmx\\structure(arena)
                        if: depth >= room
                            answer := 0
                        else:
                            stack[depth] := here@
                            positions[depth] := 0U
                            depth := depth + 1U
                state\\named := kept
                Memory\\address\\free(stack)
                Memory\\address\\free(positions)
                return: answer
        ---
        state_method_view_to_size_t:
            state :@WalkState
            method :@KernelLmx
            view :@KernelLmx
            return: size_t
            # how many actuals the function of method takes when it takes nothing of view: its inputs, and the places of its failures
            taken:
                group :@KernelLmx Walk\\method_group_to_ref_lmx\\of(state method)
                count :size_t 0U
                state\\want_on := 0
                Walk\\state_container_cell_size_to_int\\before(state group 0 @count)
                if: Walk\\state_default_to_int\\any(state group) != 0
                    count := count + 1U
                if: Walk\\state_holder_to_int_faults\\any(state group) != 0
                    count := count + 1U
                    values :@LowerText LowerOut\\to_ref_text\\new()
                    if: values != 0
                        Walk\\state_group_text_to_int_values\\formals(state group values)
                        at :size_t 0U
                        while: at < values\\used
                            if: values\\bytes[at] = '\\n'
                                count := count + 1U
                            at := at + 1U
                        LowerOut\\text_to_int\\release(values)
                return: count
        ---
        text_size_to_size_t:
            text :@LowerText
            from :size_t
            return: size_t
            # how many actuals stand in the brackets that open at from
            actuals:
                size_t: at := from + 1U, count := 0U, open := 0U
                quote :char 0
                while: at < text\\used
                    one :char text\\bytes[at]
                    if: quote != 0
                        if: one = 92
                            at := at + 1U
                        if: one = quote
                            quote := 0
                    else:
                        if: one = 34 || one = 39
                            quote := one
                        if: one = '(' || one = '['
                            open := open + 1U
                        if: one = ')' || one = ']'
                            if: open = 0U
                                return: count
                            open := open - 1U
                        if: count = 0U && one != ' '
                            count := 1U
                        if: one = ',' && open = 0U
                            count := count + 1U
                    at := at + 1U
                return: count
        ---
        state_shape_to_ref_lmx:
''')])
