# apply_step.py KERNEL_FOLDER: slice 2 of the step by name: a path through a place whose Structure the translator does not know, every step after it a
# word, is written as a chain of the kernel's search (slice 1), one call a step, on the arena of the current Thread; `length` of it too. A call through
# such a path and a store are later slices and stay refused. Over 80b4601155 with word223, const223, tolmx, twice, interp-arena and apply_find laid.
import io, sys
K = sys.argv[1]
p = K + "/walk.lm2"
raw = io.open(p, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in raw else "\n"
s = raw.replace("\r\n", "\n")
def once(old, new):
    global s
    assert s.count(old) == 1, (s.count(old), old[:100])
    s = s.replace(old, new)

# the kernel's method is one that translated code calls
once("""                if: at = 27U
                    return: "number\\\\power\\\\ldouble_real_into"
                return: 0
""", """                if: at = 27U
                    return: "number\\\\power\\\\ldouble_real_into"
                if: at = 28U
                    return: "Names\\\\arena_structure_bytes_count"
                return: 0
""")

# the writer of the chain
once("""        state_slot_text_to_int:
            state :@WalkState
""", """        state_unknown_path_to_int:
            state :@WalkState
            holder :@KernelLmx
            text :@LowerText
            return: int
            # 1 where the path goes by name into a Structure the translator does not know: its head is a bare place (of_step) and every step is a word
            named:
                arena :@KernelArena state\\arena
                operands :@@ (cast: (@@) holder\\storage)
                if: length(holder) < 2U
                    return: 0
                at :size_t 0U
                while: at < length(holder)
                    if: Printer\\arena_place\\field(arena operands + at) != Printer\\field\\atom
                        return: 0
                    at := at + 1U
                # exactly where the walk has refused it before: a bare place (of_step, a value of sys among them) whose TYPE is a bare `@` or `lmx`
                if: Walk\\state_bare_step_to_int\\of_step(state operands) = 0
                    return: 0
                kept_type :@KernelLmx state\\pathtype
                kept_callee :@KernelLmx state\\callee
                shown :@WalkType Walk\\state_to_ref_type\\cell(state)
                if: shown = 0
                    return: 0
                outcome :int Walk\\state_slot_out_to_int\\start(state operands shown)
                head_type :@KernelLmx state\\pathtype
                state\\top := state\\top - 1U
                state\\pathtype := kept_type
                state\\callee := kept_callee
                return: (cast: (int) (outcome = 0 && (head_type = Types\\arena_to_ref_lmx\\pointer(arena) || head_type = Types\\arena_to_ref_lmx\\lmx_pointer(arena))))
            # the chain `(cast: (@KernelLmx) (step(arena, X, "name" NU))@)`, one a step, X the head's address: 0 written, 2 no memory, 1 refused
            written:
                arena :@KernelArena state\\arena
                operands :@@ (cast: (@@) holder\\storage)
                search :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state "Names" "arena_structure_bytes_count" "held")
                arena_get :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state "Thread" "item_to_ref_KernelArena" "arena")
                current_get :@KernelLmx Walk\\state_text_text_text_to_ref_lmx\\library(state "Thread" "ref_lmx" "current")
                if: search = 0 || arena_get = 0 || current_get = 0
                    return: Walk\\state_form_to_int\\note(state "a step by name without the kernel's search" 0)
                kept_to :@KernelLmx state\\callee
                at :size_t 1U
                while: at < length(holder)
                    if: LowerOut\\text_word_to_int\\add(text "(cast: (@KernelLmx) (") != 0
                        return: 2
                    state\\callee := search
                    if: Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_char_to_int\\put(text '(') != 0
                        return: 2
                    state\\callee := arena_get
                    if: Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_char_to_int\\put(text '(') != 0
                        return: 2
                    state\\callee := current_get
                    if: Walk\\state_slot_text_to_int\\named_path(state 0 text) != 0 || LowerOut\\text_word_to_int\\add(text "()), ") != 0
                        return: 2
                    at := at + 1U
                state\\callee := kept_to
                if: LowerOut\\text_word_to_int\\add(text "(cast: (@KernelLmx) ") != 0
                    return: 2
                headed :int Walk\\state_slot_text_to_int\\node(state operands text)
                if: headed != 0
                    return: headed
                if: LowerOut\\text_char_to_int\\put(text ')') != 0
                    return: 2
                at := 1U
                while: at < length(holder)
                    name :@KernelLmx Names\\arena_slot\\lookup(arena operands + at)
                    if: name = 0
                        return: 2
                    if: LowerOut\\text_word_to_int\\add(text ", \\"") != 0 || LowerOut\\text_lmx_to_int\\add(text name) != 0 || LowerOut\\text_word_to_int\\add(text "\\" ") != 0 || LowerOut\\text_number_to_int\\write(text length(name)) != 0 || LowerOut\\text_word_to_int\\add(text "U))@)") != 0
                        return: 2
                    at := at + 1U
                return: 0
        ---
        state_slot_text_to_int:
            state :@WalkState
""")

# the typing of such a path takes the steps
once("""                    head_kind :int Walk\\state_bare_step_to_int\\of_step(state operands)
                    if: head_kind = 1
""", """                    head_kind :int Walk\\state_bare_step_to_int\\of_step(state operands)
                    if: Walk\\state_unknown_path_to_int\\named(state holder) != 0
                        head_kind := 0
                    if: head_kind = 1
""")

# the typing of a path by name walks no step: what it gives is the address found, of TYPE `lmx`
once("""                if: outcome = 0 && length(holder) > 1U && state\\pathtype = Types\\arena_to_ref_lmx\\pointer(arena)
                    head_kind :int""", """                if: outcome = 0 && Walk\\state_unknown_path_to_int\\named(state holder) != 0
                    state\\pathtype := Types\\arena_to_ref_lmx\\lmx_pointer(arena)
                    out\\container := 0
                    out\\path_cell := 0
                    at := length(holder)
                if: outcome = 0 && length(holder) > 1U && state\\pathtype = Types\\arena_to_ref_lmx\\pointer(arena)
                    head_kind :int""")

# a value read at `return:` through such a step says what is not written
once("""                        if: pointer_answer = 0 && described != 0 && Walk\\state_route_into_to_int\\routed_into(state described inner) = 0
""", """                        if: pointer_answer = 0 && described != 0 && Walk\\state_route_into_to_int\\routed_into(state described inner) = 0
                            if: Printer\\arena_place\\field(state\\arena inner) = Printer\\field\\frame && Printer\\arena_name_word\\equals(state\\arena Names\\arena_slot\\lookup(state\\arena inner) "\\\\") != 0 && Walk\\state_unknown_path_to_int\\named(state (cast: (@KernelLmx) inner@)) != 0
                                return: Walk\\state_form_to_int\\note(state "a field read through a bare pointer, whose Structure is not named at the place, is not written yet" 0)
""")
# the writer of a path goes by name before the roads that need a Structure
once("""                if: state\\flat != 0 && length(holder) >= 2U
                    behind :@KernelLmx Walk\\state_local_to_ref_lmx\\pointed(state operands)
""", """                if: state\\flat != 0 && Walk\\state_unknown_path_to_int\\named(state holder) != 0
                    return: Walk\\state_unknown_path_to_int\\written(state holder text)
                if: state\\flat != 0 && length(holder) >= 2U
                    behind :@KernelLmx Walk\\state_local_to_ref_lmx\\pointed(state operands)
""")

# `length` of such a path is written by the same writer
once("""                        under_head :int Walk\\state_bare_step_to_int\\of_step(state (cast: (@@) ((cast: (@KernelLmx) operands@))\\storage))
""", """                        under_head :int Walk\\state_bare_step_to_int\\of_step(state (cast: (@@) ((cast: (@KernelLmx) operands@))\\storage))
                        if: Walk\\state_unknown_path_to_int\\named(state (cast: (@KernelLmx) operands@)) != 0
                            under_head := 0
""")
io.open(p, "w", encoding="utf-8", newline="").write(s.replace("\n", nl))
print("ok walk: the step by name is written")
