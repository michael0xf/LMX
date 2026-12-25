#!/usr/bin/env python3
# nil-omitted (examples, 25 December 2026; over 222390610). `x = nil` and `x != nil`, x an input of the method's group. «In an admitted registered form, an
# omitted side receives `nil`» (LMX_semantics, user operators; the book's program e074). Only a registered form gives `nil`, and the translator writes no such
# form yet: in every call it does write, an input has a value (one left out reads its place of the graph), so `x = nil` is 0 and `x != nil` is 1. When the
# registered forms are written, this is the place that must ask the call. Usage: apply.py KERNELFOLDER
import pathlib, sys

where = pathlib.Path(sys.argv[1]) / "walk.lm2"
text = open(where, newline="").read()

def lay(old, new):
    global text
    assert text.count(old) == 1, (old, text.count(old))
    text = text.replace(old, new)

lay("""        state_default_name_to_int:
            state :@WalkState
            holder :@KernelLmx
            name :@KernelLmx
            return: int
""", """        state_default_name_to_int:
            state :@WalkState
            holder :@KernelLmx
            name :@KernelLmx
            return: int
            # holder is a comparison: the position of the input that it compares with `nil`; -1 where it compares none
            omitted:
                arena :@KernelArena state\\arena
                if: state\\group = 0 || length(holder) != 2U
                    return: -1
                cells :@@ (cast: (@@) holder\\storage)
                at :size_t 0U
                while: at < 2U
                    word :@KernelLmx Names\\arena_slot\\lookup(arena cells + at)
                    other :@KernelLmx Names\\arena_slot\\lookup(arena cells + (1U - at))
                    if: Printer\\arena_place\\field(arena cells + at) = Printer\\field\\atom && word != 0 && Printer\\arena_name_word\\equals(arena word "nil") != 0 && Printer\\arena_place\\field(arena cells + (1U - at)) = Printer\\field\\atom && other != 0
                        return: Walk\\state_default_name_to_int\\position(state state\\group other)
                    at := at + 1U
                return: -1
""")

# 2. the TYPE of the comparison is int
lay("""                if: Walk\\state_size_to_int\\grown(state 2U) != 0
                    return: Walk\\state_form_to_int\\note(state "depth")
                operands :@@ (cast: (@@) holder\\storage)
""", """                if: kind = Operations\\kinds\\comparison && Walk\\lmx_text_to_int\\among(name "= !=") != 0 && Walk\\state_default_name_to_int\\omitted(state holder name) >= 0
                    out\\sort := Operations\\sorts\\value
                    out\\type := Literal\\arena_spelled\\system(arena "int")
                    state\\rule := "nil is what a registered form gives for an omitted side; no call written today gives it"
                    return: 0
                if: Walk\\state_size_to_int\\grown(state 2U) != 0
                    return: Walk\\state_form_to_int\\note(state "depth")
                operands :@@ (cast: (@@) holder\\storage)
""")

# 3. the text: the answer itself
lay("""                use :int Operations\\list_node_to_int\\usage(state\\ops holder)
                if: use = 2 && length(holder) = 1U && Printer\\arena_name_word\\equals(arena name "@") != 0
                    # `@xs[k]`""", """                if: Walk\\lmx_text_to_int\\among(name "= !=") != 0 && Walk\\state_default_name_to_int\\omitted(state holder name) >= 0
                    if: Printer\\arena_name_word\\equals(arena name "=") != 0
                        if: LowerOut\\text_word_to_int\\add(text "0") != 0
                            return: 2
                        return: 0
                    if: LowerOut\\text_word_to_int\\add(text "1") != 0
                        return: 2
                    return: 0
                use :int Operations\\list_node_to_int\\usage(state\\ops holder)
                if: use = 2 && length(holder) = 1U && Printer\\arena_name_word\\equals(arena name "@") != 0
                    # `@xs[k]`""")
open(where, "w", newline="").write(text)
