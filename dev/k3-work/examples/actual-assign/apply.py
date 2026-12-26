#!/usr/bin/env python3
# assignment within an actual expression (examples, 26 December 2026; opus, found by cloud-fable-3): «Inside a larger expression the assignment writes to `v` in the receiving call. Its value
# contributes to the expression without taking a separate position in the argument list» (LMX_semantics 6.1.3). Before: `F\sum(1 + (v := 2) + 3)` wrote the CALLER's v and left the input of F as
# it was. The translator takes such an `e` out into a local before the statement, as a written Array given to an Array input is taken out, and gives the same local to the input `v`; a nested one
# that C decides whether to compute (`&&`, `||`, `choose`) is refused by words. Over b194e2387 (223). Usage: apply.py KERNELFOLDER
import pathlib, sys

folder = pathlib.Path(sys.argv[1])
p = folder / "walk.lm2"
text = open(p, newline="").read()
layout = folder / "layout.lm2"
kept = open(layout, newline="").read()
old_field = "            held_count :size_t, held_room :size_t, held_serial :size_t"
assert kept.count(old_field) == 1
ending = "\r\n" if "\r\n" in kept else "\n"
open(layout, "w", newline="").write(kept.replace(old_field, old_field + ending + "            # the group of the call whose actuals are being typed: `v := e` below one gives its input `v`, so the caller need not have the name" + ending + "            absorbing :@KernelLmx"))


def lay(old, new):
    global text
    if "\r\n" in text:
        old, new = old.replace("\n", "\r\n"), new.replace("\n", "\r\n")
    assert text.count(old) == 1, (old[:90], text.count(old))
    text = text.replace(old, new)


# an assignment taken out has the TYPE of its value: the caller need not have the name
lay("""                operands :@@ (cast: (@@) holder\\storage)
                left :@WalkType Walk\\state_to_ref_type\\cell(state)
                right :@WalkType Walk\\state_to_ref_type\\cell(state)
""", """                operands :@@ (cast: (@@) holder\\storage)
                if: kind = Operations\\kinds\\assignment && Walk\\lmx_text_to_int\\among(name ":=") != 0 && length(holder) = 2U && Walk\\state_slot_held_to_int\\held(state slot) != 0
                    return: Walk\\state_slot_out_to_int\\type(state operands + 1U out)
                if: kind = Operations\\kinds\\assignment && Walk\\lmx_text_to_int\\among(name ":=") != 0 && length(holder) = 2U && state\\absorbing != 0 && Printer\\arena_place\\field(arena operands) = Printer\\field\\atom
                    given_name :@KernelLmx Names\\arena_slot\\lookup(arena operands)
                    given :@PlaceList Walk\\state_places_ensure\\ensure(state state\\absorbing)
                    if: given = 0
                        return: 1
                    given_at :size_t 0U
                    while: given_at < given\\count
                        if: (given\\entries + given_at)\\name = given_name
                            return: Walk\\state_slot_out_to_int\\type(state operands + 1U out)
                        given_at := given_at + 1U
                left :@WalkType Walk\\state_to_ref_type\\cell(state)
                right :@WalkType Walk\\state_to_ref_type\\cell(state)
""")

# the typing of a call's actuals knows whose inputs they give
lay("""                while: outcome = 0 && i < length(invoked)
""", """                absorbing_before :@KernelLmx state\\absorbing
                state\\absorbing := group
                while: outcome = 0 && i < length(invoked)
""")
lay("""                state\\top := state\\top - (i - marks)
                if: outcome != 0
""", """                state\\top := state\\top - (i - marks)
                state\\absorbing := absorbing_before
                if: outcome != 0
""")

# the binding of a call: the assignments inside its actuals give their inputs
lay("""                asks_required :int Walk\\state_default_to_int\\asked(state group)
                at :size_t 0U
                while: at < counted
                    formal_name""", """                asks_required :int Walk\\state_default_to_int\\asked(state group)
                inside_at :size_t 0U
                while: inside_at < counted
                    if: values[inside_at] != 0
                        inside_said :int Walk\\state_root_slot_names_counted_values_to_int\\taken(state (cast: (@@) values[inside_at]) (cast: (@@) values[inside_at]) names counted values)
                        if: inside_said != 0
                            return: inside_said
                    inside_at := inside_at + 1U
                at :size_t 0U
                while: at < counted
                    formal_name""")

