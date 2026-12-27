# apply_through.py KERNEL_FOLDER: `type@(p)` on both roads (LMX_semantics, the TYPE of a place): the TYPE at the end of the pointer chain of p, nil (0) on a null pointer at
# any step. The grouper is not changed: it reads `type@` as the suffix node `var@` over the word `type`; where the program has no `type` of its own and such a node heads a
# call, it is this operator (`f@(x)`, a call through a pointer that stands in a name, stays what it is).
import io, sys
K = sys.argv[1]
def edit(name, pairs):
    p = K + "/" + name
    raw = io.open(p, encoding="utf-8", newline="").read()
    nl = "\r\n" if "\r\n" in raw else "\n"
    s = raw.replace("\r\n", "\n")
    for old, new in pairs:
        assert s.count(old) == 1, (name, old[:70], s.count(old))
        s = s.replace(old, new)
    io.open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))

edit("records.lm2", [("""        item_owner_to_int:
""", """        # `type@(p)` of a program: follow the depth pointers of the chain, 0 (nil) on a null at any step; the TYPE of the end: by the system name where it is given, else the one
        # the value at the end carries (an Array's header; a Structure is its own TYPE)
        through_to_ref_lmx:
            value :@
            depth :size_t
            word :@char
            bytes :size_t
            return: @KernelLmx
            followed:
                at :@ value
                level :size_t 0U
                while: level < depth
                    if: at = 0
                        return: 0
                    level := level + 1U
                    if: level < depth
                        at := ((cast: (@@) at))[0]
                arena :@KernelArena Thread\\item_to_ref_KernelArena\\arena(Thread\\ref_lmx\\current())
                if: arena = 0
                    return: 0
                if: bytes != 0U
                    return: Types\\arena_bytes_description\\get(arena word bytes)
                described :@KernelLmx Records\\value\\type_of((cast: (@byte) at))
                if: described = Types\\arena_to_ref_lmx\\structure(arena)
                    return: (cast: (@KernelLmx) at)
                return: described
        ---
        item_owner_to_int:
""")])

