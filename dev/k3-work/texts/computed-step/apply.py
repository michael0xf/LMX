# apply.py KERNELFOLDER: a path that begins with an expression whose value points at a Structure of the program, `(pick())\n`. walk.lm2; over the files of 204 with ../reader-general
import sys,os
p=os.path.join(sys.argv[1],'walk.lm2'); t=open(p,encoding='utf-8').read(); n=0
def lay(o,w):
    global t,n
    assert t.count(o)==1,(t.count(o),o[:100]); t=t.replace(o,w); n+=1
# the base of the fields that are read through a pointer: a place of the graph, or the value of the step `from` itself
lay(r'''                if: at = from
                    state\graph_type := cell_type
                    return: Walk\state_owner_leaf_text_to_int\graph_place(state owner cell text)
''',r'''                if: at = from && cell = 0
                    # the pointer is the value of an expression of the path: it is computed once, for it stands once in what is written
                    state\structures := Walk\state_slot_to_int\base(state operands + from)
                    if: LowerOut\text_char_to_int\put(text '(') != 0
                        return: 2
                    computed :int Walk\state_slot_text_to_int\node(state operands + from text)
                    state\structures := 0
                    if: computed != 0
                        return: computed
                    if: LowerOut\text_char_to_int\put(text ')') != 0
                        return: 2
                    return: 0
                if: at = from
                    state\graph_type := cell_type
                    return: Walk\state_owner_leaf_text_to_int\graph_place(state owner cell text)
''')
lay(r'''        state_through_fields_text_to_int:
''',r'''        state_begun_path_text_to_int:
            state :@WalkState
            holder :@KernelLmx
            text :@LowerText
            return: int
            # a path whose first operand is an expression in brackets with a pointer to a Structure of the program for its value, `(pick())\n`: the fields are read through that pointer, as through a
            # place that holds one; 0 where it is written, -1 where the path does not begin so
            begun:
                arena :@KernelArena state\arena
                operands :@@ (cast: (@@) holder\storage)
                if: Printer\arena_place\field(arena operands) != Printer\field\group || length(holder) < 2U
                    return: -1
                cell :@WalkType Walk\state_to_ref_type\cell(state)
                if: cell = 0
                    return: Walk\state_form_to_int\note(state "depth")
                state\structures := Walk\state_slot_to_int\base(state operands)
                outcome :int Walk\state_slot_out_to_int\type(state operands cell)
                state\structures := 0
                type :@KernelLmx cell\type
                state\top := state\top - 1U
                if: outcome != 0 || type = 0
                    return: -1
                pointed :@KernelLmx Walk\state_model_to_ref_lmx\of_type(state type 0)
                if: pointed = 0
                    return: -1
                return: Walk\state_through_fields_text_to_int\written(state holder length(holder) - 1U 0U pointed 0 0 type text)
        ---
        state_through_fields_text_to_int:
''')
lay(r'''                # a numbered step through a pointer, `S\(1)field`, `S\(i)field` (html 13.1.1): a number known here gives''',r'''                if: state\flat != 0
                    begun_so :int Walk\state_begun_path_text_to_int\begun(state holder text)
                    if: begun_so != -1
                        return: begun_so
                # a numbered step through a pointer, `S\(1)field`, `S\(i)field` (html 13.1.1): a number known here gives''')