lay("""        state_slot_serial_to_int:
            state :@WalkState
""", """        # 1 where the node in the cell was taken out into a local
        state_slot_held_to_int:
            state :@WalkState
            slot :@@
            return: int
            held:
                taken :size_t 0U
                while: taken < state\\held_count
                    if: state\\held_slots[taken] = (cast: (@) slot)
                        return: 1
                    taken := taken + 1U
                return: 0
        ---
        # the assignments `v := e` below an actual (not the whole of it, which the binding reads as a named actual): where `v` is an input of the callee, `e` is taken out into a local and the
        # input is given it. Only the parts of the expression are walked: a call inside has its own inputs
        state_root_slot_names_counted_values_to_int:
            state :@WalkState
            root :@@
            slot :@@
            names :@@
            counted :size_t
            values :@@
            return: int
            taken:
                arena :@KernelArena state\\arena
                field :int Printer\\arena_place\\field(arena slot)
                if: field != Printer\\field\\frame && field != Printer\\field\\group
                    return: 0
                word :@KernelLmx Names\\arena_slot\\lookup(arena slot)
                node :@KernelLmx (cast: (@KernelLmx) slot@)
                if: node = 0
                    return: 0
                cells :@@ (cast: (@@) node\\storage)
                if: word != 0 && field = Printer\\field\\frame
                    row :@ExpressionSign Operations\\list_name_to_ref_sign\\row(state\\ops word)
                    if: row = 0 || row\\kind = 0
                        return: 0
                    if: slot != root && Walk\\lmx_text_to_int\\among(word ":=") != 0 && length(node) = 2U && Printer\\arena_place\\field(arena cells) = Printer\\field\\atom
                        named :@KernelLmx Names\\arena_slot\\lookup(arena cells)
                        target :size_t 0U
                        while: target < counted && (cast: (@KernelLmx) names[target]) != named
                            target := target + 1U
                        if: target < counted && Walk\\state_slot_held_to_int\\held(state slot) = 0
                            if: values[target] != 0
                                state\\wanted := named
                                return: Walk\\state_rule_to_int\\refuse(state "the call gives one input twice")
                            if: Walk\\state_slot_guarded_to_int\\within(state root slot 0) = 1
                                return: Walk\\state_form_to_int\\note(state "a named input assigned where C decides whether it is computed" 0)
                            if: state\\literal_indent != 0U
                                if: state\\literal_text = 0
                                    state\\literal_text := LowerOut\\to_ref_text\\new()
                                    if: state\\literal_text = 0
                                        return: 2
                                top_before :size_t state\\top
                                shown :@WalkType Walk\\state_to_ref_type\\cell(state)
                                if: shown = 0
                                    return: 2
                                typed_said :int Walk\\state_slot_out_to_int\\type(state cells + 1U shown)
                                if: typed_said != 0
                                    return: typed_said
                                came :@KernelLmx shown\\type
                                state\\top := top_before
                                state\\array_serial := state\\array_serial + 1U
                                serial :size_t state\\array_serial
                                if: came = 0 || LowerOut\\text_count_to_int\\spaces(state\\literal_text state\\literal_indent - 1U) != 0 || LowerOut\\text_word_to_int\\add(state\\literal_text "lm_v") != 0 || LowerOut\\text_number_to_int\\write(state\\literal_text serial) != 0 || LowerOut\\text_word_to_int\\add(state\\literal_text " :") != 0 || WalkText\\arena_type_text_to_int\\spelled(arena came state\\literal_text) != 0 || LowerOut\\text_char_to_int\\put(state\\literal_text ' ') != 0
                                    return: 2
                                value_said :int Walk\\state_slot_text_to_int\\node(state cells + 1U state\\literal_text)
                                if: value_said != 0
                                    return: value_said
                                if: LowerOut\\text_char_to_int\\put(state\\literal_text '\\n') != 0 || Walk\\state_slot_serial_to_int\\hold(state slot serial) != 0
                                    return: 2
                            values[target] := slot
                            return: 0
                at :size_t 0U
                while: at < length(node)
                    below :int Walk\\state_root_slot_names_counted_values_to_int\\taken(state root cells + at names counted values)
                    if: below != 0
                        return: below
                    at := at + 1U
                return: 0
        ---
        state_slot_serial_to_int:
            state :@WalkState
""")

open(p, "w", newline="").write(text)