edit("walk.lm2", [
# typing
("""                sys_method :@KernelLmx 0
                if: label != 0 && Walk\\lmx_system_to_int\\is(label) != 0
                    sys_method := Walk\\state_sys_to_ref_lmx\\method(state label)
""", """                # `type@(p)`: the TYPE at the end of the chain, an lmx value
                if: label != 0 && Walk\\state_head_to_int\\through(state label) != 0 && length((cast: (@KernelLmx) slot@)) = 1U
                    given_at :@WalkType Walk\\state_to_ref_type\\cell(state)
                    if: given_at = 0
                        return: 1
                    shaped_at :int Walk\\state_slot_out_to_int\\type(state (cast: (@@) ((cast: (@KernelLmx) slot@))\\storage) given_at)
                    state\\top := state\\top - 1U
                    if: shaped_at != 0
                        return: shaped_at
                    if: given_at\\type = 0 || (Walk\\arena_type_to_int\\pointer(arena given_at\\type) = 0 && Walk\\arena_type_to_int\\array(arena given_at\\type) = 0)
                        return: Walk\\state_rule_to_int\\refuse(state "type@ takes a pointer")
                    out\\sort := Operations\\sorts\\value
                    out\\type := Types\\arena_to_ref_lmx\\lmx_pointer(arena)
                    return: 0
                sys_method :@KernelLmx 0
                if: label != 0 && Walk\\lmx_system_to_int\\is(label) != 0
                    sys_method := Walk\\state_sys_to_ref_lmx\\method(state label)
"""),
# writing
("""                if: Walk\\lmx_text_to_int\\among(name "type") != 0
                    if: length(holder) != 1U
""", """                if: name != 0 && Walk\\state_head_to_int\\through(state name) != 0 && length(holder) = 1U
                    cell_of :@WalkType Walk\\state_to_ref_type\\cell(state)
                    if: cell_of = 0
                        return: 2
                    typed_of_it :int Walk\\state_slot_out_to_int\\type(state operands cell_of)
                    state\\top := state\\top - 1U
                    if: typed_of_it != 0
                        return: 2
                    target :@KernelLmx cell_of\\type
                    depth :size_t 0U
                    while: target != 0 && Walk\\arena_type_to_int\\pointer(arena target) != 0
                        target := Walk\\arena_type_to_ref_lmx\\target(arena target)
                        depth := depth + 1U
                    if: target = 0
                        return: Walk\\state_form_to_int\\note(state "type@ through a bare pointer is not written yet" 0)
                    if: depth = 0U && Walk\\arena_type_to_int\\array(arena target) != 0
                        depth := 1U
                    spelled :@KernelLmx 0
                    if: Walk\\arena_type_to_int\\array(arena target) = 0 && target != Types\\arena_to_ref_lmx\\structure(arena) && (cast: (@KernelTypeFields) target\\storage)\\family != Types\\arena_to_ref_lmx\\structure(arena)
                        spelled := Types\\arena_type_to_ref_lmx\\system_name(arena target)
                        if: spelled = 0
                            return: Walk\\state_form_to_int\\note(state "type@ to a value of this TYPE is not written yet" 0)
                    follow_call :@KernelLmx Walk\\state_text_text_to_ref_lmx\\library(state "Records" "through_to_ref_lmx")
                    if: follow_call = 0
                        return: Walk\\state_form_to_int\\note(state "type@" "A call of type@ is not written yet: the Records library method is missing.")
                    kept_follow :@KernelLmx state\\callee
                    state\\callee := follow_call
                    if: Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_word_to_int\\add(text "((cast: (@) (") != 0
                        return: 2
                    state\\callee := kept_follow
                    followed_written :int Walk\\state_slot_text_to_int\\node(state operands text)
                    if: followed_written != 0
                        return: followed_written
                    if: LowerOut\\text_word_to_int\\add(text ")) ") != 0 || LowerOut\\text_char_to_int\\put(text ',') != 0 || LowerOut\\text_char_to_int\\put(text ' ') != 0 || LowerOut\\text_number_to_int\\write(text depth) != 0
                        return: 2
                    if: spelled = 0
                        if: LowerOut\\text_word_to_int\\add(text ", 0 , 0U)") != 0
                            return: 2
                    else:
                        if: LowerOut\\text_word_to_int\\add(text ", \\"") != 0 || LowerOut\\text_lmx_to_int\\add(text spelled) != 0 || LowerOut\\text_word_to_int\\add(text "\\" , ") != 0 || LowerOut\\text_number_to_int\\write(text length(spelled)) != 0 || LowerOut\\text_word_to_int\\add(text "U)") != 0
                            return: 2
                    return: 0
                if: Walk\\lmx_text_to_int\\among(name "type") != 0
                    if: length(holder) != 1U
"""),
# the frames are written by their head: `type@` goes to the plain writer
("""                if: name != 0 && Walk\\lmx_text_to_int\\among(name "var[]") != 0
                    return: indexed_text()
""", """                if: name != 0 && Walk\\state_head_to_int\\through(state name) != 0 && length(holder) = 1U
                    return: plain()
                if: name != 0 && Walk\\lmx_text_to_int\\among(name "var[]") != 0
                    return: indexed_text()
"""),
# the test of the head, a method of the walk
("""        state_slot_text_to_int_type:
""", """        state_head_to_int:
            state :@WalkState
            head :@KernelLmx
            return: int
            # 1 where the head is the suffix node `var@` over the word `type` and the program has no `type` of its own: the operator `type@`
            through:
                arena :@KernelArena state\\arena
                if: head = 0 || Printer\\arena_name\\composite(arena head) = 0 || length(head) != 1U
                    return: 0
                part :@@ (cast: (@@) head\\storage)
                sign :@KernelLmx Names\\arena_slot\\lookup(arena part)
                if: sign = 0 || Printer\\arena_name_word\\equals(arena sign "var@") = 0 || Printer\\arena_place\\field(arena part) != Printer\\field\\frame
                    return: 0
                under :@KernelLmx (cast: (@KernelLmx) part@)
                if: length(under) != 1U
                    return: 0
                of_word :@KernelLmx Names\\arena_slot\\lookup(arena (cast: (@@) under\\storage))
                if: of_word = 0 || Printer\\arena_name_word\\equals(arena of_word "type") = 0
                    return: 0
                return: (cast: (int) (Walk\\state_name_to_ref_lmx\\structure(state of_word) = 0))
        ---
        state_slot_text_to_int_type:
""")])

