#!/usr/bin/env python3
"""Item 6, the group places of a catch, on kernel 223 (b194e2387), mac-haiku, 26 December 2026 (opus: both counts by the list of
places of the call, no second count; LMX_semantics :1834, :1859).
  walk.lm2         state_container_number_to_ref_ref\\place: the number-th place of a catch container is the number-th entry of the
                   list an ordinary call makes from the container (Walk state_places_ensure: a Frame's members among the places)
  interpreter.lm2  state_container_to_int\\filled: the places are the list's entries in their order; a declaration or a record is
                   filled as before (the same words, the same refusals), a Frame's member is filled the same way
Usage (from the repository root): python3 -B dev/k3-work/mac-haiku/catch-223/group/apply_group.py KERNEL_DIR  (the kernel/ folder of a copy)
"""
import pathlib
import sys

K = pathlib.Path(sys.argv[1])
walk_p, interp_p = K / "walk.lm2", K / "interpreter.lm2"
walk, interp = walk_p.read_text(encoding="utf-8"), interp_p.read_text(encoding="utf-8")


def region(text, start, end_mark, label):
    """From the one start to the end of the one end mark (the end mark's own line included)."""
    if text.count(start) != 1 or text.count(end_mark) != 1:
        sys.exit(f"{label}: start {text.count(start)}, end {text.count(end_mark)}; expected 1 and 1")
    a = text.index(start)
    e = text.index(end_mark) + len(end_mark)
    return a, e


W_START = "            place:\n                arena :@KernelArena state\\arena\n                cells :@@ (cast: (@@) container\\storage)\n"
W_END = "                return: 0\n        ---\n        state_name_taker_callee_serial_indent_text_to_int:\n"
W_LAST = "                return: 0\n"
a, e = region(walk, W_START, W_END, "walk place")
# the end mark starts with the old `return: 0` line of the place: the region ends after that line
e = walk.index(W_END) + len(W_LAST)
W_NEW = r'''            place:
                arena :@KernelArena state\arena
                name@ := 0
                type@ := 0
                # the number-th place of the catch is the number-th place of the list an ordinary call makes from its container: a Frame's
                # members are among them, in their order (LMX_semantics :1834, :1859)
                list :@PlaceList Walk\state_places_ensure\ensure(state container)
                if: list = 0
                    return: 0
                if: number >= list\count
                    return: 0
                entry :@PlaceEntry (list\entries + number)
                cell :@@ entry\cell
                field :int Printer\arena_place\field(arena cell)
                if: field = Printer\field\declaration || field = Printer\field\record
                    named :@KernelLmx Names\arena_slot\lookup(arena cell)
                    if: field = Printer\field\declaration
                        Builder\arena_place_declared_to_ref_lmx\head(arena cell @named)
                    name@ := named
                    kept_found :@KernelLmx state\found
                    if: Walk\state_slot_to_int\kept(state cell) = 1
                        type@ := state\found
                    state\found := kept_found
                else:
                    name@ := entry\name
                return: cell
'''
walk = walk[:a] + W_NEW + walk[e:]

I_START = "            filled:\n                arena :@KernelArena state\\arena\n                cells :@@ (cast: (@@) container\\storage)\n"
I_END = "                return: Interpreter\\flows\\next\n        ---\n        state_structure_name_to_int:\n"
I_LAST = "                return: Interpreter\\flows\\next\n"
a2, _ = region(interp, I_START, I_END, "interpreter filled")
e2 = interp.index(I_END) + len(I_LAST)
I_NEW = r'''            filled:
                arena :@KernelArena state\arena
                # the places of the catch are those of a call: the list the builder makes from its DATA (a Frame's members among them, in their order)
                walking :@WalkState Interpreter\state_to_ref_WalkState\asked(state)
                list :@PlaceList 0
                if: walking != 0
                    list := Walk\state_places_ensure\ensure(walking container)
                if: list = 0
                    return: Interpreter\state_rule_to_int\refuse(state "a place of this TYPE is not interpreted yet")
                number :size_t 0U
                at :size_t 0U
                while: at < list\count
                    entry :@PlaceEntry (list\entries + at)
                    cell :@@ entry\cell
                    field :int Printer\arena_place\field(arena cell)
                    if: field = Printer\field\declaration || field = Printer\field\record
                        name :@KernelLmx 0
                        type :@KernelLmx 0
                        if: field = Printer\field\declaration
                            head :@KernelLmx Builder\arena_place_declared_to_ref_lmx\head(arena cell @name)
                            if: head != 0
                                type := Interpreter\state_word_to_ref_lmx\typed(state head)
                        else:
                            # `bad :int` is a record with no value, whose TYPE stands under it; a record that holds one is a place with a value of its own
                            name := Names\arena_slot\lookup(arena cell)
                            written_as :@KernelTypeFields (cast: (@KernelTypeFields) Records\value\type_of((cast: (@byte) (cell)@))\storage)
                            if: written_as\family != Types\arena_to_ref_lmx\absent_size(arena)
                                return: Interpreter\state_rule_to_int\refuse(state "a place of a catch with a value of its own is not interpreted yet")
                            type := (cast: (@KernelLmx) (written_as\target)@)
                        if: type = 0 || name = 0
                            return: Interpreter\state_rule_to_int\refuse(state "a place of this TYPE is not interpreted yet")
                        flow :int Interpreter\flows\next
                        if: number < state\payload_count
                            record :@byte Interpreter\state_type_value_to_ref_byte\record(state type state\payload + number)
                            if: record = 0
                                return: Interpreter\state_rule_to_int\refuse(state "a place of this TYPE is not interpreted yet")
                            flow := Interpreter\state_slot_name_record_to_int\declare(state cell name record)
                        else:
                            flow := Interpreter\state_slot_type_name_to_int\bare(state cell type name)
                        if: flow != Interpreter\flows\next
                            return: flow
                        number := number + 1U
                    at := at + 1U
                if: number < state\payload_count
                    return: Interpreter\state_rule_to_int\refuse(state "a failure carries more values than its catch has places")
                return: Interpreter\flows\next
'''
interp = interp[:a2] + I_NEW + interp[e2:]
walk_p.write_text(walk, encoding="utf-8")
interp_p.write_text(interp, encoding="utf-8")
print("item 6 (group places of a catch) applied to", K)