# a computed step, `p\(E)\x` (LMX_grammar, Paths, computed steps: «A computation Structure in a slot evaluates in the current frame and must return the pointer for the next transition»): the
# path goes on from what E points at, so it is the path `(E)\x`, and where E is the last step, `(E)@`
lay(r'''        state_begun_path_text_to_int:
''',r'''        state_slot_at_to_ref_ref:
            state :@WalkState
            slot :@@
            at :size_t
            return: @@
            # the path that goes on from its computed step, `(E)\x`, or `(E)@` where that step is the last; 0 where memory is short
            going_on:
                arena :@KernelArena state\arena
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                operands :@@ (cast: (@@) holder\storage)
                carrier :@KernelLmx Graph\arena_parent_count\create(arena holder\parent 1U)
                begun :@ operands[at]
                if: Printer\arena_place\field(arena operands + at) != Printer\field\group
                    bracket :@KernelLmx Graph\arena_parent_count\create(arena holder\parent 1U)
                    if: bracket = 0
                        return: 0
                    ((cast: (@@) bracket\storage))[0] := begun
                    begun := (cast: (@) bracket)
                left :size_t length(holder) - at
                made :@KernelLmx 0
                if: left = 1U
                    made := Operations\list_name_count_to_ref_lmx\make(state\ops state\ops\post_address 1U)
                else:
                    made := Operations\list_name_count_to_ref_lmx\make(state\ops state\ops\step left)
                if: carrier = 0 || made = 0
                    return: 0
                made\parent := holder\parent
                cells :@@ (cast: (@@) made\storage)
                cells[0] := begun
                k :size_t 1U
                while: k < left
                    cells[k] := operands[at + k]
                    k := k + 1U
                ((cast: (@@) carrier\storage))[0] := (cast: (@) made)
                return: (cast: (@@) carrier\storage)
        ---
        state_begun_path_text_to_int:
''')
for sig,go in((r'''                if: Walk\state_size_to_int\grown(state 1U) != 0
                    return: Walk\state_form_to_int\note(state "depth")
                # the operator `sys.c\zero(c.T)`: a value of the TYPE of C that the call names''','Walk\\state_slot_out_to_int\\type(state onward out)'),
              (r'''                folded :int constant()
                if: folded != 0
                    return: (cast: (int) (folded = 2))
                # the operator of the language `sys.c\zero(c.T)`''','Walk\\state_slot_text_to_int\\node(state onward text)')):
    lay(sig,r'''                # a computed step: the path is the one that goes on from it
                computed_at :size_t Operations\list_slot_to_size_t\computed_step(state\ops slot)
                if: computed_at != 0U
                    if: Operations\list_slot_at_to_int\running(state\ops slot computed_at) != 0
                        return: Walk\state_form_to_int\note(state "a computed step after a step that runs")
CHECK                    onward :@@ Walk\state_slot_at_to_ref_ref\going_on(state slot computed_at)
                    if: onward = 0
                        return: 2
                    return: GO
'''.replace('GO',go).replace('CHECK',r'''                    # «must return the pointer for the next transition»
                    shown_step :@WalkType Walk\state_to_ref_type\cell(state)
                    if: shown_step = 0
                        return: Walk\state_form_to_int\note(state "depth")
                    step_place :@@ (cast: (@@) holder\storage) + computed_at
                    if: Printer\arena_place\field(state\arena step_place) = Printer\field\group
                        step_place := (cast: (@@) (cast: (@KernelLmx) step_place@)\storage)
                    step_outcome :int Walk\state_slot_out_to_int\type(state step_place shown_step)
                    step_type :@KernelLmx shown_step\type
                    state\top := state\top - 1U
                    if: step_outcome != 0
                        return: step_outcome
                    if: step_type != 0 && Walk\arena_type_to_int\number(state\arena step_type) != 0
                        return: Walk\state_rule_to_int\refuse(state "a computed step of a path gives no pointer")
''' if 'type(' in go else '')+sig)
open(p,'w',encoding='utf-8').write(t); print('walk.lm2',n)
p=os.path.join(sys.argv[1],'operations.lm2'); t=open(p,encoding='utf-8').read(); n=0
lay("        list_name_count_to_ref_lmx:\n",r'''        list_slot_to_size_t:
            list :@OperationList
            slot :@@
            return: size_t
            # the position of the last step of a path that is a computation, in brackets or an operation of a sign (`p\(next(x))`, `p\@f`, `p\field@`): the path goes on from the pointer it gives; 0 where
            # no step is one. `choose` in brackets selects by the path it stands in and is a step of its own kind
            computed_step:
                arena :@KernelArena list\arena
                holder :@KernelLmx (cast: (@KernelLmx) slot@)
                operands :@@ (cast: (@@) holder\storage)
                at :size_t length(holder)
                while: at > 1U
                    at := at - 1U
                    field :int Printer\arena_place\field(arena operands + at)
                    if: field = Printer\field\group && length((cast: (@KernelLmx) (operands + at)@)) = 1U
                        inner :@@ (cast: (@@) (cast: (@KernelLmx) (operands + at)@)\storage)
                        chooser :@KernelLmx Names\arena_slot\lookup(arena inner)
                        if: chooser = 0 || Printer\arena_place\field(arena inner) != Printer\field\frame || Printer\arena_name\composite(arena chooser) != 0 || Printer\arena_name_word\equals(arena chooser "choose") = 0
                            return: at
                    # an operation of a sign, which a call is not
                    if: field = Printer\field\frame
                        sign :@KernelLmx Names\arena_slot\lookup(arena operands + at)
                        if: sign != 0 && Printer\arena_name\composite(arena sign) = 0 && Operations\list_name_to_ref_sign\row(list sign) != 0 && Operations\list_node_to_int\usage(list (cast: (@KernelLmx) (operands + at)@)) != 0
                            return: at
                return: 0U
        ---
        list_slot_at_to_int:
            list :@OperationList
            slot :@@
            at :size_t
            return: int
            # whether a step before the computed one runs something: it would have to run too, and nothing of it would be read
            running:
                arena :@KernelArena list\arena
                operands :@@ (cast: (@@) (cast: (@KernelLmx) slot@)\storage)
                k :size_t 0U
                while: k < at
                    if: Printer\arena_place\field(arena operands + k) != Printer\field\atom
                        return: 1
                    k := k + 1U
                return: 0
        ---
        list_name_count_to_ref_lmx:
''')
open(p,'w',encoding='utf-8').write(t); print('operations.lm2',n)
# THE INTERPRETER: the same, with nothing made: the computation is done in the current frame, and the path goes on from the pointer it gives
p=os.path.join(sys.argv[1],'layout.lm2'); t=open(p,encoding='utf-8').read(); n=0
lay(r'''            # why a library of numbers refused, 0 where none did (kernel/interpreter_numbers.lm2)
''',r'''            # the Structure that the computed step of a path has pointed at, between the two readers of the path (Interpreter state_holder_to_int recorded and based); 0 at any other time
            stepped_to :@KernelLmx
            # why a library of numbers refused, 0 where none did (kernel/interpreter_numbers.lm2)
''')
open(p,'w',encoding='utf-8').write(t); print('layout.lm2',n)
p=os.path.join(sys.argv[1],'interpreter.lm2'); t=open(p,encoding='utf-8').read(); n=0
# what a pointer points at, as the target: once for `E@` and for a path that ends in a computed step
lay(r'''                flow :int Interpreter\state_slot_to_int\computed(state (cast: (@@) holder\storage))
                if: flow != Interpreter\flows\next
                    return: flow
                answer :@StaticValue state\answer
                if: Interpreter\state_type_to_int\pointered(state answer\type) = 0
                    return: Interpreter\state_rule_to_int\refuse(state "a dereference of what is no pointer")
''',r'''                return: Interpreter\state_slot_to_int\aimed_at_by(state (cast: (@@) holder\storage))
            # the place that the pointer points at which the expression at slot gives, into state\target
            aimed_at_by:
                arena :@KernelArena state\arena
                state\aimed_type := 0
                flow :int Interpreter\state_slot_to_int\computed(state slot)
                if: flow != Interpreter\flows\next
                    return: flow
                answer :@StaticValue state\answer
                if: Interpreter\state_type_to_int\pointered(state answer\type) = 0
                    return: Interpreter\state_rule_to_int\refuse(state "a dereference of what is no pointer")
''')
lay(r'''                if: length(holder) < 2U || Interpreter\state_slot_to_int\fronted(state steps) != 0
                    return: apart
''',r'''                state\stepped_to := 0
                stepping :size_t Operations\list_slot_to_size_t\computed_step(state\list (cast: (@@) @holder))
                if: stepping != 0U
                    if: Operations\list_slot_at_to_int\running(state\list (cast: (@@) @holder) stepping) != 0
                        return: Interpreter\state_rule_to_int\refuse(state "a computed step after a step that runs is not interpreted yet")
                    given_by :@@ steps + stepping
                    if: Printer\arena_place\field(arena given_by) = Printer\field\group
                        given_by := (cast: (@@) (cast: (@KernelLmx) given_by@)\storage)
                    if: stepping + 1U = length(holder)
                        return: Interpreter\state_slot_to_int\aimed_at_by(state given_by)
                    gave :int Interpreter\state_slot_to_int\computed(state given_by)
                    if: gave != Interpreter\flows\next
                        return: gave
                    next_at :uintptr_t (cast: (uintptr_t) state\answer\magnitude)
                    next_as :@KernelLmx state\answer\type
                    if: Interpreter\state_type_to_int\pointered(state next_as) = 0
                        return: Interpreter\state_rule_to_int\refuse(state "a computed step of a path gives no pointer")
                    if: next_at = 0U
                        return: Interpreter\state_rule_to_int\refuse(state "a dereference of a null pointer")
                    if: Interpreter\state_type_to_ref_lmx_record\registered(state next_as) != 0
                        return: Interpreter\state_holder_place_type_itself_to_int\walked(state holder (cast: (@byte) @next_at) next_as 0 stepping + 1U)
                    next_place :@byte (cast: (@byte) next_at)
                    if: Arena\arena_address\held_value(arena next_place) = 0 && Interpreter\frame_top_to_int\owned(state\frame state\own_top) = 0
                        return: Interpreter\state_rule_to_int\refuse(state "a pointer to what the interpreter holds no record of")
                    if: Records\value\type_of(next_place) != Types\arena_to_ref_lmx\structure(arena)
                        return: Interpreter\state_rule_to_int\refuse(state "a path through a pointer to no Structure is not interpreted yet")
                    state\stepped_to := (cast: (@KernelLmx) next_place)
                    return: apart
                if: length(holder) < 2U || Interpreter\state_slot_to_int\fronted(state steps) != 0
                    return: apart
''')
lay(r'''                    return: Interpreter\state_rule_to_int\refuse(state "a path of one step is not interpreted yet")
                first :@@ steps
''',r'''                    return: Interpreter\state_rule_to_int\refuse(state "a path of one step is not interpreted yet")
                # the computed step has been done: the names behind it are those of what it points at
                if: state\stepped_to != 0
                    from_step :@KernelLmx state\stepped_to
                    state\stepped_to := 0
                    behind :size_t Operations\list_slot_to_size_t\computed_step(state\list (cast: (@@) @holder)) + 1U
                    while: from_step != 0 && behind + 1U < length(holder)
                        from_step := Interpreter\state_base_step_to_ref_lmx\reached(state from_step steps + behind)
                        behind := behind + 1U
                    if: from_step = 0
                        return: Interpreter\state_rule_to_int\refuse(state "a path whose Structure is not found is not interpreted yet")
                    state\target := (cast: (@byte) from_step)
                    return: Interpreter\flows\next
                first :@@ steps
''')
# `(pick())\n`: a pointer to a Structure of the program, given by an expression
lay(r'''                    if: Interpreter\state_type_to_ref_lmx_record\registered(state of_type) = 0
                        return: Interpreter\state_rule_to_int\refuse(state "a path from an expression that is no pointer to a record of C is not interpreted yet")
''',r'''                    if: Interpreter\state_type_to_ref_lmx_record\registered(state of_type) = 0
                        if: Interpreter\state_type_to_int\pointered(state of_type) = 0
                            return: Interpreter\state_rule_to_int\refuse(state "a path from an expression that is no pointer to a record of C is not interpreted yet")
                        if: pointed = 0U
                            return: Interpreter\state_rule_to_int\refuse(state "a dereference of a null pointer")
                        given_place :@byte (cast: (@byte) pointed)
                        if: Arena\arena_address\held_value(arena given_place) = 0 && Interpreter\frame_top_to_int\owned(state\frame state\own_top) = 0
                            return: Interpreter\state_rule_to_int\refuse(state "a pointer to what the interpreter holds no record of")
                        if: Records\value\type_of(given_place) != Types\arena_to_ref_lmx\structure(arena)
                            return: Interpreter\state_rule_to_int\refuse(state "a path through a pointer to no Structure is not interpreted yet")
                        state\stepped_to := (cast: (@KernelLmx) given_place)
                        return: -1
''')
# a path whose last step is a computation is no call
lay(r'''                    if: Printer\arena_place\field(arena steps + length(holder) - 1U) != Printer\field\frame
                        fixed :int''',r'''                    if: Printer\arena_place\field(arena steps + length(holder) - 1U) != Printer\field\frame || Operations\list_slot_to_size_t\computed_step(state\list slot) + 1U = length(holder)
                        fixed :int''')
open(p,'w',encoding='utf-8').write(t); print('interpreter.lm2',n)