edit("interpreter.lm2", [
("""                # a call of C whose value is taken (kernel/native_rows.lm2)
""", """                # `type@(p)`: the TYPE at the end of the chain of p, nil on a null at any step (the compiled Records\\through_to_ref_lmx)
                if: callee = 0 && word != 0 && length(holder) = 1U && Printer\\arena_name\\composite(arena word) != 0 && length(word) = 1U
                    part_of :@@ (cast: (@@) word\\storage)
                    sign_of :@KernelLmx Names\\arena_slot\\lookup(arena part_of)
                    if: sign_of != 0 && Printer\\arena_name_word\\equals(arena sign_of "var@") != 0 && Printer\\arena_place\\field(arena part_of) = Printer\\field\\frame
                        under_of :@KernelLmx (cast: (@KernelLmx) part_of@)
                        if: length(under_of) = 1U
                            over :@KernelLmx Names\\arena_slot\\lookup(arena (cast: (@@) under_of\\storage))
                            if: over != 0 && Printer\\arena_name_word\\equals(arena over "type") != 0
                                return: Interpreter\\state_slot_to_int\\through_type(state (cast: (@@) holder\\storage))
                # a call of C whose value is taken (kernel/native_rows.lm2)
"""),
("""            moved_under:
""", """            # `type@(p)`: follow the pointers of the chain of p's TYPE; nil on a null at any step
            through_type:
                arena :@KernelArena state\\arena
                followed :int Interpreter\\state_slot_to_int\\computed(state slot)
                if: followed != Interpreter\\flows\\next
                    return: followed
                target :@KernelLmx state\\answer\\type
                if: target = 0 || Interpreter\\state_type_to_int\\pointered(state target) = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "type@ takes a pointer")
                depth :size_t 0U
                while: target != 0 && Interpreter\\state_type_to_int\\pointered(state target) != 0
                    target := Walk\\arena_type_to_ref_lmx\\target(arena target)
                    depth := depth + 1U
                if: target = 0
                    return: Interpreter\\state_rule_to_int\\refuse(state "type@ through a bare pointer is not interpreted yet")
                at :@ (cast: (@) (cast: (uintptr_t) state\\answer\\magnitude))
                level :size_t 0U
                while: at != 0 && level < depth
                    level := level + 1U
                    if: level < depth
                        at := ((cast: (@@) at))[0]
                found :@KernelLmx 0
                if: at != 0
                    found := target
                    if: Walk\\arena_type_to_int\\array(arena target) != 0
                        found := Records\\value\\type_of((cast: (@byte) at))
                    if: (cast: (@KernelTypeFields) target\\storage)\\family = Types\\arena_to_ref_lmx\\structure(arena)
                        found := (cast: (@KernelLmx) at)
                Memory\\destination_value_count\\fill(state\\answer 0 sizeof(StaticValue))
                state\\answer\\state := Static\\states\\known
                state\\answer\\type := Interpreter\\state_word_to_ref_lmx\\typed(state Names\\arena_bytes_count\\intern(arena "lmx" 3U))
                state\\answer\\magnitude := (cast: (ulonglong) (cast: (uintptr_t) found))
                return: Interpreter\\flows\\next
            moved_under:
""")])
print("ok type@ on both roads")
